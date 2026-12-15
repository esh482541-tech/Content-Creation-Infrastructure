#!/usr/bin/env python3
"""تحويل نص لعربي بصوت مستنسخ من عيّنة (Chatterbox Multilingual).

⚠️ مهم: Chatterbox موديل MIT ولسه شغال، بس الشركة صاحبتها أعلنت في أغسطس ٢٠٢٦
إنها وقفت تطويره (retired research). بنستخدمه للتجربة، ومش عمود أساسي في الشغل.

مثال:
    python Audio/tts_chatterbox.py --text "النص" --out out/voice.wav
    python Audio/tts_chatterbox.py --text-file script.txt --ref my_voice.wav --out out/voice.wav
"""
import argparse
import os
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="Chatterbox TTS عربي")
    p.add_argument("--text", default="")
    p.add_argument("--text-file", default="")
    p.add_argument("--out", default="out/voice.wav")
    p.add_argument("--ref", default="", help="ملف صوتك (١٠–٢٠ ثانية) لاستنساخ النبرة")
    p.add_argument("--language", default="ar")
    p.add_argument("--device", default="cpu", choices=["cpu", "cuda", "mps"])
    p.add_argument("--exaggeration", type=float, default=0.5)
    args = p.parse_args()

    text = args.text or (open(args.text_file, encoding="utf-8").read() if args.text_file else "")
    if not text.strip():
        sys.exit("محتاج نص: --text أو --text-file")

    try:
        import torch
        import torchaudio as ta
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    except ImportError:
        sys.exit("محتاج المكتبة: pip install chatterbox-tts")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    model = ChatterboxMultilingualTTS.from_pretrained(device=args.device, t3_model="v3")
    if args.ref:
        if not os.path.exists(args.ref):
            sys.exit(f"مفيش ملف صوت بالاسم ده: {args.ref}")
        model.prepare_conditionals(args.ref, exaggeration=args.exaggeration)

    wav = model.generate(text, language_id=args.language)
    ta.save(args.out, wav, model.sr)
    print(f"✅ الصوت اتعمل: {args.out}")
    print("   راجعه بأذنك قبل ما تحرقه على الفيديو.")


if __name__ == "__main__":
    main()
