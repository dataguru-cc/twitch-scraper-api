"""Twitch scraper API: DataGuru Python SDK example.

Runs DataGuru's Twitch APIs and prints the JSON they return:
  - Twitch Channel Profile: $0.0022 per successful request ($2.20 per 1,000)
  - Twitch Game Category: $0.0012 per successful request ($1.20 per 1,000)
  - Twitch Live Stream: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py twitch-profile
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def twitch_profile(dg):
    """Twitch Channel Profile: Scrape Twitch streamer channel info, follower count, bio, social links, and broadcaster status."""
    return dg.call(
        "twitch-profile",
        username="ninja",
    )


def twitch_category(dg):
    """Twitch Game Category: Scrape active streams, viewers, and channels for a Twitch game or category."""
    return dg.call(
        "twitch-category",
        category_slug="counter-strike",
    )


def twitch_stream(dg):
    """Twitch Live Stream: Scrape live stream status, stream title, game/category, viewer count, and uptime on Twitch."""
    return dg.call("twitch-stream")


EXAMPLES = {
    "twitch-profile": twitch_profile,
    "twitch-category": twitch_category,
    "twitch-stream": twitch_stream,
}
DEFAULT = ['twitch-profile', 'twitch-category', 'twitch-stream']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
