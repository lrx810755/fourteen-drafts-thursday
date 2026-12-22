# Entry line: 227 characters, limit 240, one sentence.
import os
from pathlib import Path

EXCUSE = (
    "Sorry, I read your 9:47 text in the pharmacy queue by the cough "
    "syrup, drafted 14 replies, deleted the honest one, and by the time "
    "I settled on a normal-sounding 'haha yes' it was Thursday and "
    "sending it felt like a confession."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
