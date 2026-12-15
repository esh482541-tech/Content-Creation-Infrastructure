# 🧰 الأدوات: كلها مجانية ومفتوحة المصدر

كل أداة هنا اتأكدنا منها يوم **١٥ ديسمبر ٢٠٢٦**: المستودع موجود، الترخيص مفتوح، وآخر تحديث مكتوب جنبها.
لو التاريخ قديم، معناها الأداة مستقرة مش مهجورة (بنقولها صريحة في الملاحظات).

---

## ١) Scripts — الأفكار والبحث وكتابة السكريبت

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | MIT | 2026-12-15 | تشغيل موديلات ذكاء اصطناعي على جهازك مجاناً، من غير أي مفتاح ولا كريدت |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | 2026-12-15 | المحرّك اللي بيشغّل الموديلات دي بكفاءة على معالج عادي |
| [huggingface/transformers](https://github.com/huggingface/transformers) | Apache-2.0 | 2026-12-14 | مكتبة بايثون لكل موديلات النصوص والصوت والصورة |
| [searxng/searxng](https://github.com/searxng/searxng) | AGPL-3.0 | 2026-12-12 | محرك بحث تشغّله بنفسك للبحث والمراجع، من غير مفاتيح ولا حدود |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | Apache-2.0 | 2026-12-14 | تحويل صفحة ويب لنص نضيف نقراه ونستخرج منه معلومات |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 2026-12-14 | تنزيل فيديو مرجعي للدراسة والمقارنة |

**الاستخدام في شغلنا:** الموديل المحلي بيكتب ١٠ أفكار حلقة، وإحنا نختار، وبعدها يحوّل الفكرة لسكريبت مشاهد ٢٥ ثانية (صورة + تعليق + نص على الشاشة). مفيش كريدت بتتصرف خالص.

---

## ٢) Audio — الصوت

### تحويل النص لصوت (TTS)

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | 2026-12-14 | Piper: تحويل نص لعربي سريع جداً على المعالج، فيه صوت `ar_JO` |
| [rhasspy/piper](https://github.com/rhasspy/piper) | MIT | 2025-08-26 | النسخة الأصلية من Piper (أقدم، بنستخدم اللي فوق) |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Apache-2.0 | 2026-12-15 | تشغيل TTS و STT على الجهاز بسهولة، من غير وجع بايثون |
| [FunAudioLLM/CosyVoice](https://github.com/FunAudioLLM/CosyVoice) | Apache-2.0 | 2026-12-11 | TTS متعدد اللغات واستنساخ صوت (لسه بنجرّبه على العربي) |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | MIT | 2026-11-04 | TTS بيدعم **العربي** واستنساخ صوت من عيّنة. ⚠️ الشركة وقفت دعمه (أغسطس ٢٠٢٦) فبنستخدمه للتجربة بس |
| [espeak-ng/espeak-ng](https://github.com/espeak-ng/espeak-ng) | GPL-3.0 | 2026-12-13 | صوت احتياطي بسيط جداً للاختبار السريع |

### تنضيف الصوت

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | Apache-2.0 | 2026-11-06 | شيل دوشة الخلفية من التسجيل (مروحة، شارع، صدى) |
| [xiph/rnnoise](https://github.com/xiph/rnnoise) | BSD-3-Clause | 2025-02-22 | تقليل دوشة خفيف وسريع (مستقر، مفيش تحديثات كتير) |
| [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | MIT | 2023-11-16 | فصل الصوت عن الموسيقى (قديم شوية بس لسه أقوى حاجة مجانية في ده) |
| [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui) | MIT | 2026-12-11 | نفس الفكرة بواجهة سهلة (UVR) |
| [spotify/pedalboard](https://github.com/spotify/pedalboard) | ISC | 2026-11-09 | تأثيرات صوت: ريفيرب، ضغط، معادلة |
| [jiaaro/pydub](https://github.com/jiaaro/pydub) | MIT | 2026-12-09 | قص ولزق وتغيير مستوى الصوت بكود بسيط |

### تفريغ الكلام لنص (STT) — ده اللي بيعمل الترجمة

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [openai/whisper](https://github.com/openai/whisper) | MIT | 2026-08-31 | الأداة الأصلية لتحويل الكلام لنص، بتفهم عربي كويس |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | 2026-11-12 | نفس whisper بس أسرع ٤ مرات وأخف (ده اللي بنستخدمه) |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | 2026-12-11 | whisper على المعالج من غير كارت شاشة |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | 2026-11-21 | توقيت كل كلمة بالمِلّي ثانية (مهم لحرق الترجمة بدقة) |
| [linto-ai/whisper-timestamped](https://github.com/linto-ai/whisper-timestamped) | AGPL-3.0 | 2026-09-28 | بديل لتوقيت الكلمات |

**الاستخدام في شغلنا:** تسجّل صوتك، faster-whisper يحوّله نص بتوقيت، ونطلع منه ملف ترجمة جاهز للحرق.

---

## ٣) Visuals — الصور

### توليد الصور

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI) | GPL-3.0 | 2026-12-15 | أقوى واجهة توليد صور محلية، وبتشتغل كسيرفر نكلّم عليه من السكربت |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | 2026-12-15 | مكتبة التوليد بكود بايثون (اللي بنستخدمها في القوالب) |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | Apache-2.0 | 2026-12-14 | واجهة توليد بديلة أرتب للمبتدئ |
| [lllyasviel/Fooocus](https://github.com/lllyasviel/Fooocus) | GPL-3.0 | 2025-09-02 | واجهة بسيطة جداً (تحديثاتها بقت بطيئة) |
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | 2024-07-27 | ⚠️ مفيش تحديث من ٢٠٢٤، بنستخدم ComfyUI بدالها |

**موديلات مسموحة تجارياً** (مهم لقنواتك اللي فيها إعلانات):
- `black-forest-labs/FLUX.1-schnell` — Apache-2.0 (مجاني بالكامل، محتاج حساب Hugging Face مجاني).
- `stabilityai/stable-diffusion-xl-base-1.0` — OpenRAIL++ (مسموح تجاري).
- `stable-diffusion-v1-5/stable-diffusion-v1-5` — OpenRAIL-M (مسموح تجاري، خفيف).
- ⚠️ تجنّب `sdxl-turbo` في شغل تجاري: ترخيصه مش للاستخدام التجاري.

### شيل الخلفية ومعالجة الصور

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT | 2026-12-13 | شيل خلفية الصورة بأمر واحد |
| [ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet) | MIT | 2026-12-05 | شيل خلفية أدق (شعر وحواف) |
| [nadermx/backgroundremover](https://github.com/nadermx/backgroundremover) | MIT | 2026-07-10 | شيل خلفية من **فيديو** كمان |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | 2026-12-14 | قص، تكبير، لصق، كتابة على الصورة |
| [opencv/opencv](https://github.com/opencv/opencv) | Apache-2.0 | 2026-12-14 | معالجة صور وفيديو متقدمة |
| [libvips/libvips](https://github.com/libvips/libvips) | LGPL-2.1 | 2026-12-13 | تكبير وتصغير سريع جداً لدفعة صور |
| [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License | 2026-12-15 | أوامر سريعة لتحويل وتعديل الصور |

---

## ٤) Video_Automation — المونتاج والترجمة

| الأداة | الترخيص | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ (نسخ كتير GPL) | 2026-12-14 | **قلب الشغل كله**: قص، تركيب، حرق ترجمة، تحويل صيغ |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | MIT | 2026-08-26 | مونتاج بكود بايثون (تركيب مشاهد، نص، مؤثرات) |
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | 2026-12-15 | بيقص السكتات والصمت من التسجيل أوتوماتيك |
| [SubtitleEdit/SubtitleEdit](https://github.com/SubtitleEdit/SubtitleEdit) | MIT | 2026-12-15 | تحرير ومراجعة الترجمة (ويندوز، فيه دعم عربي ممتاز) |
| [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | GPL-2.0 | 2026-12-14 | قص سريع من غير إعادة ترميز (مش بيخسّر جودة) |
| [mltframework/shotcut](https://github.com/mltframework/shotcut) | GPL-3.0 | 2026-12-15 | مونتاج كامل بواجهة |
| [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | GPL-3.0 | 2026-12-12 | مونتاج كامل بواجهة (بديل) |
| [abhiTronix/vidgear](https://github.com/abhiTronix/vidgear) | Apache-2.0 | 2026-12-13 | قراءة وكتابة فيديو من بايثون بسرعة |
| [blender/blender](https://github.com/blender/blender) | GPL-3.0 | 2026-12-15 | ٣D ومونتاج متقدم (لما نحتاج حاجة تقيلة) |

---

## 🚫 أدوات استبعدناها، وليه

| الحاجة | ليه لأ |
|---|---|
| **edge-tts** وأي أداة بتستعمل خدمات مايكروسوفت/جوجل المجانية | شغالة على سيرفراتهم بشروط استخدام، والاستعمال الآلي بيعرّض الحساب للبلوك. ممنوع في شغلنا |
| **XTTS-v2 (Coqui)** | الموديل ترخيصه **غير تجاري**، وقنواتك عليها إعلانات |
| **ElevenLabs / Murf / PlayHT** | مدفوعة، وبتستهلك كريدت |
| **APIs بمفاتيح مدفوعة** | عكس المطلوب: كل شغلنا على الجهاز |
| **أدوات بتجمع كروت/حسابات متعددة لتجاوز الحدود المجانية** | خطر قفل الحسابات. ممنوع |

---

## 📌 قاعدة الشغل

1. أي أداة جديدة تدخل، تتكتب هنا بترخيصها وتاريخ آخر تحديث.
2. أي أداة نقف نستخدمها، تتشال من الجدول مش تتسيب.
3. مفيش أداة مدفوعة، ولا أداة بتخالف شروط موقع.
