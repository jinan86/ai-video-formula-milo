"""Best AI Video Formula for Animation — LOCK-3 formula.

Repeatable workflow that locks character (Milo the orange tabby,
seed 4177), sound (one voice ID per character), and quality
(1080x1920, 24fps, Pixar-style 3D) across a 3-scene short:
Milo walks in gentle rain, finds a glowing lantern, and shares
its light with friends under one umbrella.

Writes the entry text to $OUTPUT_PATH (default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    'FORMULA: LOCK-3 AI ANIMATION. 1) CHARACTER SHEET (paste verbatim every scene): '
    '"Milo, small orange tabby, big green eyes, blue knitted scarf." + ref image milo_ref.png + seed 4177 locked. '
    '2) PROMPT TEMPLATE: "[STYLE] [CHARACTER SHEET] [ACTION] [SETTING] [LIGHT] [CAMERA] --seed 4177 --ar 9:16". '
    '3) WORKFLOW: sheet > storyboard 3 scenes > stills (Midjourney/Kling image) > video (Kling/Runway Gen-4 image-to-video, ref image on) > voice (ElevenLabs, one voice ID per character) > edit (CapCut). '
    '4) SOUND: rain loop -18dB, piano 60bpm, Milo meow = voice ID milo-warm only. '
    '5) QUALITY: 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 5/10, same negative prompt every scene. '
    'SCENES: S1 Milo walks in gentle rain, lantern unlit. S2 lantern glows gold, rain turns sparkles. '
    'S3 Milo shares light with friends under one umbrella. '
    'CARRY-OVER: last frame of each scene = first frame + ref image of next; re-check sheet, seed, voice ID before every render.'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
