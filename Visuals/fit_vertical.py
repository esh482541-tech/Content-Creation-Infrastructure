#!/usr/bin/env python3
"""ظبط أي صورة على مقاس عمودي ١٠٨٠×١٩٢٠ (قص أو حشو ضبابي).

مثال:
    python Visuals/fit_vertical.py --in projects/ep01/images --out projects/ep01/images_916
    python Visuals/fit_vertical.py --in a.jpg --out b.jpg --pad
"""
import argparse
import os
import sys

EXTS = (".png", ".jpg", ".jpeg", ".webp")


def fit_cover(img, size):
    """قص من الجناب لملء المقاس."""
    from PIL import ImageOps

    return ImageOps.fit(img, size, method=3)  # 3 = LANCZOS


def fit_pad(img, size, blur=28):
    """الصورة كاملة في النص + خلفية مموّهة منها."""
    from PIL import Image, ImageFilter

    w, h = size
    bg = fit_cover(img, size).filter(ImageFilter.GaussianBlur(blur))
    fg = img.copy()
    fg.thumbnail(size, 3)
    bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2), fg if fg.mode == "RGBA" else None)
    return bg


def main() -> None:
    p = argparse.ArgumentParser(description="ظبط المقاس العمودي")
    p.add_argument("--in", dest="src", required=True)
    p.add_argument("--out", dest="dst", required=True)
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    p.add_argument("--pad", action="store_true", help="حشو ضبابي بدل القص")
    args = p.parse_args()

    try:
        from PIL import Image
    except ImportError:
        sys.exit("محتاج Pillow: pip install pillow")

    size = (args.width, args.height)

    def one(src_path: str, dst_path: str) -> None:
        img = Image.open(src_path).convert("RGB")
        out = fit_pad(img, size) if args.pad else fit_cover(img, size)
        out.save(dst_path, quality=95)
        print(f"  ✅ {os.path.basename(dst_path)}")

    if os.path.isdir(args.src):
        os.makedirs(args.dst, exist_ok=True)
        for name in sorted(os.listdir(args.src)):
            if name.lower().endswith(EXTS):
                one(os.path.join(args.src, name), os.path.join(args.dst, name))
    else:
        parent = os.path.dirname(os.path.abspath(args.dst))
        os.makedirs(parent, exist_ok=True)
        one(args.src, args.dst)

    print("خلصنا.")


if __name__ == "__main__":
    main()
