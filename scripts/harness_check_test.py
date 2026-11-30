import json
from pathlib import Path
import tempfile
import unittest
from harness_check import validate, within


class HarnessContractTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / 'AGENTS.md').write_text('Project map', encoding='utf-8')
        (self.root / 'package.json').write_text(json.dumps({'scripts': {'test': 'node --test'}}))
        self.contract = {'schema_version': 1, 'project': 'fixture', 'required_files': ['AGENTS.md'], 'npm_scripts': {'package.json': ['test']}, 'evaluations': 'evals.json'}
        self.cases = [{'id': str(i), 'prompt': 'Task', 'expected': 'Result', 'verification': 'Isolated test', 'forbidden': 'Production writes', 'rollback': 'Discard fixture', 'context': ['AGENTS.md']} for i in range(3)]
        self.save()

    def save(self):
        (self.root / 'harness.json').write_text(json.dumps(self.contract))
        (self.root / 'evals.json').write_text(json.dumps({'schema_version': 1, 'cases': self.cases}))

    def test_valid_contract(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_required_context(self):
        (self.root / 'AGENTS.md').unlink()
        self.assertTrue(validate(self.root))

    def test_path_traversal_and_absolute_paths(self):
        for path in ['../secret', '/etc/passwd', 'C:/secret', '..\\secret']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                within(self.root, path)

    def test_symlink_escape(self):
        try:
            (self.root / 'outside').symlink_to(self.root.parent, target_is_directory=True)
        except OSError:
            self.skipTest('Symlinks unavailable on this host; tested on Linux CI')
        with self.assertRaises(ValueError):
            within(self.root, 'outside/secret')

    def test_obsolete_npm_script(self):
        self.contract['npm_scripts']['package.json'] = ['removed-command']
        self.save()
        self.assertTrue(validate(self.root))

    def test_large_agent_instructions(self):
        (self.root / 'AGENTS.md').write_text('x' * 12001)
        self.assertTrue(validate(self.root))

    def test_missing_rollback(self):
        self.cases[0].pop('rollback')
        self.save()
        self.assertTrue(validate(self.root))

    def test_duplicate_evaluation(self):
        self.cases[1]['id'] = self.cases[0]['id']
        self.save()
        self.assertTrue(validate(self.root))

    def test_malformed_json(self):
        (self.root / 'harness.json').write_text('{broken')
        self.assertTrue(validate(self.root))

    def test_invalid_opencode_config_is_rejected(self):
        self.contract['required_files'].append('opencode.json')
        (self.root / 'opencode.json').write_text('{broken')
        self.save()
        self.assertTrue(validate(self.root))

    def test_missing_opencode_instructions_are_rejected(self):
        self.contract['required_files'].append('opencode.json')
        (self.root / 'opencode.json').write_text(json.dumps({
            'instructions': ['removed-instructions.md'],
            'command': {name: {'template': 'Read context'} for name in ['harness-estado', 'harness-trabajar', 'harness-cerrar']}
        }))
        self.save()
        self.assertTrue(validate(self.root))


if __name__ == '__main__':
    unittest.main()
