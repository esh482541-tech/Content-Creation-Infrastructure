#!/usr/bin/env python3
"""القالب الرئيسي: صور + صوت + ترجمة → فيديو عمودي ١٠٨٠×١٩٢٠.

مثال:
    python Video_Automation/make_short.py --project projects/ep01/project.json

بيقرا project.json، بيرندر كل مشهد بحركة كاميرا خفيفة، بيلزقهم،
بيحط الصوت، وبيحرق الترجمة العربية. الناتج في مجلد out.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

MOTIONS = ("zoom_in", "zoom_out", "pan_up")


def run(cmd, cwd=None):
    print("  ▶ " + " ".join(os.path.basename(c) if i == 0 else c for i, c in enumerate(cmd)))
    subprocess.run(cmd, cwd=cwd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def ffprobe_duration(path: str) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", path],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return float(out)


def motion_filter(name: str, frames: int, w: int, h: int, fps: int) -> str:
    """حركة كاميرا خفيفة على صورة ثابتة (زوم أو بان)."""
    base = f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2}"
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if name == "zoom_out":
        z = "if(lte(zoom,1.0),1.14,max(1.001,zoom-0.0010))"
        y = cy
    elif name == "pan_up":
        z = "1.10"
        y = f"(ih-ih/zoom)*(1-on/{frames})"
    else:
        z = "min(zoom+0.0010,1.14)"
        y = cy
    return (
        f"{base},zoompan=z='{z}':x='{cx}':y='{y}'"
        f":d={frames}:s={w}x{h}:fps={fps},format=yuv420p"
    )


def srt_time(t: float) -> str:
    h, rem = divmod(max(t, 0.0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def write_srt_from_scenes(path: str, scenes, durations) -> None:
    """لو مفيش ترجمة جاهزة، بنعملها من نص المشاهد."""
    lines, t, idx = [], 0.0, 1
    for scene, d in zip(scenes, durations):
        text = scene.get("on_screen") or scene.get("narration", "")
        if text:
            lines.append(f"{idx}\n{srt_time(t)} --> {srt_time(t + d)}\n{text}\n")
            idx += 1
        t += d
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main() -> None:
    p = argparse.ArgumentParser(description="تركيب فيديو قصير كامل")
    p.add_argument("--project", required=True)
    p.add_argument("--out", default="", help="مسار الفيديو الناتج (اختياري)")
    p.add_argument("--no-subs", action="store_true", help="من غير ترجمة")
    p.add_argument("--keep-build", action="store_true", help="سيب ملفات المرحلة الوسطى")
    args = p.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("FFmpeg مش موجود. نزّله وضيفه للـ PATH، وبعدها شغّل الأمر تاني.")

    proj_path = os.path.abspath(args.project)
    pdir = os.path.dirname(proj_path)
    data = json.load(open(proj_path, encoding="utf-8"))

    w, h = (int(x) for x in str(data.get("size", "1080x1920")).lower().split("x"))
    fps = int(data.get("fps", 30))
    scenes = data.get("scenes", [])
    if not scenes:
        sys.exit("مفيش مشاهد في project.json")

    build = os.path.join(pdir, "build")
    os.makedirs(build, exist_ok=True)
    out_dir = os.path.join(pdir, "out")
    os.makedirs(out_dir, exist_ok=True)
    out = args.out or os.path.join(out_dir, os.path.basename(pdir) + ".mp4")

    # ---------- ١) المدد ----------
    voice_rel = data.get("voice", "")
    voice = os.path.join(pdir, voice_rel) if voice_rel else ""
    total = ffprobe_duration(voice) if voice and os.path.exists(voice) else 0.0

    fixed = [float(s["duration"]) for s in scenes if s.get("duration")]
    if len(fixed) == len(scenes):
        durations = fixed
    elif total:
        per = total / len(scenes)
        durations = [per] * len(scenes)
    else:
        durations = [5.0] * len(scenes)
        print("⚠️ مفيش صوت ولا مدد، بنستخدم ٥ ثواني لكل مشهد")

    print(f"▶ {len(scenes)} مشاهد، المجموع {sum(durations):.1f} ثانية، {w}×{h}@{fps}")

    # ---------- ٢) رندر كل مشهد ----------
    clips = []
    for i, (scene, d) in enumerate(zip(scenes, durations), 1):
        img = os.path.join(pdir, scene["image"])
        if not os.path.exists(img):
            sys.exit(f"مفيش صورة للمشهد {i}: {img}\nشغّل الأول: python Visuals/gen_images.py")
        clip = f"clip_{i:02d}.mp4"
        frames = max(int(d * fps), 2)
        # ملاحظة مهمة: بنسلّم صورة واحدة لـ zoompan، وهو اللي بيعمل عدد الإطارات.
        # لو حطينا -loop 1 -t هنا، zoompan هيكرّر الإطارات وتبقى المدة غلط.
        run([
            "ffmpeg", "-y", "-i", img,
            "-vf", motion_filter(MOTIONS[(i - 1) % len(MOTIONS)], frames, w, h, fps),
            "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-pix_fmt", "yuv420p", "-r", str(fps), "-an", clip,
        ], cwd=build)
        clips.append(clip)
        print(f"  ✅ مشهد {i} ({d:.1f} ثانية)")

    # ---------- ٣) لزق المقاطع ----------
    with open(os.path.join(build, "list.txt"), "w", encoding="utf-8") as f:
        for c in clips:
            f.write(f"file '{c}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt",
         "-c", "copy", "video.mp4"], cwd=build)
    print("  ✅ المقاطع اتلزقت")

    # ---------- ٤) الصوت ----------
    music_rel = data.get("music", "")
    music = os.path.join(pdir, music_rel) if music_rel else ""
    mv = float(data.get("music_volume", 0.12))

    if voice and os.path.exists(voice) and music and os.path.exists(music):
        run([
            "ffmpeg", "-y", "-i", voice, "-stream_loop", "-1", "-i", music,
            "-filter_complex",
            f"[1:a]volume={mv}[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2,"
            "loudnorm=I=-16:TP=-1.5:LRA=11[a]",
            "-map", "[a]", "-t", f"{sum(durations):.3f}",
            "-c:a", "aac", "-b:a", "192k", "audio.m4a",
        ], cwd=build)
    elif voice and os.path.exists(voice):
        run([
            "ffmpeg", "-y", "-i", voice,
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-t", f"{sum(durations):.3f}", "-c:a", "aac", "-b:a", "192k", "audio.m4a",
        ], cwd=build)
    else:
        run([
            "ffmpeg", "-y", "-f", "lavfi",
            "-i", f"anullsrc=channel_layout=mono:sample_rate=48000",
            "-t", f"{sum(durations):.3f}", "-c:a", "aac", "audio.m4a",
        ], cwd=build)
    print("  ✅ الصوت اتجهّز")

    # ---------- ٥) الترجمة ----------
    vf = ""
    if not args.no_subs:
        srt = os.path.join(pdir, "subs", "voice.srt")
        if not os.path.exists(srt):
            srt = os.path.join(build, "scenes.srt")
            write_srt_from_scenes(srt, scenes, durations)
            print("  ℹ️ مفيش ترجمة جاهزة، عملتها من نص المشاهد")
        run([
            sys.executable, os.path.join(HERE, "srt_to_ass.py"),
            "--srt", srt, "--out", os.path.join(build, "subs.ass"),
            "--font", str(data.get("font", "Cairo")), "--width", str(w), "--height", str(h),
        ])
        vf = "ass=subs.ass"
        print("  ✅ الترجمة اتظبطت")

    # ---------- ٦) الفيديو النهائي ----------
    cmd = ["ffmpeg", "-y", "-i", "video.mp4", "-i", "audio.m4a", "-map", "0:v", "-map", "1:a"]
    if vf:
        cmd += ["-vf", vf]
    cmd += [
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out,
    ]
    run(cmd, cwd=build)

    if not args.keep_build:
        shutil.rmtree(build, ignore_errors=True)

    size_mb = os.path.getsize(out) / 1e6
    print(f"\n✅ الفيديو جاهز: {out}  ({size_mb:.1f} ميجا)")


if __name__ == "__main__":
    main()
