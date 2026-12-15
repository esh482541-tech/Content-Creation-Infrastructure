#!/usr/bin/env python3
"""توليد صورة لكل مشهد من project.json.

مثال:
    python Visuals/gen_images.py --project projects/ep01/project.json
    python Visuals/gen_images.py --project projects/ep01/project.json --model stable-diffusion-v1-5/stable-diffusion-v1-5
"""
import argparse
import json
import os
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="توليد صور المشاهد")
    p.add_argument("--project", required=True)
    p.add_argument("--model", default="black-forest-labs/FLUX.1-schnell")
    p.add_argument("--steps", type=int, default=4, help="FLUX-schnell بيعمل ٤ خطوات كفاية")
    p.add_argument("--width", type=int, default=832)
    p.add_argument("--height", type=int, default=1216)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--only", type=int, default=0, help="مشهد واحد بس (رقمه من ١)")
    args = p.parse_args()

    try:
        import torch
        from diffusers import AutoPipelineForText2Image
    except ImportError:
        sys.exit("محتاج المكتبات: pip install diffusers transformers torch")

    project_dir = os.path.dirname(os.path.abspath(args.project))
    data = json.load(open(args.project, encoding="utf-8"))

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"▶ الموديل: {args.model} على {device}")

    pipe = AutoPipelineForText2Image.from_pretrained(args.model, torch_dtype=dtype)
    pipe = pipe.to(device)

    for i, scene in enumerate(data["scenes"], 1):
        if args.only and i != args.only:
            continue
        prompt = scene.get("image_prompt") or scene.get("narration", "")
        if not prompt:
            print(f"  ⚠️ مشهد {i} مفيهوش وصف، بنسيب")
            continue

        out = os.path.join(project_dir, scene["image"])
        os.makedirs(os.path.dirname(out), exist_ok=True)

        gen = torch.Generator(device=device).manual_seed(args.seed + i)
        image = pipe(
            prompt=prompt,
            num_inference_steps=args.steps,
            guidance_scale=0.0 if "schnell" in args.model else 5.0,
            width=args.width,
            height=args.height,
            generator=gen,
        ).images[0]

        image.save(out)
        print(f"  ✅ مشهد {i}: {out}")

    print("خلصنا. الخطوة اللي بعدها: Visuals/fit_vertical.py")


if __name__ == "__main__":
    main()
