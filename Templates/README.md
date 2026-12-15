# 🧩 Templates — قوالب جاهزة

القوالب دي هي الفكرة كلها: **مش بنبدأ من الصفر كل مرة**.

كل قالب = ملف `project.json` فيه المشاهد، ونص اللي بيتقال، والوصف الإنجليزي للصورة، ومدة كل مشهد.

## القوالب الموجودة

| القالب | لمين | المدة |
|---|---|---|
| `examples/kids_short.json` | خليك صاحي (أطفال عربي) | ٢٥ ثانية |
| `examples/horror_short.json` | حكاية (رعب نفسي) | ٣٠ ثانية |
| `examples/promo_shop.json` | إعلان محل | ٢٠ ثانية |
| `examples/english_kids.json` | Clever Cubs (إنجليزي) | ٢٥ ثانية |

---

## تشغيل قالب في ٣ أوامر

```bash
# ١) نعمل مجلد المشروع من القالب
cp Templates/examples/kids_short.json projects/ep01/project.json

# ٢) صور مبدئية (شغالة من غير أي موديل، عشان تشوف الفيديو بسرعة)
python Templates/make_placeholders.py --project projects/ep01/project.json

# ٣) الفيديو
python Video_Automation/make_short.py --project projects/ep01/project.json
```

بعد كده تحط تسجيلك في `projects/ep01/voice/voice.wav` وتشغّل الأمر التالت تاني، الصوت هيدخل مكانه والترجمة هتتظبط على التوقيت الحقيقي.

---

## أو بأمر واحد

```bash
bash Templates/run_project.sh projects/ep01
```

---

## إزاي تعدّل قالب

`project.json` بسيط:

```json
{
  "title": "عنوان الحلقة",
  "size": "1080x1920",
  "fps": 30,
  "voice": "voice/voice.wav",
  "music": "",
  "music_volume": 0.12,
  "font": "Cairo",
  "scenes": [
    {
      "image": "images/scene_01.png",
      "narration": "اللي بيتقال في المشهد",
      "on_screen": "نص قصير على الشاشة",
      "image_prompt": "english prompt for the image model",
      "duration": 5.0
    }
  ]
}
```

- لو شلت `duration`، المدة بتتقسم على طول التسجيل.
- لو شلت `voice`، الفيديو بيطلع ساكت وبنستخدم المدد المكتوبة.
- `music` اختياري، وبيتشغّل تحت الصوت بمستوى `music_volume`.

---

## القاعدة اللي القوالب ماشية عليها

- ٢٠–٣٠ ثانية، ٤–٦ مشاهد، كل مشهد ٤–٦ ثواني.
- النص اللي على الشاشة **٣–٥ كلمات** بس.
- النص اللي بيتقال **مصري** (إلا القالب الإنجليزي).
- عمودي ٩:١٦، مساحة تحت للنص.
