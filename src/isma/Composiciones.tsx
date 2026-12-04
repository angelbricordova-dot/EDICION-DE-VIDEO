import { Composition, Folder } from "remotion";
import { DUR_THE_ROCK, PropsTheRock, TheRock } from "./TheRock";

// Isma rCastro (shorts de música), docs/isma.md.
export const ComposicionesIsma: React.FC = () => (
  <Folder name="Isma">
    <Composition id="IsmaTheRock" component={TheRock} durationInFrames={Math.round(DUR_THE_ROCK * 30)} fps={30} width={1080} height={1920} defaultProps={{ audio: "isma/mezcla.wav" } satisfies PropsTheRock} />
  </Folder>
);
