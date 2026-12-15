#!/usr/bin/env python3
"""تحويل فكرة لسكريبت مشاهد جاهز (project.json) بيتنفّذ على طول.

مثال:
    python Scripts/02_script.py --channel kids --idea "فكرة الحلقة" --out projects/ep01
"""
import argparse
import json
import os
import re
import sys

from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ask_ollama = import_module("01_ideas").ask_ollama

CHANNELS = {
    "kids": ("Scripts/prompts/kids_ar.txt", 5, "1080x1920"),
    "horror": ("Scripts/prompts/horror_ar.txt", 5, "1080x1920"),
    "promo": ("Scripts/prompts/promo_ar.txt", 4, "1080x1920"),
    "english": ("Scripts/prompts/english_kids.txt", 5, "1080x1920"),
}


def extract_json(text: str) -> dict:
    """الموديلات المحلية ساعات بتحط ```json حوالين الرد، بنشيلها."""
    text = text.strip()
    text = re.sub(r"^```(?:json)?|```$", "", text, flags=re.MULTILINE).strip()
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        sys.exit("الموديل مرجّعش JSON. جرّب تاني أو غيّر الموديل.")
    return json.loads(text[start : end + 1])


def main() -> None:
    p = argparse.ArgumentParser(description="فكرة → سكريبت مشاهد")
    p.add_argument("--channel", choices=sorted(CHANNELS), default="kids")
    p.add_argument("--idea", required=True)
    p.add_argument("--out", default="projects/new", help="مجلد المشروع")
    p.add_argument("--model", default="qwen2.5:7b")
    p.add_argument("--host", default="http://localhost:11434")
    args = p.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(root)

    style_file, n_scenes, size = CHANNELS[args.channel]
    style = open(style_file, encoding="utf-8").read()

    prompt = (
        f"{style}\n\n"
        f"الفكرة: {args.idea}\n"
        f"اكتب السكريبت في {n_scenes} مشاهد بالظبط.\n"
        "كل مشهد لازم يكون بيتقال في ٤–٦ ثواني (٦–١٥ كلمة).\n"
        "image_prompt يكون بالإنجليزي ووصف مشهد واحد واضح."
    )

    data = extract_json(ask_ollama(args.host, args.model, prompt))
    scenes = data.get("scenes", [])
    if not scenes:
        sys.exit("مفيش مشاهد في الرد. جرّب تاني.")

    project = {
        "title": data.get("title", args.idea),
        "channel": args.channel,
        "size": size,
        "fps": 30,
        "voice": "voice/voice.wav",
        "music": "",
        "music_volume": 0.12,
        "font": "Cairo",
        "scenes": [
            {
                "image": f"images/scene_{i + 1:02d}.png",
                "narration": s.get("narration", ""),
                "on_screen": s.get("on_screen", ""),
                "image_prompt": s.get("image_prompt", ""),
            }
            for i, s in enumerate(scenes)
        ],
    }

    for sub in ("images", "voice", "subs", "out"):
        os.makedirs(os.path.join(args.out, sub), exist_ok=True)
    path = os.path.join(args.out, "project.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(project, f, ensure_ascii=False, indent=2)

    print(f"✅ اتكتب {len(project['scenes'])} مشهد في {path}")
    for i, s in enumerate(project["scenes"], 1):
        print(f"  {i}. {s['narration']}")


if __name__ == "__main__":
    main()
