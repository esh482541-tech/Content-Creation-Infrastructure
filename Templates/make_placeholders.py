#!/usr/bin/env python3
"""صور مبدئية للمشاهد، عشان تقدر تشوف الفيديو كامل من غير أي موديل توليد.

بتعمل صورة لكل مشهد فيها رقم المشهد ونصه، بتدرّج لوني حسب نوع القناة.

مثال:
    python Templates/make_placeholders.py --project projects/ep01/project.json
"""
import argparse
import json
import os
import sys

PALETTES = {
    "kids": ((255, 214, 102), (255, 138, 128)),
    "horror": ((30, 30, 40), (90, 20, 30)),
    "promo": ((0, 170, 190), (0, 90, 160)),
    "english": ((150, 220, 255), (90, 140, 255)),
    "default": ((40, 40, 60), (120, 120, 180)),
}

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
    "C:/Windows/Fonts/arial.ttf",
    "C:/Windows/Fonts/tahoma.ttf",
]


def find_font():
    """بندوّر على خط بيدعم العربي: fc-match الأول، وبعدها مسارات معروفة."""
    try:
        import subprocess

        out = subprocess.run(
            ["fc-match", "-f", "%{file}", "Noto Kufi Arabic"],
            capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        if out and os.path.exists(out):
            return out
    except Exception:
        pass
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return path
    return None


def main() -> None:
    p = argparse.ArgumentParser(description="صور مبدئية")
    p.add_argument("--project", required=True)
    args = p.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        sys.exit("محتاج Pillow: pip install pillow")

    pdir = os.path.dirname(os.path.abspath(args.project))
    data = json.load(open(args.project, encoding="utf-8"))
    w, h = (int(x) for x in str(data.get("size", "1080x1920")).lower().split("x"))
    top, bottom = PALETTES.get(data.get("channel", "default"), PALETTES["default"])

    def draw_ar(draw, xy, text, font):
        """العربي محتاج تشكيل حروف واتجاه من اليمين. Pillow بيعملها لو raqm متاح،
        وإلا بنستخدم arabic_reshaper، وإلا منكتبش عربي مكسّر."""
        try:
            draw.text(xy, text, font=font, fill=(255, 255, 255), direction="rtl", language="ar")
            return True
        except Exception:
            pass
        try:
            import arabic_reshaper
            from bidi.algorithm import get_display

            draw.text(xy, get_display(arabic_reshaper.reshape(text)), font=font, fill=(255, 255, 255))
            return True
        except Exception:
            return False

    # خطين: واحد للعربي وواحد للاتيني. خط العربي مش دايمًا فيه حروف لاتينية،
    # فلو استخدمنا واحد بس بتطلع مربعات فاضية.
    ar_path = find_font()
    latin_path = next((p for p in FONT_CANDIDATES if os.path.exists(p)), ar_path)
    font_big = ImageFont.truetype(latin_path, 90) if latin_path else ImageFont.load_default()
    font_small = ImageFont.truetype(latin_path, 48) if latin_path else ImageFont.load_default()
    font_ar = ImageFont.truetype(ar_path, 48) if ar_path else font_small

    for i, scene in enumerate(data["scenes"], 1):
        out = os.path.join(pdir, scene["image"])
        os.makedirs(os.path.dirname(out), exist_ok=True)

        img = Image.new("RGB", (w, h))
        draw = ImageDraw.Draw(img)
        # تدرّج عمودي بسيط
        for y in range(h):
            t = y / max(h - 1, 1)
            draw.line(
                [(0, y), (w, y)],
                fill=tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3)),
            )

        draw.text((60, 90), f"SCENE {i}", font=font_big, fill=(255, 255, 255))
        text = scene.get("on_screen") or scene.get("narration", "")
        ok = False
        if text:
            # بنقسّم النص لأسطر قصيرة عشان يبان على الموبايل
            lines = [text[j : j + 24] for j in range(0, len(text), 24)][:6]
            y = 240
            for line in lines:
                if draw_ar(draw, (60, y), line, font_ar):
                    ok = True
                y += 64
        if not ok:
            draw.text((60, 240), "placeholder image", font=font_small, fill=(255, 255, 255))

        img.save(out)
        print(f"  ✅ {out}")

    print("الصور المبدئية جاهزة. الخطوة اللي بعدها: Video_Automation/make_short.py")


if __name__ == "__main__":
    main()
