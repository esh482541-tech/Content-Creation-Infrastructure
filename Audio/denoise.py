#!/usr/bin/env python3
"""تنضيف تسجيل الصوت: شيل الدوشة وظبط المستوى.

مثال:
    python Audio/denoise.py --in raw.wav --out voice/voice.wav
"""
import argparse
import os
import shutil
import subprocess
import sys


def have(cmd: str) -> bool:
    return shutil.which(cmd) is not None


def run(cmd: list) -> None:
    print("▶ " + " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> None:
    p = argparse.ArgumentParser(description="تنضيف الصوت")
    p.add_argument("--in", dest="src", required=True)
    p.add_argument("--out", dest="dst", required=True)
    p.add_argument(
        "--mode",
        choices=["auto", "deepfilter", "ffmpeg"],
        default="auto",
        help="auto: DeepFilterNet لو موجود وإلا FFmpeg",
    )
    args = p.parse_args()

    if not os.path.exists(args.src):
        sys.exit(f"مفيش ملف بالاسم ده: {args.src}")
    os.makedirs(os.path.dirname(os.path.abspath(args.dst)), exist_ok=True)

    use_df = args.mode == "deepfilter" or (args.mode == "auto" and have("deepFilter"))

    if use_df and have("deepFilter"):
        tmp = args.dst + ".df.wav"
        run(["deepFilter", args.src, "-o", os.path.dirname(os.path.abspath(tmp)) or "."])
        # DeepFilterNet بيحط الناتج جنب الملف الأصلي بنفس الاسم
        produced = os.path.join(
            os.path.dirname(os.path.abspath(args.src)),
            os.path.splitext(os.path.basename(args.src))[0] + "_DeepFilterNet3.wav",
        )
        if os.path.exists(produced):
            shutil.move(produced, tmp)
        if os.path.exists(tmp):
            run([
                "ffmpeg", "-y", "-i", tmp,
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                "-ar", "48000", "-ac", "1", args.dst,
            ])
            os.remove(tmp)
            print(f"✅ اتنضّف بـ DeepFilterNet: {args.dst}")
            return
        print("DeepFilterNet مطلعش ملف، بنكمّل بـ FFmpeg.")

    # خطة FFmpeg: شيل الدوشة + ضبط المستوى + توحيد المعدل
    run([
        "ffmpeg", "-y", "-i", args.src,
        "-af",
        "highpass=f=80,lowpass=f=12000,"
        "afftdn=nf=-25,"
        "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "48000", "-ac", "1", args.dst,
    ])
    print(f"✅ اتنضّف بـ FFmpeg: {args.dst}")


if __name__ == "__main__":
    main()
