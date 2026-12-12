#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — sitemap.xml 생성기.

- 사이트의 실제 HTML 파일을 훑어 URL 목록을 만든다(빠짐·중복 없음).
- lastmod 는 그 파일의 마지막 git 커밋 날짜(커밋 이력이 없으면 파일 수정 날짜).
- 각 URL 에 hreflang(ko·zh-Hans·en·x-default) 대체 링크를 함께 적는다.
- guide_build.py 가 페이지를 만든 뒤 자동 호출하고, 단독으로도 실행할 수 있다:
      python3 tools/make_sitemap.py
"""
import os
import re
import subprocess
import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nihaouhak.com"


def git_date(relpath):
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", relpath],
            cwd=ROOT, capture_output=True, text=True, timeout=20,
        ).stdout.strip()
        if out:
            return out
    except Exception:
        pass
    return datetime.date.fromtimestamp(
        os.path.getmtime(os.path.join(ROOT, relpath))).isoformat()


def head_links(relpath):
    """페이지 <head>에서 canonical 과 hreflang 대체 URL 을 읽는다."""
    with open(os.path.join(ROOT, relpath), encoding="utf-8") as fh:
        head = fh.read(12000).split("</head>")[0]
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', head)
    alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', head))
    return (canon.group(1) if canon else None), alts


def collect():
    entries = []

    # 언어별 홈
    entries.append({
        "loc": SITE + "/", "lastmod": git_date("index.html"), "priority": "1.0",
        "changefreq": "daily",
        "alts": {"ko": SITE + "/", "zh-Hans": SITE + "/zh/", "en": SITE + "/en/", "x-default": SITE + "/"},
    })
    entries.append({
        "loc": SITE + "/zh/", "lastmod": git_date("zh/index.html"), "priority": "1.0",
        "changefreq": "daily",
        "alts": {"ko": SITE + "/", "zh-Hans": SITE + "/zh/", "en": SITE + "/en/", "x-default": SITE + "/"},
    })
    entries.append({
        "loc": SITE + "/en/", "lastmod": git_date("en/index.html"), "priority": "0.9",
        "changefreq": "daily",
        "alts": {"ko": SITE + "/", "zh-Hans": SITE + "/zh/", "en": SITE + "/en/", "x-default": SITE + "/"},
    })

    # 한국어 요강 (/guide/) — ko_guide_build.py 가 만드는 12쪽 + 허브
    kdir = os.path.join(ROOT, "guide")
    if os.path.isdir(kdir):
        for name in sorted(os.listdir(kdir)):
            if not name.endswith(".html"):
                continue
            rel = f"guide/{name}"
            canon, alts = head_links(rel)
            if not canon:
                continue
            hub = name == "index.html"
            entries.append({
                "loc": canon,
                "lastmod": git_date(rel),
                "priority": "0.9" if hub else "0.8",
                "changefreq": "weekly" if hub else "monthly",
                "alts": alts,
            })

    for lang in ("zh", "en"):
        for name in sorted(os.listdir(os.path.join(ROOT, lang, "guide"))):
            if not name.endswith(".html"):
                continue
            rel = f"{lang}/guide/{name}"
            canon, alts = head_links(rel)
            if not canon:
                continue
            hub = name == "index.html"
            entries.append({
                "loc": canon,
                "lastmod": git_date(rel),
                "priority": "0.9" if hub else "0.8",
                "changefreq": "weekly" if hub else "monthly",
                "alts": alts,
            })
    entries.sort(key=lambda e: e["loc"])
    return entries


def build(write=True):
    entries = collect()
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for e in entries:
        out.append("  <url>")
        out.append(f'    <loc>{e["loc"]}</loc>')
        if e.get("lastmod"):
            out.append(f'    <lastmod>{e["lastmod"]}</lastmod>')
        out.append(f'    <changefreq>{e["changefreq"]}</changefreq>')
        out.append(f'    <priority>{e["priority"]}</priority>')
        for code, href in e["alts"].items():
            out.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{href}"/>')
        out.append("  </url>")
    out.append("</urlset>")
    xml = "\n".join(out) + "\n"
    if write:
        with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
            fh.write(xml)
    return entries, xml


if __name__ == "__main__":
    ents, xml = build()
    print(f"sitemap.xml: {len(ents)} URLs, {len(xml)} bytes")
    for e in ents[:3]:
        print(" ", e["loc"], e["lastmod"])
