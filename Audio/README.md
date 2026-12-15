# 🔊 Audio — الصوت

تلات حاجات بس: تحويل نص لصوت، تنضيف التسجيل، وتفريغ الكلام لنص.

## الملفات

| الملف | بيعمل إيه | بيحتاج |
|---|---|---|
| `tts_piper.sh` | نص → صوت عربي بسرعة | `pip install piper-tts` |
| `tts_chatterbox.py` | نص → صوت بستنساخ من عيّنة (عربي) | `pip install chatterbox-tts` |
| `denoise.py` | شيل دوشة الخلفية من التسجيل | FFmpeg (و DeepFilterNet لو موجود) |
| `transcribe.py` | صوت → نص + ملف ترجمة SRT بتوقيت | `pip install faster-whisper` |

---

## الترتيب اللي بنشتغل بيه

```
تسجيل صوتك  →  denoise.py (تنضيف)  →  transcribe.py (نص + توقيت)  →  الترجمة جاهزة
```

## ليه صوتك إنت؟

لأن الصوت المصري الطبيعي مش موجود في أي أداة مجانية بجودة مقبولة. `tts_piper.sh` بيطلع **فصحى** منضبطة، وبنستخدمها:

- مسوّدة سريعة نتأكد بيها إن التوقيت مظبوط.
- مشاهد مش فيها كلام.
- تجربة فكرة قبل ما تتعب في التسجيل.

الصوت النهائي اللي بيتنشر = صوتك.

## تفريغ الصوت (الترجمة)

```bash
python Audio/transcribe.py --audio voice/voice.wav --out subs/voice.srt --language ar
```

بيطلع ملف SRT بتوقيت كل جملة. لو عايز توقيت كل كلمة (أدق في القص):

```bash
python Audio/transcribe.py --audio voice/voice.wav --out subs/voice.srt --language ar --words
```

## تنضيف التسجيل

```bash
python Audio/denoise.py --in raw.wav --out voice/voice.wav
```

بيشيل دوشة المروحة والشارع والصدى. لو مسجّل بصوت عالي أوي، الأمر بيظبط المستوى كمان.
