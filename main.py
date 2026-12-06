"""Best AI Video Formula for Animation — LOCK-3 AI ANIMATION.

Formula: lock Milo the small orange tabby (big green eyes, blue knitted
scarf), seed 4177 and one voice ID (milo-warm) across three scenes, so
character, sound and quality stay consistent from storyboard to final edit.

The three scenes: S1 Milo walks in gentle rain with the lantern unlit,
S2 the lantern glows gold and rain turns to sparkles, S3 Milo shares the
light with friends under one umbrella. Each scene carries its last frame
forward as the next scene's first frame plus its reference image.
"""

import os
from pathlib import Path

ENTRY = (
    "FORMULA: LOCK-3 AI ANIMATION. 1) CHARACTER SHEET (paste verbatim every scene): "
    '"Milo, small orange tabby, big green eyes, blue knitted scarf." + ref image '
    "milo_ref.png + seed 4177 locked. 2) PROMPT TEMPLATE: \"[STYLE] [CHARACTER SHEET] "
    "[ACTION] [SETTING] [LIGHT] [CAMERA] --seed 4177 --ar 9:16\". 3) WORKFLOW: sheet > "
    "storyboard 3 scenes > stills (Midjourney/Kling image) > video (Kling/Runway Gen-4 "
    "image-to-video, ref image on) > voice (ElevenLabs, one voice ID per character) > edit "
    "(CapCut). 4) SOUND: rain loop -18dB, piano 60bpm, Milo meow = voice ID milo-warm only. "
    "5) QUALITY: 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 5/10, same negative "
    "prompt every scene. SCENES: S1 Milo walks in gentle rain, lantern unlit. S2 lantern "
    "glows gold, rain turns sparkles. S3 Milo shares light with friends under one umbrella. "
    "CARRY-OVER: last frame of each scene = first frame + ref image of next; re-check sheet, "
    "seed, voice ID before every render."
)


def validate(text: str) -> str:
    """Gate: entry must be 1-1000 characters and not only whitespace."""
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000 characters")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate(ENTRY)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
