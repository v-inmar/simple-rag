"""Run in a separate Python process with stdin as the only document source."""
import io
import json
import re
import resource
import sys
import zipfile


class Limit(Exception):
    pass


def pages(data, fmt):
    if fmt == "pdf":
        from pypdf import PdfReader
        if not data.startswith(b"%PDF-"):
            raise ValueError()
        reader = PdfReader(io.BytesIO(data))
        if reader.is_encrypted:
            raise ValueError()
        for number, page in enumerate(reader.pages, 1):
            yield number, page.extract_text()
    elif fmt == "docx":
        from docx import Document
        from docx.table import Table
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            sizes = archive.infolist()
            if len(sizes) > 2048 or sum(i.file_size for i in sizes) > 50_000_000:
                raise Limit()
        doc = Document(io.BytesIO(data))
        parts = []
        for block in doc.iter_inner_content():
            if isinstance(block, Table):
                parts.extend(" | ".join(c.text for c in row.cells) for row in block.rows)
            else:
                parts.append(block.text)
        yield None, "\n\n".join(parts)
    else:
        text = data.decode("utf-8-sig")
        if text.startswith(("%PDF-", "PK\x03\x04")) or re.search(r"[\x01-\x08\x0e-\x1f]", text):
            raise ValueError()
        yield None, text


def chunks(data, fmt):
    import tiktoken
    codec = tiktoken.get_encoding("cl100k_base")
    produced = 0
    for page, source in pages(data, fmt):
        text = source.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n")
        text = re.sub(r"[^\S\n]+", " ", text)
        text = re.sub(r" *\n *", "\n", text).strip()
        text = re.sub(r"\n{3,}", "\n\n", text)
        ids = codec.encode_ordinary(text)
        start = 0
        while start < len(ids):
            end = min(start + 512, len(ids))
            while end > start:
                try:
                    content = codec.decode(ids[start:end], errors="strict")
                except UnicodeDecodeError:
                    end -= 1
                    continue
                count = len(codec.encode_ordinary(content))
                if count <= 512:
                    break
                end -= 1
            if end <= start:
                raise ValueError()
            if content.strip():
                produced += 1
                if produced > 4096:
                    raise Limit()
                yield dict(page=page, content=content, token_count=count)
            if end == len(ids):
                break
            start = end - 64
            while start < end and codec.decode_single_token_bytes(ids[start])[0] & 192 == 128:
                start += 1


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_AS, (512 << 20, 512 << 20))
    resource.setrlimit(resource.RLIMIT_CPU, (18, 19))
    try:
        result = list(chunks(sys.stdin.buffer.read(), sys.argv[1]))
        print(json.dumps(result, ensure_ascii=False))
    except (MemoryError, Limit):
        sys.exit(2)
    except Exception:
        sys.exit(1)
