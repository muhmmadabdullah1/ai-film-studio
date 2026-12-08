#!/usr/bin/env python3
"""Upload an approved video to YouTube. Defaults to private visibility."""
import argparse
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True); ap.add_argument("--title", required=True)
    ap.add_argument("--description", default=""); ap.add_argument("--tags", default="")
    ap.add_argument("--visibility", choices=["private","unlisted","public"], default="private")\n    ap.add_argument("--approved", action="store_true", help="Required: confirms user approved this exact upload.")
    ap.add_argument("--category", default="1")
    a = ap.parse_args()\n    if not a.approved: raise SystemExit("Upload blocked. Obtain explicit user approval, then pass --approved.")
    video = Path(a.file).expanduser().resolve()
    if not video.is_file(): raise SystemExit(f"Video file not found: {video}")
    if not (ROOT/"token.json").exists(): raise SystemExit("YouTube not authorized. Run scripts/youtube_auth.py.")
    try:
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
        from googleapiclient.http import MediaFileUpload
    except ImportError: raise SystemExit("Install requirements-youtube.txt first.")
    creds = Credentials.from_authorized_user_file(str(ROOT/"token.json"), ["https://www.googleapis.com/auth/youtube.upload"])
    youtube = build("youtube", "v3", credentials=creds)
    body = {"snippet":{"title":a.title[:100],"description":a.description[:5000],
            "tags":[x.strip() for x in a.tags.split(",") if x.strip()][:500],
            "categoryId":a.category},
            "status":{"privacyStatus":a.visibility,"selfDeclaredMadeForKids":False}}
    request = youtube.videos().insert(part="snippet,status", body=body,
        media_body=MediaFileUpload(str(video), chunksize=-1, resumable=True))
    response = None
    while response is None:
        _, response = request.next_chunk()
    video_id = response["id"]
    print(f"Upload confirmed: https://www.youtube.com/watch?v={video_id}")
if __name__ == "__main__":
    main()
