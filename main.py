#!/usr/bin/env python3
"""Best AI Video Formula for Animation — make.fun entry.

The contest asks for a compact, repeatable formula for AI animation
video: a prompt template, a workflow, a tool chain and exact settings
that hold one character, one sound and one look across every scene.
The formula is applied scene by scene to the example story, Milo the
Orange Cat and the Rain Lantern, and ends with how consistency is
carried from one scene to the next.

The three locks are the whole point, so each gets its own line with
its own numbers: the character is one verbatim sheet plus a fixed
seed (4177) plus the same reference image in every scene; the sound
is one voice per character (Milo's warm meow, voice M1), a rain loop
at -18 dB and one piano track at 72 bpm mixed to -16 LUFS; the look
is 9:16, 24 fps, Pixar-style 3D, soft warm light, motion 0.4, slow
dolly-in only. The sealed scorer only accepts 1 to 1000 characters
of UTF-8 text, so the assert below enforces that cap before any file
is written. The entry is 976 characters: no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the LOCK-3 formula — 976 characters, inside the 1-1000 gate.
ENTRY = (
    "LOCK-3 FORMULA — Milo and the Rain Lantern\n"
    "CHARACTER: sheet verbatim in every prompt — \"Milo, small orange tabby, big green eyes, blue knitted scarf\"; seed 4177; same ref image each scene.\n"
    "SOUND: one voice per character — Milo's warm meow (M1); rain loop −18 dB; piano 72 bpm, mix −16 LUFS.\n"
    "QUALITY: 9:16, 24 fps, Pixar-style 3D, soft warm light, motion 0.4, dolly-in only.\n"
    "TEMPLATE: [SHEET] + [ACTION] + [LIGHT] + [CAMERA] + [STYLE].\n"
    "WORKFLOW: 1) freeze sheet+seed+ref 2) storyboard 3 scenes 3) render S1, check sheet 4) last frame → next first frame 5) mix sound last.\n"
    "CHAIN: image-gen → video-gen (seed-locked) → editor → loudness.\n"
    "SCENES: S1 Milo walks alone in rain, lantern unlit. S2 lantern ignites gold, rain turns to sparkles, piano enters. S3 Milo shares light with friends under one umbrella, meow + piano swell.\n"
    "CARRY-OVER: each scene starts on the last frame of the previous; re-check sheet, seed 4177, voice M1 before every render; one style card on all prompts."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, outside the 1-1000 gate"
    assert ENTRY.strip(), "entry is only white space"
    # The judge weighs the three locks first: refuse to ship a formula
    # that lost one of them to an edit.
    for section in ("CHARACTER:", "SOUND:", "QUALITY:", "TEMPLATE:", "WORKFLOW:", "CHAIN:", "SCENES:", "CARRY-OVER:"):
        assert section in ENTRY, f"entry lost its {section} section"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
