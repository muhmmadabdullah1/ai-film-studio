#!/usr/bin/env python3
"""Generate one video shot using the configured fal.ai model."""
import argparse, asyncio, json
from providers.fal_video import generate_video

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prompt",required=True)
    ap.add_argument("--output-dir",required=True)
    ap.add_argument("--request-json",default="{}",help="Extra model-specific JSON fields.")
    a=ap.parse_args()
    extra=json.loads(a.request_json)
    paths=asyncio.run(generate_video(a.prompt,a.output_dir,extra))
    print(json.dumps({"saved_files":paths},indent=2))
if __name__=="__main__": main()
