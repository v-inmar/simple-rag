import json
import os
from pathlib import Path
import subprocess
import sys

from shared.errors import Problem


def extract(data: bytes, fmt: str) -> list[dict]:
    limit = Problem(413, "extraction_limit", "This document is too complex. Split it into smaller files.")
    try:
        output = subprocess.run(
            [sys.executable, "-I", str(Path(__file__).with_name("extract.py")), fmt],
            input=data, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=22, env={"TIKTOKEN_CACHE_DIR": os.environ["TIKTOKEN_CACHE_DIR"]},
        )
    except subprocess.TimeoutExpired:
        raise limit from None
    if output.returncode == 2 or output.returncode < 0:
        raise limit
    if output.returncode:
        raise Problem(422, "invalid_document", "Check the format, password protection or UTF-8 encoding.")
    chunks = json.loads(output.stdout)
    if not chunks:
        raise Problem(422, "no_text", "Choose a file with readable text. Scans require OCR.")
    return chunks
