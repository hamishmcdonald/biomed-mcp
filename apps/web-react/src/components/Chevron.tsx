export type ChevronDir = "up" | "down" | "left" | "right";

/** Solid triangular chevron; points down by default and is rotated via CSS for other directions. */
export function Chevron({ dir = "down" }: { dir?: ChevronDir }) {
  return (
    <svg className={`chev chev-${dir}`} viewBox="0 0 10 10" aria-hidden="true" focusable="false">
      <path d="M1.5 3h7L5 7.5z" />
    </svg>
  );
}
