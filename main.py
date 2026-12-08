from pathlib import Path


PREDICTION = (
    "In 2027, AI agents will pay one another in stablecoins through open protocols, and machine-to-machine commerce—not human speculation—will become crypto’s dominant use."
)

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(PREDICTION, encoding="utf-8")
