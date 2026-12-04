import { ComposicionesAngelica } from "./angelica/Composiciones";
import { ComposicionesCamis11 } from "./camis11/Composiciones";
import { ComposicionesCesar } from "./cesar/Composiciones";
import { ComposicionesSanti } from "./santi/Composiciones";
import { ComposicionesVicens } from "./vicens/Composiciones";
import { ComposicionesGlowup } from "./glowup/Composiciones";
import { ComposicionesInmobiliaria } from "./inmobiliaria/Composiciones";
import { ComposicionesKatia } from "./katia/Composiciones";
import { ComposicionesMarryto } from "./marryto/Composiciones";
import { ComposicionesIsma } from "./isma/Composiciones";
import { ComposicionesIvm } from "./ivm/Composiciones";
import { ComposicionesPaul } from "./paul/Composiciones";
import { ComposicionesPollichris } from "./pollichris/Composiciones";
import { ComposicionesPronosticos } from "./pronosticos/Composiciones";
import { ComposicionesPruebas } from "./prueba/Composiciones";
import { ComposicionesShimon } from "./shimon/Composiciones";
import { ComposicionesPulpo } from "./pulpo/Composiciones";
import { ComposicionesTuBodega } from "./tubodega/Composiciones";
import { ComposicionesTucacas } from "./tucacas/Composiciones";

// Cada cliente o proyecto registra sus composiciones en src/<proyecto>/Composiciones.tsx y
// sale en su propia carpeta de Remotion Studio. Un cliente nuevo: carpeta nueva + una línea aquí.
export const RemotionRoot: React.FC = () => (
  <>
    <ComposicionesIsma />
    <ComposicionesAngelica />
    <ComposicionesPollichris />
    <ComposicionesMarryto />
    <ComposicionesKatia />
    <ComposicionesShimon />
    <ComposicionesGlowup />
    <ComposicionesPaul />
    <ComposicionesPronosticos />
    <ComposicionesInmobiliaria />
    <ComposicionesTuBodega />
    <ComposicionesCesar />
      <ComposicionesSanti />
      <ComposicionesVicens />
      <ComposicionesCamis11 />
    <ComposicionesTucacas />
    <ComposicionesPulpo />
    <ComposicionesIvm />
    <ComposicionesPruebas />
  </>
);
