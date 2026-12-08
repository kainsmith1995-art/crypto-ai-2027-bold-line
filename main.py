from pathlib import Path


PREDICTION = (
    "By December 2027, autonomous AI agents will settle over half of machine-to-machine commerce in stablecoins, making software—not people—crypto’s first mass user."
)

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(PREDICTION, encoding="utf-8")
