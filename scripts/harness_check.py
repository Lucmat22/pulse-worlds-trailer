"""Validate the repository context contract. Does not execute application commands."""
import argparse
import json
from pathlib import Path, PurePosixPath
import sys


def within(root, name):
    if not isinstance(name, str) or not name or '\\' in name:
        raise ValueError('Path must be a nonempty relative POSIX path')
    value = PurePosixPath(name)
    if value.is_absolute() or '..' in value.parts or ':' in name:
        raise ValueError('Path escapes the repository: ' + name)
    result = (root / name).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError('Path resolves outside the repository: ' + name)
    return result


def validate(root):
    errors = []
    try:
        contract = json.loads(within(root, 'harness.json').read_text(encoding='utf-8-sig'))
        if contract.get('schema_version') != 1 or not contract.get('project'):
            raise ValueError('Invalid schema_version or project')
        required = contract.get('required_files')
        if not isinstance(required, list) or not required or 'AGENTS.md' not in required:
            raise ValueError('required_files must include AGENTS.md')
        for name in required:
            path = within(root, name)
            if not path.is_file() or not path.stat().st_size:
                errors.append('Missing or empty context: ' + name)
        agents = within(root, 'AGENTS.md')
        if agents.exists() and agents.stat().st_size > 12000:
            errors.append('AGENTS.md exceeds the project budget of 12000 bytes; move detail into referenced docs')
        if 'opencode.json' in required:
            opencode = json.loads(within(root, 'opencode.json').read_text(encoding='utf-8-sig'))
            instructions = opencode.get('instructions')
            if not isinstance(instructions, list) or not instructions:
                raise ValueError('OpenCode requires explicit local instruction paths')
            for name in instructions:
                if not within(root, name).is_file():
                    errors.append('Missing OpenCode instruction file: ' + name)
            commands = opencode.get('command', {})
            if not isinstance(commands, dict):
                raise ValueError('OpenCode command must be an object')
            for name in ['harness-estado', 'harness-trabajar', 'harness-cerrar']:
                command = commands.get(name)
                if not isinstance(command, dict) or not isinstance(command.get('template'), str) or not command['template'].strip():
                    errors.append('Missing OpenCode command template: ' + name)
        packages = contract.get('npm_scripts', {})
        if not isinstance(packages, dict):
            raise ValueError('npm_scripts must map package paths to script names')
        for package, scripts in packages.items():
            if not isinstance(scripts, list) or not scripts or not all(isinstance(s, str) and s for s in scripts):
                raise ValueError('Invalid npm script list: ' + package)
            data = json.loads(within(root, package).read_text(encoding='utf-8-sig'))
            for script in scripts:
                if not data.get('scripts', {}).get(script):
                    errors.append('Undeclared npm script: ' + package + ' -> ' + script)
        evaluation_path = contract.get('evaluations')
        if not isinstance(evaluation_path, str):
            raise ValueError('Missing evaluations path')
        evaluations = json.loads(within(root, evaluation_path).read_text(encoding='utf-8-sig'))
        if evaluations.get('schema_version') != 1:
            raise ValueError('Invalid evaluation schema')
        cases = evaluations.get('cases')
        if not isinstance(cases, list) or len(cases) < 3:
            raise ValueError('At least three representative evaluation cases are required')
        identifiers = set()
        for case in cases:
            if not isinstance(case, dict):
                raise ValueError('Evaluation must be an object')
            for key in ['id', 'prompt', 'expected', 'verification', 'forbidden', 'rollback']:
                if not isinstance(case.get(key), str) or not case[key].strip():
                    raise ValueError('Evaluation requires nonempty ' + key)
            if case['id'] in identifiers:
                raise ValueError('Duplicate evaluation id: ' + case['id'])
            identifiers.add(case['id'])
            references = case.get('context')
            if not isinstance(references, list) or not references:
                raise ValueError('Evaluation requires context paths: ' + case['id'])
            for name in references:
                if not within(root, name).is_file():
                    errors.append('Missing evaluation context: ' + name)
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        errors.append(str(error))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root.resolve())
    for error in errors:
        print('FAIL:', error, file=sys.stderr)
    if errors:
        return 1
    print('PASS: context files, declared npm scripts, instruction budget and evaluation definitions')
    print('Application tests, secrets review, deployment and agent evaluation results are separate gates.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
