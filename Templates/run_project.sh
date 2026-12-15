#!/usr/bin/env bash
# يشغّل المشروع كامل بأمر واحد: صور مبدئية (لو مفيش) + الفيديو النهائي.
# الاستخدام: bash Templates/run_project.sh projects/ep01
set -euo pipefail

DIR="${1:?محتاج مجلد المشروع، مثال: projects/ep01}"
PROJ="$DIR/project.json"

[ -f "$PROJ" ] || { echo "مفيش $PROJ"; exit 1; }

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "▶ ١) تجهيز المجلدات"
mkdir -p "$DIR/images" "$DIR/voice" "$DIR/subs" "$DIR/out"

echo "▶ ٢) صور مبدئية (لو مفيش صور)"
if ! ls "$DIR"/images/*.png >/dev/null 2>&1; then
  python3 Templates/make_placeholders.py --project "$PROJ"
fi

echo "▶ ٣) تركيب الفيديو"
python3 Video_Automation/make_short.py --project "$PROJ"

echo "✅ خلص: $DIR/out"
