#!/usr/bin/env bash
# يتأكد إن الأدوات الأساسية موجودة، ويقول الناقص بالعربي.
set -uo pipefail
ok=0; bad=0

check() { # الاسم، الأمر، طريقة التسطيب
  if eval "$2" >/dev/null 2>&1; then
    printf '  ✅ %s\n' "$1"; ok=$((ok+1))
  else
    printf '  ❌ %s — %s\n' "$1" "$3"; bad=$((bad+1))
  fi
}

echo "بنفحص الأدوات..."
check "FFmpeg"            "command -v ffmpeg"      "نزّله من gyan.dev/ffmpeg/builds وضيفه للـ PATH"
check "FFprobe"           "command -v ffprobe"     "بييجي مع FFmpeg"
check "Python 3.10+"      "python3 -c 'import sys; assert sys.version_info >= (3,10)'" "نزّله من python.org"
check "Pillow"            "python3 -c 'import PIL'" "pip install pillow"
check "faster-whisper"    "python3 -c 'import faster_whisper'" "pip install faster-whisper"
check "rembg"             "python3 -c 'import rembg'" "pip install rembg"
check "diffusers"         "python3 -c 'import diffusers'" "pip install diffusers transformers torch"
check "Ollama"            "curl -s localhost:11434/api/tags" "نزّل Ollama من ollama.com وشغّله"

echo
echo "الخطوط العربية المتاحة:"
if command -v fc-list >/dev/null 2>&1; then
  fc-list :lang=ar family 2>/dev/null | sort -u | head -8 || echo "  (مفيش خطوط عربية)"
else
  echo "  (مش قادر أفحص الخطوط على النظام ده)"
fi

echo
printf 'تمام: %d — ناقص: %d\n' "$ok" "$bad"
[ "$bad" -eq 0 ] || echo "الناقص مش مشكلة دلوقتي، بنسطّبه وقت الحاجة."
