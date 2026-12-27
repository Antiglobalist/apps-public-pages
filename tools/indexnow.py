#!/usr/bin/env python3
"""indexnow.py: сообщить Яндексу адреса страниц игр из sitemap.xml. Запускать после публикации."""
import json, re, sys, urllib.error, urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
base = "https://antiglobalist.github.io/apps-public-pages/"
urls = [u for u in re.findall(r"<loc>([^<]+)", (root / "sitemap.xml").read_text()) if u.startswith(base + "apps/")]
body = {"host": "antiglobalist.github.io", "key": (root / "indexnow-key.txt").read_text().strip(),
        "keyLocation": base + "indexnow-key.txt", "urlList": urls}
ask = urllib.request.Request("https://yandex.com/indexnow", json.dumps(body).encode(), {"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(ask, timeout=30) as r:
        print("адресов:", len(urls), "ответ:", r.status, r.read().decode()[:200])
except urllib.error.HTTPError as e:
    sys.exit(f"ответ: {e.code} {e.read().decode()[:300]}")
