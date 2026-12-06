"""Best AI Video Formula for Animation — Milo and the Rain Lantern.

Deterministic, stdlib-only: writes the formula text (variant v01,
the initial champion) to /output/entry.txt. No randomness, no clock,
no network. Output directory comes from MAKEFUN_OUTPUT_DIR when set.
"""

import os

FORMULA = "BEST AI VIDEO FORMULA — LOCK CHARACTER, SOUND & QUALITY\nTEMPLATE: [CHAR]+[ACTION]+[PROP]+[LIGHT]+[CAMERA]; 9:16, 24fps, Pixar-style 3D, soft warm light, seed 4177 fixed.\nWORKFLOW: 1) Character sheet first. 2) Reference image per scene. 3) Image-to-video. 4) Sound mix. 5) Frame-by-frame QC.\nLOCKS: Character — same sheet, seed 4177, ref image every scene. Sound — one voice per character; Milo's warm meow only. Music — soft piano -12dB, rain -18dB, meow -6dB. Quality — one style, slow push-in, smooth motion, zero flicker.\nSCENES (4s each, 12s total): S1 Milo in blue knitted scarf walks alone in drizzle, unlit paper lantern in paw, closed umbrella tucked under his arm. S2 Milo in blue scarf lifts the lantern, warm gold light, rain turns to sparkle, umbrella opens above him. S3 Milo in blue scarf shares lantern light with friends under one big umbrella, rain soft, piano warm.\nREPEAT template+locks per scene; if a frame drifts, re-seed 4177, re-attach ref image, re-render."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
