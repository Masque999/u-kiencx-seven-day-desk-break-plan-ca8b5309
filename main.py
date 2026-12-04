"""Seven-Day Desk-Break Plan entry.

Writes the plan text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Deterministic: no clock, no randomness, no network, no file reads.
"""

import os

PLAN = (
    "7-Day Desk-Break Plan (5 min a day, no equipment; do it mid-morning or mid-afternoon)\n"
    "Day 1 - Neck: chin tucks x8, ear to shoulder 15s each side, slow shoulder rolls x10, breathing slowly throughout.\n"
    "Day 2 - Eyes: look 20 ft away 20s, blink slowly x10, palm your eyes 20s, eye circles x4 each way.\n"
    "Day 3 - Shoulders: shrug and drop x8, arm circles x8 each way, clasp hands and open chest 20s.\n"
    "Day 4 - Back: feet flat on the floor, seated twist 15s each side, chair cat-cow x6, stand and reach up 10s.\n"
    "Day 5 - Posture: sit tall, feet flat, screen at eye level, squeeze shoulder blades 5s x8, chin tucks x8, stand tall 30s.\n"
    "Day 6 - Hands: spread fingers 5s x5, wrist circles x8 each way, make a fist then stretch x8, shake hands loose between sets.\n"
    "Day 7 - Breathe: in 4s, hold 4s, out 6s x6, shoulders down, then slow neck rolls x4 and shoulder rolls x6.\n"
    "Move gently, never force a stretch. Stop if anything hurts. Each day takes about 5 minutes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"Wrote {len(PLAN)} characters to {path}")


if __name__ == "__main__":
    main()
