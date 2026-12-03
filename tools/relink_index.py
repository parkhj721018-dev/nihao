#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""zh/index.html · en/index.html 의 대학·과정·장학금 링크를 /guide/ 상세 페이지로 교체.

한국어 페이지(index.html)는 건드리지 않는다.
"""
import re
import sys

ROOT = "/workspace/work/nihao-website"

UNI = {
    "https://cafe.daum.net/nihaoabroad/Oul2/816": "fudan",
    "https://cafe.daum.net/nihaoabroad/Oul2": "sjtu",
    "https://cafe.daum.net/nihaoabroad/Oul2/814": "pku",
    "https://cafe.daum.net/nihaoabroad/Oul2/827": "buaa",
    "https://cafe.daum.net/nihaoabroad/Oul2/818": "zju",
    "https://cafe.daum.net/nihaoabroad/Oul2/824": "ruc",
    "https://cafe.daum.net/nihaoabroad/Oul2/825": "bnu",
    "https://cafe.daum.net/nihaoabroad/Oul2/828": "muc",
    "https://cafe.daum.net/nihaoabroad/V6Iw/3": "tsinghua",
    "https://cafe.daum.net/nihaoabroad/Oul2/829": "bit",
    "https://cafe.daum.net/nihaoabroad/Oul2/830": "ustb",
    "https://cafe.daum.net/nihaoabroad/Oul2/831": "cufe",
}

T = {
    "zh": {
        "uni_title": "在本站阅读该校 2027 招生简章",
        "uni_aria": "2027 招生简章 — 本站中文版",
        "cards": [
            ("https://cafe.daum.net/nihaoabroad/Oul4/236", "guide/early-study.html", "查看2027中小学留学指南"),
            ("https://cafe.daum.net/nihaoabroad/Oul3/911", "guide/undergraduate.html", "查看2027本科招生指南"),
            ("https://cafe.daum.net/nihaoabroad/7tJc/158", "guide/preparatory-language.html", "查看2027预科·语言进修指南"),
            ("https://cafe.daum.net/nihaoabroad/Oul2/814", "guide/pku.html", "查看2027北大硕博简章"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw/7", "guide/csc-high-level.html", "查看CSC高水平奖学金指南"),
        ],
        "prep": ("https://cafe.daum.net/nihaoabroad/7jVm/123", "guide/preparatory-language.html",
                 "在社区查看预科·语言研修简章", "查看预科·语言进修指南"),
        "sch": [
            ("https://cafe.daum.net/nihaoabroad/V6Iw/7", "guide/csc-high-level.html", "查看社区公告", "查看奖学金指南"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw/5", "guide/csc-korea-type-a.html", "查看社区公告", "查看奖学金指南"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw/2", "guide/csc-excellence.html", "查看社区公告", "查看奖学金指南"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw", "guide/scholarships-local.html", "奖学金版块", "查看奖学金指南"),
        ],
    },
    "en": {
        "uni_title": "Read this university's 2027 guide on this site",
        "uni_aria": "2027 admissions guide — English edition on this site",
        "cards": [
            ("https://cafe.daum.net/nihaoabroad/Oul4/236", "guide/early-study.html", "2027 early-study guide"),
            ("https://cafe.daum.net/nihaoabroad/Oul3/911", "guide/undergraduate.html", "2027 undergraduate guide"),
            ("https://cafe.daum.net/nihaoabroad/7tJc/158", "guide/preparatory-language.html", "2027 foundation &amp; language guide"),
            ("https://cafe.daum.net/nihaoabroad/Oul2/814", "guide/pku.html", "PKU 2027 graduate guide"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw/7", "guide/csc-high-level.html", "CSC High-level scholarship guide"),
        ],
        "prep": ("https://cafe.daum.net/nihaoabroad/7jVm/123", "guide/preparatory-language.html",
                 "Preparatory &amp; language guides on our community", "2027 foundation &amp; language guide"),
        "sch": [
            ("https://cafe.daum.net/nihaoabroad/V6Iw/7", "guide/csc-high-level.html", "See the notice on our community", "Read the 2027 scholarship guide"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw/5", "guide/csc-korea-type-a.html", "See the notice on our community", "Read the 2027 scholarship guide"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw/2", "guide/csc-excellence.html", "See the notice on our community", "Read the 2027 scholarship guide"),
            ("https://cafe.daum.net/nihaoabroad/V6Iw", "guide/scholarships-local.html", "Scholarship board", "Read the 2027 scholarship guide"),
        ],
    },
}


def process(lang):
    path = f"{ROOT}/{lang}/index.html"
    src = open(path, encoding="utf-8").read()
    orig = src
    t = T[lang]

    # 1) 마감일 표 대학명 링크
    def uni_sub(m):
        url = m.group("url")
        slug = UNI.get(url)
        if not slug:
            return m.group(0)
        return (f'<a class="uni-link" href="guide/{slug}.html" title="{t["uni_title"]}" '
                f'aria-label="{t["uni_aria"]}">')
    src, n_uni = re.subn(
        r'<a class="uni-link" href="(?P<url>https://cafe\.daum\.net/nihaoabroad/[^"]+)" '
        r'target="_blank" rel="noopener" title="[^"]*" aria-label="[^"]*">',
        uni_sub, src)

    # 1b) 상해교통대 — 직링크 글이 없어 앵커가 없는 행은 이름을 새로 감싼다
    sjtu_name = {"zh": "上海交通大学", "en": "Shanghai Jiao Tong University"}[lang]
    pat_sjtu = re.compile(
        r'<td class="uni" data-label="[^"]*"><strong>' + re.escape(sjtu_name) + r'</strong>')
    src, n_sjtu = pat_sjtu.subn(
        lambda m: m.group(0).replace(
            f'<strong>{sjtu_name}</strong>',
            f'<a class="uni-link" href="guide/sjtu.html" title="{t["uni_title"]}" '
            f'aria-label="{t["uni_aria"]}"><strong>{sjtu_name}</strong>'
            f'<i class="ext" aria-hidden="true">↗</i></a>'),
        src, count=1)
    n_uni += n_sjtu

    # 2) 과정 카드 01~03
    n_card = 0
    for url, newhref, newtext in t["cards"]:
        pat = re.compile(
            r'href="' + re.escape(url) + r'" target="_blank" rel="noopener">([^<]*)')
        src, k = pat.subn(lambda m: f'href="{newhref}">{newtext}', src, count=1)
        n_card += k

    # 3) 예과·어학연수 줄
    url, newhref, oldtext, newtext = t["prep"]
    src, n_prep = re.subn(re.escape(f'href="{url}" target="_blank" rel="noopener">{oldtext}'),
                          f'href="{newhref}">{newtext}', src, count=1)

    # 4) 장학금 카드
    n_sch = 0
    for url, newhref, oldtext, newtext in t["sch"]:
        src, k = re.subn(re.escape(f'href="{url}" target="_blank" rel="noopener">{oldtext}'),
                         f'href="{newhref}">{newtext}', src, count=1)
        n_sch += k

    open(path, "w", encoding="utf-8").write(src)
    print(f"{lang}: uni {n_uni}/12 · card {n_card}/5 · prep {n_prep}/1 · scholarship {n_sch}/4 · changed {src != orig}")


if __name__ == "__main__":
    for lang in ("zh", "en"):
        process(lang)
