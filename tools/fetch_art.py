#!/usr/bin/env python3
"""Baixa artes geradas e grava as versões WebP 1200/640 de cada artigo.

Uso: python3 tools/fetch_art.py <<'EOF'
slug-da-arte https://.../imagem.jpg
EOF
"""
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image

MYTH = Path(__file__).resolve().parent.parent / "site" / "assets" / "img" / "myth"
TMP = Path("/tmp/art")
TMP.mkdir(exist_ok=True)


def main() -> None:
    MYTH.mkdir(parents=True, exist_ok=True)
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        slug, url = line.split()
        raw = TMP / f"{slug}.jpg"
        if raw.exists():
            try:
                Image.open(raw).load()
            except OSError:
                raw.unlink()
        if not raw.exists():
            try:
                with urllib.request.urlopen(url, timeout=90) as resp:
                    raw.write_bytes(resp.read())
                Image.open(raw).load()
            except Exception as exc:  # noqa: BLE001
                print("ERRO", slug, exc)
                if raw.exists():
                    raw.unlink()
                continue
        im = Image.open(raw).convert("RGB")
        for width in (1200, 640):
            height = round(im.height * width / im.width)
            resized = im.resize((width, height), Image.LANCZOS)
            out = MYTH / f"{slug}-{width}.webp"
            resized.save(out, "WEBP", quality=80, method=5)
        print(slug, im.size)


if __name__ == "__main__":
    main()
