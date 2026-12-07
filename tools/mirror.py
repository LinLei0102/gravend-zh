import os, re, json, sys, threading, queue, hashlib
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ORIGIN = "https://www.gravend.net"
OUT = r"D:/自制产物/Gravend 汉化/site-original"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"}

def path_to_file(url):
    p = url.split("//", 1)[-1].split("/", 1)[-1] if "//" in url else url.lstrip("/")
    p = p.split("?")[0]
    if p == "" or p.endswith("/"):
        p += "index.html"
    return os.path.join(OUT, p.replace("/", os.sep))

log = []
lock = threading.Lock()

def fetch(url, expect_binary=None):
    dest = path_to_file(url)
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
            ctype = r.headers.get("Content-Type", "")
            code = r.status
    except Exception as e:
        with lock: log.append({"url": url, "err": str(e)})
        return None
    if "text/html" in ctype and expect_binary:
        with lock: log.append({"url": url, "err": "html-fallback", "code": code})
        return None
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "wb") as f:
        f.write(data)
    with lock: log.append({"url": url, "code": code, "bytes": len(data), "ctype": ctype})
    return data

# 1) core pages
pages = ["/", "/manifest.webmanifest", "/favicon.ico", "/pwa-192.png", "/art-backlog/", "/robots.txt"]
for p in pages:
    fetch(ORIGIN + p)

# 2) from url list + chunks in index.html/js
assets = [u.strip() for u in open(os.path.join(OUT, "_urls.txt"), encoding="utf-8").read().split("\n") if u.strip()]
index_js = open(os.path.join(OUT, "_raw", "index-dyHaWIeK.js"), encoding="utf-8").read()
extra = set()
for m in re.finditer(r"[\"'](/assets/[A-Za-z0-9_@./-]+?\.[a-z0-9]{2,5})[\"']", index_js):
    extra.add(m.group(1))
for m in re.finditer(r"[\"'](/assets/[A-Za-z0-9_@./-]+?\.[a-z0-9]{2,5})[\"']", open(os.path.join(OUT, "_raw", "index-dyHaWIeK.js"), encoding="utf-8").read()):
    pass
urls = sorted(set(assets) | extra)
print("TOTAL_ASSET_URLS", len(urls), flush=True)

def job(u):
    return fetch(ORIGIN + u, expect_binary=True)

with ThreadPoolExecutor(max_workers=24) as ex:
    list(ex.map(job, urls))

ok = [e for e in log if "bytes" in e]
bad = [e for e in log if "err" in e]
print("OK", len(ok), "BAD", len(bad), "TOTAL_BYTES", sum(e["bytes"] for e in ok))
print("BAD_SAMPLE", json.dumps(bad[:20]))
json.dump(log, open(os.path.join(OUT, "_download_log.json"), "w", encoding="utf-8"), indent=1)
