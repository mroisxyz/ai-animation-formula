import os

ENTRY = (
    "TOOL CHAIN: Midjourney keyframes -> Kling 1.6 image-to-video -> ElevenLabs voice -> Suno score -> CapCut edit. "
    "CHARACTER LOCK: sheet 'Milo, small orange tabby, big green eyes, blue knitted scarf'; one ref image; seed 4242 every scene; paste [REF Milo] in each prompt. "
    "PROMPT TEMPLATE: '[REF Milo] [SHOT], [ACTION], Pixar-style 3D, soft warm light, 9:16, 24fps, slow dolly, no cuts'. "
    "WORKFLOW: 1) sheet+ref; 2) keyframe each scene at 1080x1920; 3) Kling i2v, seed 4242, motion 4/10, 5s; 4) same ElevenLabs voice_id per meow; 5) one Suno piano bed; 6) cut on beat. "
    "SCENES: S1 'Milo walks alone in rain, lantern unlit, slow push-in'; S2 'lantern glows warm gold, rain turns to sparkles'; S3 'Milo shares light with friends under one umbrella, wide'. "
    "SOUND: one meow voice, soft rain loop, 60bpm piano, duck music -6dB under voice. "
    "QUALITY: 1080x1920, one Pixar style, 24fps. "
    "CARRY: reuse ref, seed and voice_id every scene; compare frame 1 to the sheet before the next render."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
assert 1 <= len(ENTRY) <= 1000, "entry must fit the bounty's 1000-character gate"
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
