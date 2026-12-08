#!/usr/bin/env python3
"""One-time local OAuth authorization for the user's YouTube channel."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CLIENT = ROOT / "client_secret.json"
TOKEN = ROOT / "token.json"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
def main():
    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ImportError:
        raise SystemExit("Install requirements-youtube.txt first.")
    if not CLIENT.exists():
        raise SystemExit("Place your Google OAuth Desktop client JSON at client_secret.json (never commit it).")
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES)
    creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    TOKEN.write_text(creds.to_json(), encoding="utf-8")
    TOKEN.chmod(0o600)
    print("YouTube OAuth connected. Local token saved; keep it private.")
if __name__ == "__main__":
    main()
