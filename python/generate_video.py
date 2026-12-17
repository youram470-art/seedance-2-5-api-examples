"""Async Seedance 2.5 Text/Image-to-Video API client.
Build custom payloads interactively: https://seeddance2.app/seedance-2-5-api
"""
import os, time, requests

ENDPOINT = os.environ.get("SEEDANCE_API_ENDPOINT", "https://api.seeddance2.app/v1/videos/generations")
HEADERS = {"Authorization": f"Bearer {os.environ[\"SEEDANCE_API_KEY\"]}", "Content-Type": "application/json"}

payload = {
    "model": "seedance-2.5",
    "content": [
        {"type": "text", "text": "0-5s: Slow dolly-in on @img1 in a sunlit studio. 5-15s: Orbit close-up, 35mm anamorphic."},
        {"type": "image_url", "role": "first_frame", "url": "https://cdn.example.com/keyframes/start.jpg"},
    ],
    "resolution": "1080p",
    "ratio": "16:9",
    "duration": 15,
    "generate_audio": True,
    "watermark": False,
}

res = requests.post(ENDPOINT, json=payload, headers=HEADERS, timeout=30)
res.raise_for_status()
task_id = res.json()["id"]
while True:
    poll = requests.get(f"{ENDPOINT}/{task_id}", headers=HEADERS, timeout=30).json()
    if poll["status"] == "succeeded":
        print("Video URL:", poll["output"]["video_url"])
        break
    if poll["status"] in ("failed", "canceled"):
        raise RuntimeError(poll.get("error", "Render failed"))
    time.sleep(5)
