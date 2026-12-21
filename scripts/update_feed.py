#!/usr/bin/env python3
"""Denná aktualizácia feed.json zo zdrojov, ktoré majú RSS/Atom.

Spúšťa ju GitHub Action (.github/workflows/feed.yml). Bez kľúčov a bez
externých závislostí okrem defusedxml (bezpečné parsovanie XML).
Ručne kurátorované položky zdrojov bez RSS (SHMÚ, SK-CERT, ŠÚKL, WHO) ostávajú.
"""
import html
import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

from defusedxml import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
FEED = ROOT / "feed.json"
PER_SOURCE = 10      # najnovšie položky z jedného zdroja
MAX_ITEMS = 300
KEEP_DAYS = 120
UA = "vchille.sk feed bot (+https://vchille.sk)"
# Na web idú len správy, ktoré súvisia s bezpečím a pripravenosťou (nie výberové konania, odbory, tlačové PR).
CRISIS = re.compile(
    r"výstrah|varovan|povod|záplav|sirén|tiesň|\b112\b|\b153\b|evaku|krízov|nebezpeč|ohrozen|"
    r"stiahnut|nevyhovujúci výrobok|rizikov|nákaz|epidém|pandém|chrípk|ochoren|vírus|salmonel|"
    r"výpad|blackout|požiar|zemetras|kybern|podvod|phishing|núdzov|civiln|úkryt|jód|radiač|"
    r"mráz|horúčav|víchric|búrk|sneh|lavín|smog|sucho|hasič|záchran|"
    r"warning|alert|outbreak|flood|earthquake|wildfire|storm|heat|cold wave|ebola|measles|avian|"
    r"risk to|threat|emergency|recall", re.I)
EUROPE = re.compile(r"slovak|czech|ukrain|poland|polish|hungar|austria|europe|germany|romania|"
                    r"moldova|balkan|serbia|croatia|slovenia|italy|greece|turkey|türkiye", re.I)


def relevant(src_id, title):
    if src_id == "usgs":
        m = re.match(r"M\s*([0-9.]+)", title)
        return bool(m) and (float(m.group(1)) >= 7.0 or bool(EUROPE.search(title)))
    if src_id in ("reliefweb", "gdacs"):
        return bool(EUROPE.search(title)) and not title.lower().startswith("green")
    return bool(CRISIS.search(title))
ATOM = "{http://www.w3.org/2005/Atom}"


def clean(text, n):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"[\u0000-\u0008\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def day(raw):
    raw = (raw or "").strip()
    if not raw:
        return None
    try:
        return parsedate_to_datetime(raw).astimezone(timezone.utc).date().isoformat()
    except (TypeError, ValueError):
        pass
    m = re.match(r"(\d{4}-\d{2}-\d{2})", raw)
    return m.group(1) if m else None


def good_url(u):
    return isinstance(u, str) and u.startswith("https://") and len(u) < 600 and not re.search(r"[\s<>\"']", u)


def text_of(el, *names):
    for name in names:
        child = el.find(name)
        if child is not None and (child.text or "").strip():
            return child.text
    return ""


def parse(xml_bytes, src):
    root = ET.fromstring(xml_bytes)
    out = []
    if root.tag == ATOM + "feed":
        for e in root.findall(ATOM + "entry"):
            link = ""
            for l in e.findall(ATOM + "link"):
                if l.get("rel", "alternate") == "alternate":
                    link = l.get("href", "")
                    break
            out.append({
                "title": text_of(e, ATOM + "title"),
                "url": link,
                "date": day(text_of(e, ATOM + "updated", ATOM + "published")),
                "sum": text_of(e, ATOM + "summary", ATOM + "content"),
            })
    else:
        for i in root.iter("item"):
            out.append({
                "title": text_of(i, "title"),
                "url": text_of(i, "link").strip(),
                "date": day(text_of(i, "pubDate", "{http://purl.org/dc/elements/1.1/}date")),
                "sum": text_of(i, "description"),
            })
    items = []
    for it in out:
        title = clean(it["title"], 200)
        if not title or not it["date"]:
            continue
        if not relevant(src["id"], title):
            continue
        url = it["url"] if good_url(it["url"]) else src.get("url", "")
        world = src.get("scope") == "world"
        items.append({"src": src["id"], "title": title, "date": it["date"],
                      "url": url, "sum": "" if world else clean(it["sum"], 220), "auto": True})
    items.sort(key=lambda x: x["date"], reverse=True)
    return items[:PER_SOURCE]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read(3_000_000)


def main():
    feed = json.loads(FEED.read_text(encoding="utf-8"))
    today = datetime.now(timezone.utc).date()
    fresh, failed = [], []
    for src in feed["sources"]:
        if not good_url(src.get("rss")):
            continue
        try:
            fresh += parse(fetch(src["rss"]), src)
        except Exception as e:  # jeden pokazený zdroj nezastaví ostatné
            failed.append(f"{src['id']}: {type(e).__name__}")
    seen, merged = set(), []
    for it in fresh + feed["items"]:
        key = (it.get("src"), it.get("title"), it.get("url"))
        if key in seen:
            continue
        seen.add(key)
        merged.append(it)
    cutoff = (today - timedelta(days=KEEP_DAYS)).isoformat()
    merged = [i for i in merged if not i.get("auto") or (str(i.get("date", "")) >= cutoff and relevant(i.get("src"), i.get("title", "")))]
    merged.sort(key=lambda x: str(x.get("date", "")), reverse=True)
    feed["items"] = merged[:MAX_ITEMS]
    feed["updated"] = today.isoformat()
    FEED.write_text(json.dumps(feed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"nových: {len(fresh)}, spolu: {len(feed['items'])}")
    if failed:
        print("zlyhali:", ", ".join(failed), file=sys.stderr)


if __name__ == "__main__":
    main()
