import os
ENTRY = 'STUDIO LOCK — 6 slots, 1 catalog:\n[PROMPT] Studio photo of {{PRODUCT:material+color+size}}, {{POSE:front 3/4, label to camera}}, on {{BG:seamless matte #F2F2F0 sweep}}, {{LIGHT:softbox upper-left 45°, fill card right, faint rear rim}}, {{CAMERA:eye-level, lens 85mm f/8, 75% frame, sharp}}, {{STYLE:e-commerce hero, true color, soft shadow}}.\nLOCK: one product; exact proportions/logo/cap+seams; no props/hands/text/watermark. Negative: blur, warp, extras, gradient BG, glare on label; glass/metal: black cards, no reflections.\nEXAMPLE: sage ceramic mug 350ml, handle right, #F2F2F0 sweep, softbox 45°+fill+rim, lens 85mm f/8 eye-level, 75% frame, true color, soft shadow.\nSWAP only PRODUCT+POSE; never light/BG/camera. CHECK: label reads at thumbnail, whites neutral, unclipped.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
