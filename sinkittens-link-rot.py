#!/usr/bin/env python3
"""
sinkittens-link-rot.py — official-doors sweep for SinKittens.

Walks roster.json (collars' page files, verified on disk) and every external
URL found in the kitten pages (kitties/*.html link grids). HTTP statuses via
stdlib only (urllib). Public-door law: HEAD/GET once, no retries beyond 1,
no scraping, no logins. Results append to rot-log.jsonl (append-only chain
of the sweep, tamper-evident via prev_hash).

Usage: python sinkittens-link-rot.py [--sinkittens C:/Users/uhwtf/sinkittens]
"""
import argparse, datetime, glob, gzip, hashlib, json, os, re, sys, time
import urllib.request, urllib.error
from pathlib import Path

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()

def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "SinKittensLinkSweep/1.0 (+door integrity check)"})
    started = time.time()
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        body = getattr(r, "read", lambda: b"")()
        if body[:2] == b"\x1f\x8b":
            try: body = gzip.decompress(body)
            except Exception: pass
        return {"status": r.status, "ms": int((time.time()-started)*1000), "bytes": len(body)}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "ms": int((time.time()-started)*1000), "bytes": 0}
    except Exception as e:
        return {"status": 0, "ms": int((time.time()-started)*1000), "bytes": 0, "err": str(e)[:90]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sinkittens", default=r"C:/Users/uhwtf/sinkittens")
    ap.add_argument("--timeout", type=int, default=15)
    args = ap.parse_args()
    root = Path(args.sinkittens)
    results = []

    # 1) roster integrity: every non-open collar's page must exist on disk
    roster = json.loads((root / "roster.json").read_text(encoding="utf-8"))
    for c in roster.get("collars", []):
        if c.get("state") == "open" or not c.get("href"):
            continue
        page = root / c["href"].replace("/", os.sep)
        results.append({"kind": "page-file", "collar": c.get("n"), "target": c["href"],
                        "status": 200 if page.exists() else 404})

    # 2) external doors: URLs quoted in kitties/*.html (placeholders starting '#\n'
    #    are design stubs and skipped; real URLs only)
    for page_file in glob.glob(str(root / "kitties" / "*.html")):
        html = Path(page_file).read_text(encoding="utf-8", errors="replace")
        # doors = <a> anchors only; <link> tags are plumbing, not doors
        for url in re.findall(r'<a\s[^>]*href="(https?://[^"]+)"', html):
            if url.startswith("https://t.me/JANAX402_bot"):
                continue  # house desk: always-on, skip
            r = fetch(url, args.timeout)
            results.append({"kind": "external", "page": Path(page_file).name,
                            "target": url[:110], **r})

    # 3) chain the sweep log
    log_path = root / "rot-log.jsonl"
    prev = "0" * 64
    if log_path.exists():
        for line in log_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try: prev = json.loads(line).get("hash", prev)
                except Exception: pass
    broken = 0
    with log_path.open("a", encoding="utf-8") as f:
        for r in results:
            if r["kind"] == "page-file":
                r["ok"] = r["status"] == 200
            elif "status" in r:
                r["ok"] = 200 <= r["status"] < 400
            if not r.get("ok"):
                broken += 1
            entry = {"ts": now(), "prev_hash": prev, "result": r}
            entry["hash"] = hashlib.sha256(
                json.dumps(entry, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            f.write(json.dumps(entry) + "\n")
            prev = entry["hash"]

    dead = [r for r in results if not r.get("ok", True)]
    print(f"sweep complete: {len(results)} targets, {broken} flagged")
    for r in dead:
        print("  !!", r.get("target", "?"), "→", r.get("status", r.get("err")))
    print("log: rot-log.jsonl (hashed, append-only)")

if __name__ == "__main__":
    main()
