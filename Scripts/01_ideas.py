#!/usr/bin/env python3
"""توليد أفكار حلقات باستخدام موديل محلي على Ollama (مجاني، بدون كريدت).

مثال:
    python Scripts/01_ideas.py --channel kids --topic "النظافة" --n 10
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

CHANNELS = {
    "kids": "Scripts/prompts/kids_ar.txt",
    "horror": "Scripts/prompts/horror_ar.txt",
    "promo": "Scripts/prompts/promo_ar.txt",
    "english": "Scripts/prompts/english_kids.txt",
}


def ask_ollama(host: str, model: str, prompt: str, timeout: int = 300) -> str:
    """نداء Ollama المحلي. لو مش شغال، بنطلع رسالة عربي واضحة."""
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    req = urllib.request.Request(
        f"{host}/api/generate", data=payload, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8")).get("response", "")
    except urllib.error.URLError:
        sys.exit(
            "مش لاقي Ollama شغال على " + host + "\n"
            "افتح برنامج Ollama وسطّبه، وبعدها نزّل موديل:\n"
            "  ollama pull qwen2.5:7b"
        )


def main() -> None:
    p = argparse.ArgumentParser(description="توليد أفكار حلقات")
    p.add_argument("--channel", choices=sorted(CHANNELS), default="kids")
    p.add_argument("--topic", default="", help="موضوع أو كلمة مفتاحية")
    p.add_argument("--n", type=int, default=10, help="عدد الأفكار")
    p.add_argument("--model", default="qwen2.5:7b")
    p.add_argument("--host", default="http://localhost:11434")
    p.add_argument("--out", default="ideas.md")
    args = p.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(root)

    style = open(CHANNELS[args.channel], encoding="utf-8").read()
    prompt = (
        f"{style}\n\n"
        f"اكتب {args.n} أفكار حلقات قصيرة.\n"
        f"الموضوع: {args.topic or 'اختار من اللي بيشد الجمهور'}\n\n"
        "لكل فكرة: عنوان قصير + جملة واحدة تشرح الفكرة + اللحظة اللي هتخلي المشاهد يكمّل.\n"
        "رقّمهم من ١. مفيش كلام زيادة قبل أو بعد القائمة."
    )

    text = ask_ollama(args.host, args.model, prompt).strip()

    header = f"# أفكار: {args.channel}" + (f" — {args.topic}" if args.topic else "")
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(header + "\n\n" + text + "\n")

    print(text)
    print(f"\n✅ اتحفظت في {args.out}")


if __name__ == "__main__":
    main()
