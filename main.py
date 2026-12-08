#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked formula to /output/entry.txt."""
import os

FORMULA = (
    "MILO FORMULA — 'Milo the Orange Cat and the Rain Lantern'\n"
    "CHARACTER LOCK, verbatim in every shot: Milo, small orange tabby, round face, big amber eyes, "
    "white chest patch, ringed tail, red scarf; cel-shaded 3D, warm rim light.\n"
    "SOUND LOCK: rain -18 LUFS; lantern hum 120 Hz sine -30 dB; piano+strings 72 BPM; "
    "no dialogue, soft meows only, pitch-locked.\n"
    "WORKFLOW: 1) Lock character sheet + 3 refs. 2) Storyboard 6 scenes x 8 s. "
    "3) Kling 2.1 image-to-video, seed 42, CFG 7, 24 fps, 16:9, 1024x576. 4) Topaz upscale; "
    "DaVinci grade, one LUT.\n"
    "SCENES: 1 Rainy street: Milo under an awning, rain, dolly-in. 2 Puddles mirror the "
    "lantern glow. 3 Lantern shop: amber blooms, Milo's eyes catch it. 4 Lantern lights: hum swells, "
    "orbit Milo. 5 Lantern rises: orange glow vs blue night. 6 Finale: Milo smiles, "
    "lantern floats up, fade on amber.\n"
    "QUALITY: teal shadows vs amber highlights, 35 mm look, shallow DoF, grain 5%. "
    "Reject shots where scarf, eyes, or tail rings differ; regenerate with the same seed."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote /output/entry.txt ({len(FORMULA)} chars)")

if __name__ == "__main__":
    main()
