#!/usr/bin/env python3
import json
import sys
import urllib.parse
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://wallhaven.cc/api/v1/search"
DEST_DIR = Path.home() / "Pictures"

def main() -> int:
    params = {"sorting": "random", "purity": "100"}
    if len(sys.argv) > 1:
        params["q"] = " ".join(sys.argv[1:])

    url = f"{API_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "havenfetch/v1.0 (Redzd)"})

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8")).get("data") or []
        if not data:
            print("error: no wallpaper found", file=sys.stderr)
            return 1

        img_url = data[0]["path"]
        wall_id = data[0]["id"]
        ext = Path(urllib.parse.urlparse(img_url).path).suffix or ".jpeg"
        dest = DEST_DIR / f"wallhaven-{wall_id}{ext}"

        DEST_DIR.mkdir(parents=True, exist_ok=True)
        img_req = urllib.request.Request(img_url, headers={"User-Agent": "havenfetch/v1.0 (Redzd)"})
        with urllib.request.urlopen(img_req, timeout=30) as resp, dest.open("wb") as out:
            out.write(resp.read())
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"saved: {dest}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
