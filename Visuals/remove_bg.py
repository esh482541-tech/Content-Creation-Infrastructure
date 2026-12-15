#!/usr/bin/env python3
"""شيل خلفية كل الصور في مجلد (rembg).

مثال:
    python Visuals/remove_bg.py --in projects/ep01/images --out projects/ep01/images_cut
"""
import argparse
import os
import sys

EXTS = (".png", ".jpg", ".jpeg", ".webp")


def main() -> None:
    p = argparse.ArgumentParser(description="شيل الخلفية")
    p.add_argument("--in", dest="src", required=True)
    p.add_argument("--out", dest="dst", required=True)
    p.add_argument("--model", default="u2net", help="u2net / isnet-general-use / birefnet-general")
    args = p.parse_args()

    try:
        from rembg import remove, new_session
    except ImportError:
        sys.exit("محتاج rembg: pip install rembg")

    if not os.path.isdir(args.src):
        sys.exit(f"مفيش مجلد بالاسم ده: {args.src}")
    os.makedirs(args.dst, exist_ok=True)

    session = new_session(args.model)
    done = 0
    for name in sorted(os.listdir(args.src)):
        if not name.lower().endswith(EXTS):
            continue
        src = os.path.join(args.src, name)
        dst = os.path.join(args.dst, os.path.splitext(name)[0] + ".png")
        with open(src, "rb") as f:
            result = remove(f.read(), session=session)
        with open(dst, "wb") as f:
            f.write(result)
        done += 1
        print(f"  ✅ {name}")

    print(f"خلصنا {done} صورة في {args.dst}")


if __name__ == "__main__":
    main()
