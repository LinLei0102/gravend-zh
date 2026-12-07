import re, json, os, collections
base = r"D:/自制产物/Gravend 汉化/site-original"
js = open(os.path.join(base, "_raw", "index-dyHaWIeK.js"), encoding="utf-8").read()
urls = [u for u in open(os.path.join(base, "_urls.txt"), encoding="utf-8").read().split("\n") if u]
print("LEN", len(js), "URLS", len(urls))
print("tiles", len([u for u in urls if "tile" in u]))
print("EXT", dict(collections.Counter(u.rsplit(".", 1)[-1] for u in urls)))
for pat in ["tile_", "audio/", "music", "sfx", "mp3", "ogg", "woff", "WebAudio", "howler", "Assets\\/"]:
    print("ref", pat, len(re.findall(pat, js)))
audio = sorted(set(re.findall(r"[\"']([^\"']{0,60}(?:music|sfx|audio)[^\"']{0,60})[\"']", js, re.I)))[:20]
print("AUDIOSTR", json.dumps(audio)[:1200])
txt = sorted(set(re.findall(r"[\"']([A-Z][a-z]+(?: [A-Za-z']+){1,6}[.!?]?)[\"']", js)))
print("UISTR_COUNT", len(txt))
print("UISTR_SAMPLE", json.dumps(txt[:40]))
print("SAMPLE_ASSETS", json.dumps([u for u in urls if "tile" in u][:10]))
