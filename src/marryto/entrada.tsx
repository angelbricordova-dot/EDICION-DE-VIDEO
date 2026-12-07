// Entrada solo de Marryto: renderiza sus composiciones sin cargar las de los otros clientes (si falta el material de
// otro proyecto, p. ej. una fuente, el render de Marryto no se cae).  npx remotion render src/marryto/entrada.tsx Marrytod20 …
import { registerRoot } from "remotion";
import { ComposicionesMarryto } from "./Composiciones";

registerRoot(() => <ComposicionesMarryto />);
