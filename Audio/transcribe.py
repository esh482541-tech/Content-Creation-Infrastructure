#!/usr/bin/env python3
"""تحويل الصوت لنص + ملف ترجمة SRT بتوقيت (faster-whisper).

مثال:
    python Audio/transcribe.py --audio voice/voice.wav --out subs/voice.srt --language ar
    python Audio/transcribe.py --audio voice/voice.wav --out subs/voice.srt --words
"""
import argparse
import os
import sys


def srt_time(t: float) -> str:
    h, rem = divmod(max(t, 0.0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def main() -> None:
    p = argparse.ArgumentParser(description="صوت → نص + SRT")
    p.add_argument("--audio", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--language", default="ar")
    p.add_argument("--model", default="small", help="tiny / base / small / medium / large-v3")
    p.add_argument("--words", action="store_true", help="توقيت كل كلمة (أدق، أبطأ)")
    p.add_argument("--max-chars", type=int, default=42, help="أقصى حروف في سطر الترجمة")
    args = p.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("محتاج faster-whisper. شغّل: pip install faster-whisper")

    if not os.path.exists(args.audio):
        sys.exit(f"مفيش ملف بالاسم ده: {args.audio}")
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    # int8 على المعالج: أبطأ شوية من كارت الشاشة بس شغال على أي جهاز
    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        args.audio,
        language=args.language,
        word_timestamps=args.words,
        vad_filter=True,
        beam_size=5,
    )

    lines, idx = [], 1
    for seg in segments:
        text = seg.text.strip()
        if not text:
            continue
        if len(text) > args.max_chars and len(text.split()) > 3:
            # نقسم الجملة الطويلة لنصين على قد الشاشة
            words = text.split()
            mid = len(words) // 2
            parts = [" ".join(words[:mid]), " ".join(words[mid:])]
            span = (seg.end - seg.start) / 2
            for i, part in enumerate(parts):
                start = seg.start + span * i
                lines.append(f"{idx}\n{srt_time(start)} --> {srt_time(start + span)}\n{part}\n")
                idx += 1
        else:
            lines.append(f"{idx}\n{srt_time(seg.start)} --> {srt_time(seg.end)}\n{text}\n")
            idx += 1

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✅ {idx - 1} سطر ترجمة في {args.out}")
    print(f"   اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.0%})")


if __name__ == "__main__":
    main()
