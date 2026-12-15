#!/usr/bin/env bash
# حرق ترجمة على فيديو موجود.
# الاستخدام: bash Video_Automation/burn_subs.sh in.mp4 subs/voice.srt out.mp4 [font]
set -euo pipefail

IN="${1:?محتاج ملف الفيديو}"
SRT="${2:?محتاج ملف الترجمة}"
OUT="${3:?محتاج اسم الملف الناتج}"
FONT="${4:-Cairo}"

HERE="$(cd "$(dirname "$0")" && pwd)"
ASS="${SRT%.srt}.ass"

python3 "$HERE/srt_to_ass.py" --srt "$SRT" --out "$ASS" --font "$FONT"

mkdir -p "$(dirname "$OUT")"
# لو عندك خط في مجلد fonts جنب الفيديو، بنستخدمه
FONTS_DIR=""
if [ -d "fonts" ]; then FONTS_DIR=":fontsdir=fonts"; fi

ffmpeg -y -i "$IN" -vf "ass=${ASS}${FONTS_DIR}" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 192k "$OUT"

echo "✅ الترجمة اتحرقت: $OUT"
