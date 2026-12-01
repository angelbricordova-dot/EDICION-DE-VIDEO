import React from "react";
import { Composition, Folder } from "remotion";
import { Lirios } from "./Lirios";
import guion from "./guion.json";

// Proyecto personal de Alejandro: video de cumpleaños "Considera los lirios" para Angélica.
export const ComposicionesAngelica: React.FC = () => (
  <Folder name="Angelica">
    <Composition id="Lirios" component={Lirios} durationInFrames={Math.round(guion.duracion * guion.fps)} fps={guion.fps}
      width={1080} height={1920} defaultProps={{ subtitulos: true }} />
    <Composition id="LiriosSinSubtitulos" component={Lirios} durationInFrames={Math.round(guion.duracion * guion.fps)} fps={guion.fps}
      width={1080} height={1920} defaultProps={{ subtitulos: false }} />
  </Folder>
);
