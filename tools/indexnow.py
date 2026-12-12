#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — IndexNow 즉시 색인 요청 (네이버·빙·얀덱스·Seznam).

키 파일: 사이트 루트의 <key>.txt (예: https://nihaouhak.com/ca8e3ba70452ff5e79cf6fb19e1b0803.txt)

사용법:
    python3 tools/indexnow.py                # sitemap.xml 의 모든 URL (처음 한 번 전수 통보)
    python3 tools/indexnow.py --changed      # 최근 커밋(HEAD)에서 바뀐 페이지만
    python3 tools/indexnow.py --since HEAD~1 # 특정 커밋 이후 바뀐 페이지만
    python3 tools/indexnow.py URL [URL ...]  # 지정한 URL 만

배포 직후(푸시 후)에 실행해야 한다. IndexNow 는 색인을 보장하지 않고 '바뀌었다'만 알린다.
"""
import glob
import json
import os
import re
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "nihaouhak.com"
ENDPOINTS = [
    "https://api.indexnow.org/indexnow",
    "https://www.bing.com/indexnow",
    "https://searchadvisor.naver.com/indexnow",
]


def find_key():
    for path in sorted(glob.glob(os.path.join(ROOT, "*.txt"))):
        stem = os.path.basename(path)[:-4]
        if re.fullmatch(r"[0-9a-fA-F-]{8,128}", stem):
            with open(path, encoding="utf-8") as fh:
                if fh.read().strip() == stem:
                    return stem
    raise SystemExit("IndexNow key file not found at site root")


def sitemap_urls():
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as fh:
        return re.findall(r"<loc>([^<]+)</loc>", fh.read())


def changed_urls(since):
    out = subprocess.run(
        ["git", "diff", "--name-only", since, "HEAD"],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.split()
    urls = []
    for f in out:
        if not f.endswith(".html"):
            continue
        if f == "index.html":
            urls.append(f"https://{HOST}/")
        elif f in ("zh/index.html", "en/index.html", "zh/guide/index.html", "en/guide/index.html", "guide/index.html"):
            urls.append(f"https://{HOST}/{f.replace('index.html', '')}")
        else:
            urls.append(f"https://{HOST}/{f}")
    return sorted(set(urls))


def submit(urls, key):
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key}.txt",
        "urlList": urls,
    }
    body = json.dumps(payload).encode()
    for ep in ENDPOINTS:
        req = urllib.request.Request(
            ep, data=body,
            headers={"Content-Type": "application/json; charset=utf-8",
                     "User-Agent": "nihao-website-indexnow/1.0"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print(f"{r.status} {ep}")
        except Exception as exc:  # 엔드포인트별로 따로 기록
            print(f"ERR {ep} — {exc}")


def main():
    key = find_key()
    args = sys.argv[1:]
    if args and args[0] == "--changed":
        urls = changed_urls("HEAD~1")
    elif args and args[0] == "--since":
        urls = changed_urls(args[1])
        args = args[2:]
    elif args:
        urls = [u for u in args if u.startswith("http")]
    else:
        urls = sitemap_urls()
    urls = urls[:10000]
    if not urls:
        print("no URLs to submit")
        return
    print(f"{len(urls)} URLs -> IndexNow (key {key})")
    submit(urls, key)


if __name__ == "__main__":
    main()
