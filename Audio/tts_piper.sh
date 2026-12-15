#!/usr/bin/env bash
# نص → صوت عربي (فصحى) باستخدام Piper. سريع جداً وبيشتغل على المعالج.
#
# الاستخدام:
#   bash Audio/tts_piper.sh "النص هنا" out/voice.wav
#   bash Audio/tts_piper.sh --file script.txt out/voice.wav
#
# ملاحظة: الأصوات العربية فصحى (ar_JO-kareem / ar_JO-clartts)، مش مصرية.
set -euo pipefail

VOICE="${PIPER_VOICE:-ar_JO-kareem-medium}"

if [ $# -lt 2 ]; then
  echo "الاستخدام: bash Audio/tts_piper.sh \"النص\" out.wav"
  echo "        أو: bash Audio/tts_piper.sh --file script.txt out.wav"
  exit 1
fi

if [ "$1" = "--file" ]; then
  TEXT="$(cat "$2")"
  OUT="$3"
else
  TEXT="$1"
  OUT="$2"
fi

mkdir -p "$(dirname "$OUT")"

# بنجرّب الأمرين: piper المثبّت كأداة، أو كوحدة بايثون
if command -v piper >/dev/null 2>&1; then
  printf '%s' "$TEXT" | piper --model "$VOICE" --output_file "$OUT"
elif python3 -c "import piper" >/dev/null 2>&1; then
  printf '%s' "$TEXT" | python3 -m piper --model "$VOICE" --output_file "$OUT"
else
  echo "Piper مش مثبّت. شغّل: pip install piper-tts"
  echo "وبعدها نزّل الصوت: python -m piper.download_voices $VOICE"
  exit 1
fi

echo "✅ الصوت اتعمل: $OUT"
