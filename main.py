"""Best AI Video Formula for Animation — Milo and the Rain Lantern.

Deterministic, stdlib-only: writes the formula text (variant v11r1,
the pairwise tournament champion, fixed (friends' choir voice)) to /output/entry.txt. No randomness,
no clock, no network. Output directory comes from MAKEFUN_OUTPUT_DIR
when set.
"""

import os


FORMULA = "TOOL CHAIN: Midjourney — sheet + ref image; image-to-video — Kling img2vid; voice — ElevenLabs, one voice per character, Milo warm meow, friends one shared choir voice; mix — DaVinci Resolve.\nTEMPLATE: [CHAR]+[ACTION]+[PROP]+[LIGHT]+[CAMERA]; 9:16, 24fps, Pixar-style 3D, soft warm light, seed 4177 fixed, slow push-in, smooth motion.\nCHARACTER LOCK: Milo, small orange tabby, big green eyes, blue knitted scarf; Midjourney sheet v1, seed 4177, ref image every scene.\nSOUND LOCK: rain -18dB, soft piano -12dB, meow -6dB, choir -9dB; music: soft piano loop, 12s.\nQUALITY LOCK: one style, zero flicker, frame QC in DaVinci.\nSCENES (4s each): S1 Milo in blue scarf walks alone in drizzle, unlit paper lantern in paw, closed umbrella. S2 Milo in blue scarf lifts lantern, warm gold light, rain turns to sparkle, umbrella opens above. S3 Milo in blue scarf shares lantern light with friends under one big umbrella, rain soft, piano warm.\nDrift? Reseed 4177, re-attach ref, re-render, re-mix in DaVinci."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
