#!/usr/bin/env python3
"""Generate narration using ElevenLabs."""
import argparse, asyncio
from providers.elevenlabs_tts import synthesize

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--text",required=True)
    ap.add_argument("--output",required=True)
    ap.add_argument("--voice-id")
    a=ap.parse_args()
    print(asyncio.run(synthesize(a.text,a.output,a.voice_id)))
if __name__=="__main__": main()
