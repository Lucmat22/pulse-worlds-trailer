import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Easing,
  Img,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const COLORS = {
  ink: "#07111f",
  white: "#f5f7fb",
  cyan: "#53dce5",
  pink: "#f06ab5",
  amber: "#f4c96a",
};

const clamp = {
  extrapolateLeft: "clamp" as const,
  extrapolateRight: "clamp" as const,
};

type SceneProps = {
  accent: string;
  label: string;
  subtitle: string;
  position: string;
  startScale: number;
  endScale: number;
};

const Scene: React.FC<SceneProps> = ({accent, label, subtitle, position, startScale, endScale}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const move = interpolate(frame, [0, durationInFrames], [startScale, endScale], {
    ...clamp,
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  const enter = interpolate(frame, [4, 18], [0, 1], {
    ...clamp,
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  const exit = interpolate(frame, [durationInFrames - 14, durationInFrames], [1, 0], clamp);
  const opacity = enter * exit;

  return (
    <AbsoluteFill style={{backgroundColor: COLORS.ink, overflow: "hidden"}}>
      <Img
        src={staticFile("keyart.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          objectPosition: position,
          transform: `scale(${move})`,
          filter: "saturate(0.96) contrast(1.03)",
        }}
      />
      <AbsoluteFill style={{background: "linear-gradient(90deg, rgba(5,12,24,.88) 0%, rgba(5,12,24,.52) 35%, rgba(5,12,24,.04) 72%)"}} />
      <div
        style={{
          position: "absolute",
          left: 96,
          top: 310,
          width: 720,
          opacity,
          transform: `translateX(${(1 - enter) * -70}px)`,
        }}
      >
        <div style={{width: 92, height: 8, background: accent, marginBottom: 28}} />
        <div style={{color: COLORS.white, fontFamily: "Bahnschrift, Arial, sans-serif", fontSize: 96, fontWeight: 700, lineHeight: 0.95, letterSpacing: -3, textShadow: "0 6px 24px rgba(0,0,0,.55)"}}>
          {label}
        </div>
        <div style={{color: accent, fontFamily: "Bahnschrift, Arial, sans-serif", fontSize: 42, fontWeight: 500, marginTop: 24, letterSpacing: 2}}>
          {subtitle}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const enter = interpolate(frame, [3, 28], [0, 1], {
    ...clamp,
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.ink, overflow: "hidden"}}>
      <Img src={staticFile("keyart.png")} style={{width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.06 - enter * 0.04})`}} />
      <AbsoluteFill style={{background: "linear-gradient(90deg, rgba(5,12,24,.9), rgba(5,12,24,.12) 68%)"}} />
      <div style={{position: "absolute", left: 102, top: 180, opacity: enter, transform: `translateY(${(1 - enter) * 54}px)`}}>
        <div style={{fontFamily: "Bahnschrift, Arial", fontSize: 132, fontWeight: 700, color: COLORS.white, lineHeight: 0.9}}>PULSE</div>
        <div style={{fontFamily: "Bahnschrift, Arial", fontSize: 132, fontWeight: 700, color: COLORS.cyan, lineHeight: 0.95}}>WORLDS</div>
        <div style={{fontFamily: "Bahnschrift, Arial", fontSize: 52, fontWeight: 500, color: COLORS.white, marginTop: 28, letterSpacing: 8}}>RIFT RUN</div>
      </div>
    </AbsoluteFill>
  );
};

const Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const enter = interpolate(frame, [0, 22], [0, 1], {...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1)});
  const pulse = interpolate(Math.sin(frame / 8), [-1, 1], [0.96, 1.02]);
  const fade = interpolate(frame, [durationInFrames - 15, durationInFrames], [1, 0], clamp);
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.ink, overflow: "hidden"}}>
      <Img src={staticFile("keyart.png")} style={{width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.08 + frame / 5000})`}} />
      <AbsoluteFill style={{background: "rgba(4,10,20,.58)"}} />
      <div style={{position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", flexDirection: "column", opacity: enter * fade, transform: `scale(${pulse})`, textAlign: "center"}}>
        <div style={{fontFamily: "Bahnschrift, Arial", fontSize: 92, fontWeight: 700, color: COLORS.white, letterSpacing: -2}}>36 NIVELES. 3 MUNDOS.</div>
        <div style={{width: 560, height: 8, background: `linear-gradient(90deg, ${COLORS.cyan}, ${COLORS.pink}, ${COLORS.amber})`, margin: "30px 0"}} />
        <div style={{fontFamily: "Bahnschrift, Arial", fontSize: 66, fontWeight: 500, color: COLORS.cyan, letterSpacing: 3}}>ENTRA EN LA GRIETA</div>
      </div>
    </AbsoluteFill>
  );
};

export const Trailer: React.FC = () => (
  <AbsoluteFill style={{backgroundColor: COLORS.ink}}>
    <Audio src={staticFile("pulse-bed.wav")} volume={0.8} />
    <Sequence durationInFrames={82} premountFor={30}><Intro /></Sequence>
    <Sequence from={68} durationInFrames={76} premountFor={30}>
      <Scene accent={COLORS.cyan} label="CIUDAD NEÓN" subtitle="VELOCIDAD Y LUZ" position="42% 48%" startScale={1.28} endScale={1.42} />
    </Sequence>
    <Sequence from={132} durationInFrames={76} premountFor={30}>
      <Scene accent={COLORS.pink} label="COSMOS DULCE" subtitle="SALTOS FLOTANTES" position="58% 40%" startScale={1.34} endScale={1.5} />
    </Sequence>
    <Sequence from={196} durationInFrames={76} premountFor={30}>
      <Scene accent={COLORS.amber} label="NÚCLEO MAGMA" subtitle="EL RETO FINAL" position="78% 45%" startScale={1.3} endScale={1.46} />
    </Sequence>
    <Sequence from={258} durationInFrames={102} premountFor={30}><Outro /></Sequence>
  </AbsoluteFill>
);

export const MyComposition: React.FC = () => (
  <Composition id="PulseWorldsTrailer" component={Trailer} durationInFrames={360} fps={30} width={1920} height={1080} />
);
