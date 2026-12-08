#!/usr/bin/env python3
"""Local project scaffolding, diagnostics, and FFmpeg assembly for AI Film Studio."""
from __future__ import annotations
import argparse, json, shutil, subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "projects"

def doctor():
    checks = {"python": True, "ffmpeg": shutil.which("ffmpeg") is not None,
              "youtube_client_secret": (ROOT / "client_secret.json").exists(),
              "youtube_token": (ROOT / "token.json").exists()}
    print(json.dumps({"checks": checks, "youtube_dependencies": _module("googleapiclient"),
                      "projects_dir": str(PROJECTS)}, indent=2))
    return 0 if checks["python"] else 1

def _module(name):
    try:
        __import__(name)
        return True
    except ImportError:
        return False

def new_project(title, duration):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    slug = "".join(c.lower() if c.isalnum() else "-" for c in title).strip("-")
    slug = "-".join(filter(None, slug.split("-")))[:48] or "untitled-film"
    p = PROJECTS / f"{stamp}-{slug}"
    for d in ["research", "scenes", "prompts", "assets/video", "assets/audio",
              "assets/images", "audio", "render", "export", "publishing"]:
        (p / d).mkdir(parents=True, exist_ok=True)
    (p / "project.json").write_text(json.dumps({"title": title, "target_duration_minutes": duration,
        "created_at": datetime.now(timezone.utc).isoformat(), "status": "development"}, indent=2))
    templates = {
      "brief.md": f"# {title}\n\nTarget duration: {duration} minutes\n\n## Logline\n\n## Audience\n\n## Tone\n",
      "bible.md": "# Production Bible\n\n## Characters\n\n## Locations\n\n## Visual language\n\n## Continuity rules\n",
      "screenplay.md": "# Screenplay\n\n",
      "research/sources.md": "# Research sources\n\nRecord source URLs and distinguish facts from fiction.\n",
      "scenes/shot-list.md": "# Shot list\n\n",
      "scenes/continuity.md": "# Continuity log\n\n",
      "prompts/image-prompts.md": "# Image prompts\n\n",
      "prompts/video-prompts.md": "# Video prompts\n\n",
      "audio/voice-script.md": "# Voice script\n\n",
      "publishing/metadata.md": "# YouTube metadata\n\n## Title\n\n## Description\n\n## Tags\n\n## Thumbnail concept\n\n## Visibility (default: private)\n",
      "production-report.md": "# Production report\n\nStatus: development\n"
    }
    for name, content in templates.items():
        (p / name).write_text(content, encoding="utf-8")
    print(p)
    return 0

def render(project):
    p = Path(project).expanduser().resolve()
    if not p.exists():
        p = (ROOT / p).resolve()
    concat = p / "render" / "assemble.txt"
    if not concat.exists():
        raise SystemExit(f"Missing {concat}. Create an FFmpeg concat list with one file entry per generated shot.")
    if not shutil.which("ffmpeg"):
        raise SystemExit("FFmpeg not found. Install FFmpeg, then retry.")
    out = p / "export" / "final-film.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    # concat file paths must be quoted and escaped by the agent that writes the list
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    probe = shutil.which("ffprobe")
    if probe:
        meta = subprocess.run([probe, "-v", "error", "-show_entries", "format=duration,size",
                               "-of", "json", str(out)], capture_output=True, text=True, check=True)
        (p / "export" / "render-metadata.json").write_text(meta.stdout, encoding="utf-8")
    print(out)
    return 0

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor")
    n = sub.add_parser("new"); n.add_argument("--title", required=True); n.add_argument("--duration", type=float, default=3)
    r = sub.add_parser("render"); r.add_argument("--project", required=True)
    sub.add_parser("youtube-status")
    a = ap.parse_args()
    if a.cmd == "doctor": return doctor()
    if a.cmd == "new": return new_project(a.title, a.duration)
    if a.cmd == "render": return render(a.project)
    if a.cmd == "youtube-status":
        print(json.dumps({"oauth_client": (ROOT/"client_secret.json").exists(),
                          "authorized": (ROOT/"token.json").exists(),
                          "uploader_dependencies": _module("googleapiclient")}, indent=2)); return 0
if __name__ == "__main__":
    raise SystemExit(main())
