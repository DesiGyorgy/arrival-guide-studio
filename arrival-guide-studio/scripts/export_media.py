"""Export measured arrival-guide review media; never overwrite existing files."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path


def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,duration",
        "-of", "json", str(path)], text=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--gif", action="store_true")
    parser.add_argument("--width", type=int, default=480)
    parser.add_argument("--fps", type=int, default=20)
    parser.add_argument("--colors", type=int, default=128)
    parser.add_argument("--max-gif-mb", type=float, default=8)
    parser.add_argument("--trim-end", type=float, default=0)
    parser.add_argument("--keep-height", type=int)
    args = parser.parse_args()
    for executable in ("ffmpeg", "ffprobe"):
        if not shutil.which(executable):
            parser.error(executable + " is required; no software was installed")
    if not args.source.is_file():
        parser.error("Source file does not exist")
    if args.width < 32 or not 1 <= args.fps <= 60 or not 4 <= args.colors <= 256 or args.max_gif_mb <= 0:
        parser.error("Invalid width, fps, palette or size budget")
    source_info = probe(args.source)
    video = next((s for s in source_info["streams"] if s.get("codec_type") == "video"), None)
    if video is None:
        parser.error("No video stream")
    duration = float(source_info["format"]["duration"])
    if not 0 <= args.trim_end < duration:
        parser.error("trim-end must leave a positive duration")
    if args.keep_height is not None and (args.keep_height < 2 or args.keep_height > video["height"] or args.keep_height % 2):
        parser.error("keep-height must be an even source-pixel height within source bounds")
    args.out.mkdir(parents=True, exist_ok=True)
    master = args.out / "arrival-master.mp4"
    gif = args.out / "arrival-inline.gif"
    report = args.out / "export-report.json"
    targets = [master, report] + ([gif] if args.gif else [])
    if any(path.exists() for path in targets):
        parser.error("Output exists; choose a new review directory")
    filters = []
    if args.keep_height:
        filters.append("crop=iw:" + str(args.keep_height) + ":0:0")
    # Ensure codec-compatible dimensions even for odd-sized sources.
    filters.append("scale=trunc(iw/2)*2:trunc(ih/2)*2")
    subprocess.run(["ffmpeg", "-n", "-v", "error", "-i", str(args.source),
                    "-t", str(duration - args.trim_end), "-vf", ",".join(filters),
                    "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", "-an", str(master)], check=True)
    result = {"source": str(args.source.resolve()), "source_probe": source_info,
              "mp4": probe(master), "visual_qa": "pending", "mobile_email_qa": "pending"}
    oversized = False
    if args.gif:
        graph = (f"fps={args.fps},scale={args.width}:-1:flags=lanczos,split[a][b];"
                 f"[a]palettegen=max_colors={args.colors}:stats_mode=full[p];"
                 "[b][p]paletteuse=dither=none:diff_mode=rectangle")
        subprocess.run(["ffmpeg", "-n", "-v", "error", "-i", str(master),
                        "-filter_complex", graph, "-loop", "0", str(gif)], check=True)
        result["gif"] = probe(gif)
        result["gif_bytes"] = gif.stat().st_size
        result["estimated_gif_mime_bytes"] = 4 * ((gif.stat().st_size + 2) // 3)
        oversized = gif.stat().st_size > args.max_gif_mb * 1_000_000
        result["gif_budget_mb"] = args.max_gif_mb
        result["gif_budget_passed"] = not oversized
    report.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({"report": str(report.resolve()), "gif_budget_passed": not oversized,
                      "visual_qa": "pending", "mobile_email_qa": "pending"}))
    return 2 if oversized else 0


if __name__ == "__main__":
    raise SystemExit(main())
