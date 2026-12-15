# 🖼️ Visuals — الصور

تلات خطوات: نجيب صورة، نشيل خلفيتها لو محتاجين، نظبطها ٩:١٦.

## الملفات

| الملف | بيعمل إيه | بيحتاج |
|---|---|---|
| `gen_images.py` | يولّد صورة لكل مشهد من `image_prompt` | `pip install diffusers transformers torch` |
| `remove_bg.py` | يشيل خلفية كل صور مجلد مرة واحدة | `pip install rembg` |
| `fit_vertical.py` | يظبط أي صورة على ١٠٨٠×١٩٢٠ | `pip install pillow` |

---

## توليد الصور

```bash
python Visuals/gen_images.py --project projects/ep01/project.json
```

بيقرا `image_prompt` من كل مشهد ويكتب `images/scene_01.png` وهكذا.

**موديلات مسموحة تجارياً** (مهم لأن قنواتك عليها إعلانات):

| الموديل | الترخيص | ملاحظة |
|---|---|---|
| `black-forest-labs/FLUX.1-schnell` | Apache-2.0 | الأفضل جودة، محتاج حساب Hugging Face مجاني + موافقة على الترخيص |
| `stabilityai/stable-diffusion-xl-base-1.0` | OpenRAIL++ | مسموح تجاري، أتقل شوية |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | OpenRAIL-M | الأخف، بيشتغل على جهاز ضعيف |

```bash
# مثال بموديل خفيف
python Visuals/gen_images.py --project projects/ep01/project.json --model stable-diffusion-v1-5/stable-diffusion-v1-5
```

> ⚠️ متستخدمش `sdxl-turbo` في شغل فيه فلوس، ترخيصه غير تجاري.

---

## شيل الخلفية

```bash
python Visuals/remove_bg.py --in projects/ep01/images --out projects/ep01/images_cut
```

مفيد لما نركّب شخصية على خلفية تانية، أو نعمل صورة PNG شفافة.

---

## ظبط المقاس ٩:١٦

```bash
python Visuals/fit_vertical.py --in projects/ep01/images --out projects/ep01/images_916
```

بيعمل واحدة من طريقتين:

- **قص** (الافتراضي): يملأ الشاشة ويقص الزيادة من الجناب.
- **حشو ضبابي** (`--pad`): يحط الصورة كاملة في النص وحوالينها نسخة مموّهة منها. بنستخدمها لما القص يقطّع حاجة مهمة.
