#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — 전체 링크 검사

사용법:
    python3 tools/check_links.py

모든 *.html 의 href / src 를 훑어
  1) 사이트 안 상대경로가 실제 파일로 존재하는지
  2) #앵커 링크의 대상 id/name 이 그 문서에 있는지
를 확인한다. 외부(http/https/mailto/tel) 링크는 여기서 검사하지 않는다(별도 curl 점검).
문제가 있으면 목록을 출력하고 종료코드 1 로 끝난다.
"""
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []   # (tag, attr, value)
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])
        if tag == "a" and "name" in d:
            self.ids.add(d["name"])
        for attr in ("href", "src"):
            if attr in d and d[attr] is not None:
                self.links.append((tag, attr, d[attr]))


def html_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.endswith(".html"):
                yield os.path.join(base, f)


def main():
    cache = {}

    def parsed(path):
        if path not in cache:
            c = Collector()
            with open(path, encoding="utf-8") as fh:
                c.feed(fh.read())
            cache[path] = c
        return cache[path]

    problems = []
    checked = 0

    for path in sorted(html_files()):
        rel = os.path.relpath(path, ROOT)
        doc = parsed(path)
        for tag, attr, value in doc.links:
            v = value.strip()
            if not v or v.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "data:")):
                continue
            checked += 1
            parts = urlsplit(v)
            target_path = unquote(parts.path)
            fragment = unquote(parts.fragment)

            if target_path in ("", "./"):
                target = path
            else:
                if target_path.startswith("/"):
                    target = os.path.join(ROOT, target_path.lstrip("/"))
                else:
                    target = os.path.normpath(os.path.join(os.path.dirname(path), target_path))

            if os.path.isdir(target):
                target = os.path.join(target, "index.html")

            if not os.path.exists(target):
                problems.append(f"{rel}: missing target for {attr}=\"{v}\" -> {os.path.relpath(target, ROOT)}")
                continue

            if fragment and target.endswith(".html"):
                if fragment not in parsed(target).ids:
                    problems.append(f"{rel}: missing anchor #{fragment} in {os.path.relpath(target, ROOT)}")

    print(f"html files: {len(list(html_files()))} · internal links checked: {checked} · problems: {len(problems)}")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
