#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — 상단 마감 공지 띠 배너 (자동 갱신용)

`tools/deadline_banner.json` 의 내용으로 배너 HTML 을 만들어
  · index.html / zh/index.html / en/index.html  의 `<!-- DEADLINE-BANNER:BEGIN -->` ~ `END` 사이
  · zh·en 요강 허브(guide_build.build_hub) 상단
에 넣는다. guide_build.py 가 실행될 때마다 불려 내용이 최신으로 맞춰진다.

JSON 갱신 방법:
  · 항목 추가·삭제·문구 수정 후 `version` 을 바꾸면(예: 2026-12-21a) 닫았던 방문자에게도 다시 보인다.
  · D-day 는 방문 브라우저의 오늘 날짜(한국 시간)로 script.js 가 계산하고, 지난 항목은 숨긴다.
  · link 는 `slug`(요강 상세 페이지, 해당 언어 판이 있으면 그쪽으로) 우선, 없으면 `url`(다음 카페 글).

사용법:
    python3 tools/deadline_banner.py          # 세 언어 첫화면 배너만 갱신
    python3 tools/guide_build.py              # 요강 빌드 + 허브 배너 + 첫화면 배너 함께 갱신
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "tools", "deadline_banner.json")
BEGIN = "<!-- DEADLINE-BANNER:BEGIN -->"
END = "<!-- DEADLINE-BANNER:END -->"
INDEX_FILES = {"ko": "index.html", "zh": "zh/index.html", "en": "en/index.html"}


def load():
    with open(DATA, encoding="utf-8") as fh:
        return json.load(fh)


def esc(s):
    return html.escape(str(s), quote=True)


def _guide_exists(slug, lang):
    base = os.path.join(ROOT, "guide") if lang == "ko" else os.path.join(ROOT, lang, "guide")
    return bool(slug) and os.path.exists(os.path.join(base, slug + ".html"))


def href_for(item, lang, prefix):
    slug = item.get("slug")
    if _guide_exists(slug, lang):
        return prefix + slug + ".html"
    return item.get("url") or "#deadlines"


def render(lang, prefix="guide/", more_href="#deadlines"):
    """배너 HTML 한 덩이. prefix 는 요강 페이지까지의 상대 경로('guide/' 또는 '')."""
    d = load()
    label = d["labels"][lang]
    items = []
    for it in d["items"]:
        href = href_for(it, lang, prefix)
        attrs = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        items.append(
            '<li class="dlnotice-item"><a href="%s"%s><span class="dd" data-date="%s"></span>%s</a></li>'
            % (esc(href), attrs, esc(it["date"]), esc(it[lang]))
        )
    return (
        BEGIN + "\n"
        '<div class="dlnotice" id="dlnotice" data-version="' + esc(d.get("version", "v1")) + '" data-max="' + esc(d.get("max", 8)) + '" role="region" aria-label="' + esc(label) + '">\n'
        '  <div class="dlnotice-in">\n'
        '    <span class="dlnotice-label"><i></i>' + esc(label) + '</span>\n'
        '    <ul class="dlnotice-list">' + "".join(items) + '</ul>\n'
        '    <a class="dlnotice-more" href="' + esc(more_href) + '">' + esc(d["more"][lang]) + ' <span aria-hidden="true">→</span></a>\n'
        '    <button class="dlnotice-x" type="button" aria-label="' + esc(d["close"][lang]) + '">✕</button>\n'
        '  </div>\n'
        '</div>\n'
        + END
    )


def sync(lang=None):
    """index.html 3개 언어의 배너 블록을 최신 JSON 으로 바꿔 쓴다(없으면 <body> 바로 뒤에 넣는다)."""
    out = []
    for lg in ([lang] if lang else ["ko", "zh", "en"]):
        path = os.path.join(ROOT, INDEX_FILES[lg])
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            s = fh.read()
        block = render(lg, "guide/", "#deadlines")
        if BEGIN in s and END in s:
            a = s.index(BEGIN)
            b = s.index(END) + len(END)
            s = s[:a] + block + s[b:]
        elif "<body>" in s:
            s = s.replace("<body>", "<body>\n\n" + block + "\n", 1)
        else:
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(s)
        out.append(INDEX_FILES[lg])
    return out


if __name__ == "__main__":
    print("deadline banner synced:", ", ".join(sync()))
