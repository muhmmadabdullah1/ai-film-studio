"""Provider-neutral orchestration placeholders for the film pipeline."""

PIPELINE_STAGES = [
    "story", "script", "scene_breakdown", "storyboard",
    "voice", "video_generation", "quality_review", "export",
]

def pipeline_status():
    return {
        "stages": [{"name": name, "status": "not_configured"} for name in PIPELINE_STAGES],
        "note": "Connect and configure providers before running generation jobs.",
    }
