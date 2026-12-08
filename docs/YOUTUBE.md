# YouTube upload setup

The uploader uses the official YouTube Data API v3 and OAuth Desktop flow.

1. In Google Cloud Console, create/select a project.
2. Enable **YouTube Data API v3**.
3. Configure the OAuth consent screen for the account.
4. Create an OAuth client ID of type **Desktop app** and download its JSON file.
5. Save it locally as `client_secret.json` in the repository root (never commit it).
6. Install optional dependencies: `pip install -r requirements-youtube.txt`.
7. Run `python scripts/youtube_auth.py` and complete Google's browser consent once. The token is stored locally as `token.json`; both files are git-ignored.

Upload a rendered MP4 only after the user explicitly approves the exact title, channel, and visibility. The CLI defaults to private visibility. Example:

`python scripts/youtube_upload.py --file projects/example/export/final-film.mp4 --title "The Deep" --description "An original short film." --visibility private`

The script returns the video ID and URL only after the API confirms the upload. Google quota, verification, and account restrictions may apply.
