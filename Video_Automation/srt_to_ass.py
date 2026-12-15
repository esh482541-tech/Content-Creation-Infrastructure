#!/usr/bin/env python3
"""تحويل SRT لـ ASS بتنسيق عربي مضبوط (خط، حدود، مكان، اتجاه).

مثال:
    python Video_Automation/srt_to_ass.py --srt subs/voice.srt --out subs/voice.ass --font Cairo
"""
import argparse
import os
import re
import sys

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{font},{size},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,{outline},1,2,{ml},{mr},{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ass_time(t: str) -> str:
    """00:00:01,500 → 0:00:01.50"""
    m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+)", t.strip())
    if not m:
        raise ValueError(t)
    h, mi, s, ms = m.groups()
    cs = int(ms.ljust(3, "0")[:3]) // 10
    return f"{int(h)}:{int(mi):02d}:{int(s):02d}.{cs:02d}"


def parse_srt(text: str):
    blocks = re.split(r"\n\s*\n", text.strip())
    for block in blocks:
        lines = [l for l in block.splitlines() if l.strip()]
        if len(lines) < 2:
            continue
        idx = 0
        if "-->" not in lines[0]:
            idx = 1
        if idx >= len(lines) or "-->" not in lines[idx]:
            continue
        start, end = [p.strip() for p in lines[idx].split("-->")]
        body = " ".join(l.strip() for l in lines[idx + 1:]).strip()
        if body:
            yield start, end, body


def main() -> None:
    p = argparse.ArgumentParser(description="SRT → ASS عربي")
    p.add_argument("--srt", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--font", default="Cairo")
    p.add_argument("--size", type=int, default=64, help="حجم الخط (على ارتفاع ١٩٢٠)")
    p.add_argument("--outline", type=float, default=3.0)
    p.add_argument("--margin-v", type=int, default=170, help="المسافة من تحت")
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    args = p.parse_args()

    if not os.path.exists(args.srt):
        sys.exit(f"مفيش ملف ترجمة بالاسم ده: {args.srt}")

    src = open(args.srt, encoding="utf-8-sig").read()
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(HEADER.format(
            w=args.width, h=args.height, font=args.font, size=args.size,
            outline=args.outline, ml=90, mr=90, mv=args.margin_v,
        ))
        n = 0
        for start, end, body in parse_srt(src):
            # الأسطر الطويلة بتتقسم، عشان النص يبان كامل على الموبايل
            words = body.split()
            if len(words) > 7:
                mid = len(words) // 2
                body = " ".join(words[:mid]) + r"\N" + " ".join(words[mid:])
            f.write(f"Dialogue: 0,{ass_time(start)},{ass_time(end)},Default,,0,0,0,,{body}\n")
            n += 1

    print(f"✅ {n} سطر في {args.out}")


if __name__ == "__main__":
    main()
