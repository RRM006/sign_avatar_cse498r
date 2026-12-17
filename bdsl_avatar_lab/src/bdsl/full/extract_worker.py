"""One video per new process to isolate MediaPipe native state; reads an explicit local request."""
import json
import sys
from pathlib import Path
from ..features.extract import extract_clip

def main():
    request = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    extract_clip(request["video"], request["output"], request.get("mode", "video"), request["fps"],
                 request["landmarker"], request["model"], request["meta"])

if __name__ == "__main__":
    main()
