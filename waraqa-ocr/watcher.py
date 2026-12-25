"""Watch /inbox for Arabic PDFs/images, OCR with Waraqa, drop a searchable
PDF plus a metadata JSON into Paperless-ngx's consume folder."""
import json
import os
import shutil
import subprocess
import time
import unicodedata
from pathlib import Path

INBOX = Path("/inbox")
CONSUME = Path("/consume")
POLL = int(os.environ.get("POLL_SECONDS", "10"))
SUFFIXES = {".pdf", ".png", ".jpg", ".jpeg", ".tiff", ".tif"}


def strip_tashkeel(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKC", text)
                   if not ("ً" <= c <= "ٟ" or c == "ٰ"))


def process(path: Path) -> None:
    work = Path("/tmp") / path.stem
    work.mkdir(exist_ok=True)
    subprocess.run(["waraqa", str(path), "-o", str(work)], check=True)
    searchable = next(work.rglob("*.pdf"), None)
    text = ""
    for txt in work.rglob("*.txt"):
        text += txt.read_text(encoding="utf-8", errors="ignore") + "\n"
    target = CONSUME / f"{path.stem}.pdf"
    if searchable:
        shutil.copy(searchable, target)
    else:
        shutil.copy(path, target)
    # Dual index payload: exact (with tashkeel) + stripped, for search.
    (CONSUME / f"{path.stem}.waraqa.json").write_text(json.dumps({
        "source": path.name,
        "ocr_engine": "waraqa",
        "text_exact": text,
        "text_stripped": strip_tashkeel(text),
    }, ensure_ascii=False), encoding="utf-8")
    path.rename(path.with_suffix(path.suffix + ".done"))


def main() -> None:
    INBOX.mkdir(exist_ok=True)
    CONSUME.mkdir(exist_ok=True)
    while True:
        for path in sorted(INBOX.iterdir()):
            if path.suffix.lower() in SUFFIXES and path.is_file():
                try:
                    process(path)
                except Exception as exc:  # keep the watcher alive
                    print(f"failed {path.name}: {exc}", flush=True)
                    path.rename(path.with_suffix(path.suffix + ".failed"))
        time.sleep(POLL)


if __name__ == "__main__":
    main()
