#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — 한국어 요강 상세 페이지 생성기

사용법:
    python3 tools/ko_guide_build.py           # guide/*.html 생성 (한국어 12쪽 + 허브)
    python3 tools/ko_guide_build.py --check   # 빠진 파일만 점검

콘텐츠는 tools/ko_content_*.py 의 PAGES 목록에서 온다.
중국어·영어 페이지(zh/en)와 같은 style.css 클래스(g-head·g-hero·g-facts·g-sec·
g-tb·g-src·g-hub)를 그대로 써서 디자인을 맞춘다.
"""
import os
import re
import sys
import html
import json
import importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nihaouhak.com"

OG_IMAGE = SITE + "/assets/og-default.jpg"
LOGO_IMAGE = SITE + "/assets/logo-512.png"

ORG = {
    "name": "니하오유학",
    "alternateName": ["니하오유학원", "你好留学", "Nihao Study Abroad"],
    "url": SITE + "/",
    "logo": LOGO_IMAGE,
    "image": OG_IMAGE,
    "telephone": "+82-10-3019-6990",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "수영로 312, 21센츄리빌딩 603호",
        "addressLocality": "남구",
        "addressRegion": "부산광역시",
        "addressCountry": "KR",
    },
    "sameAs": [
        "https://cafe.daum.net/nihaoabroad",
        "https://cafe.naver.com/nihaouhak01",
        "https://blog.naver.com/nihaouhak01",
        "https://www.youtube.com/@%EB%8B%88%ED%95%98%EC%98%A4%EC%9C%A0%ED%95%99",
        "https://clip.naver.com/@nihao_beijing",
    ],
}
ORG_ID = SITE + "/#organization"
WEBSITE_ID = SITE + "/#website"

GROUPS = {
    "uni": {"label": "대학별 입학요강", "anchor": "courses"},
    "scholarship": {"label": "중국정부장학금(CSC)", "anchor": "scholarships"},
    "medical": {"label": "의학 계열", "anchor": "courses"},
    "course": {"label": "어학연수·조기유학", "anchor": "courses"},
}
GROUP_ORDER = ["uni", "scholarship", "medical", "course"]


def ld_block(data):
    s = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + s.replace("</", "<\\/") + "</script>"


def organization_node():
    node = {"@type": "Organization", "@id": ORG_ID}
    node.update(ORG)
    return node


def _tidy(out):
    out = out.rstrip(" ,;·")
    KO_STOP = ("및", "와", "과", "또는", "그리고")
    changed = True
    while changed:
        changed = False
        for suf in KO_STOP:
            if out.endswith(suf) and len(out) > len(suf) + 3:
                out = out[: -len(suf)].rstrip(" ,;·")
                changed = True
    return out


def fit_desc(s, limit=155):
    """검색 결과에 보이는 길이(한국어 약 155자)에 맞춰 자른다."""
    if not s or len(s) <= limit * 1.1:
        return s
    window = s[:limit]
    cut = max((window.rfind(x) for x in (". ", "다.", "요.", "!", "?")), default=-1)
    if cut >= int(limit * 0.55):
        return _tidy(window[: cut + 1])
    cut = max((window.rfind(x) for x in (", ", "·")), default=-1)
    if cut >= int(limit * 0.6):
        return _tidy(window[:cut])
    cut = window.rfind(" ")
    if cut >= int(limit * 0.6):
        return _tidy(window[:cut]) + "…"
    return _tidy(window) + "…"


HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ko" href="{canonical}">
{alts}
<link rel="alternate" hreflang="x-default" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="니하오유학">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="니하오유학 — 2027 중국 대학 입학요강">
<meta property="og:locale" content="ko_KR">
<meta property="og:locale:alternate" content="zh_CN">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_image}">
{ldjson}
<link rel="stylesheet" href="../style.css?v=20261212">
<script defer src="/assets/ga4.js"></script>
</head>
<body>

<header class="g-head">
  <div class="wrap g-head-in">
    <a class="brand" href="../" aria-label="니하오유학 홈">
      <span class="brand-mark" aria-hidden="true">你好</span>
      <span class="brand-text"><strong>니하오유학</strong><small>1999</small></span>
    </a>
    <nav class="g-crumb" aria-label="현재 위치">
      <a href="../">홈</a><i>›</i>
      <a href="./">입학요강</a><i>›</i>
      <strong>{crumb}</strong>
    </nav>
    <div class="lang" role="group" aria-label="언어 선택">
      <a class="lang-btn is-active" href="{self_url}" aria-current="true"><span class="lb lb-long">한국어</span><span class="lb lb-short">KR</span></a>
      <a class="lang-btn" href="{zh_url}" hreflang="zh-Hans" lang="zh-Hans"><span class="lb lb-zh">中文</span></a>
      <a class="lang-btn" href="{en_url}" hreflang="en" lang="en"><span class="lb lb-long">English</span><span class="lb lb-short">EN</span></a>
    </div>
    <a class="btn btn-navy btn-sm" href="../#consult">상담 신청</a>
  </div>
</header>

<main class="g-main-wrap">
"""

FOOT = """
</main>

<footer class="g-foot">
  <div class="wrap g-foot-in">
    <p>© 2026 니하오유학 · 1999 베이징 · 부산</p>
    <p>{note}</p>
    <p><a href="../">홈</a> · <a href="./">입학요강 전체</a> · <a href="../#deadlines">2027 마감일</a> · <a href="../#consult">상담 신청</a></p>
  </div>
  <div class="wrap g-foot-info">
    <div>
      <p class="g-foot-h">상담 연락처</p>
      <p>한국 010-3019-6990 · 010-5725-1840 · 010-5370-5801</p>
      <p>중국 +86 135-0100-8924 · +86 186-1408-1770 · +86 139-1888-2109</p>
      <p>카카오톡 97zhen · 위챗 parkhj1018 · 97zhen@hanmail.net</p>
    </div>
    <div>
      <p class="g-foot-h">오시는 길</p>
      <p>한국 부산 지사 — 부산시 남구 수영로 312 (21센츄리빌딩 603호)</p>
      <p>베이징 왕징 사무소 — 차오양구 푸퉁둥다지에 6하오위안, 팡헝국제센터 C타워</p>
      <p>상하이 푸동 지사 — 푸둥신구 진강로 299번지</p>
    </div>
    <div>
      <p class="g-foot-h">채널</p>
      <p><a href="https://cafe.daum.net/nihaoabroad" target="_blank" rel="noopener">다음 카페 · 니하오 유학</a></p>
      <p><a href="https://cafe.naver.com/nihaouhak01" target="_blank" rel="noopener">네이버 카페 · 니하오 유학원 1999</a></p>
      <p><a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">블로그 · 중국문화대통령</a></p>
      <p><a href="{site}" target="_blank" rel="noopener">nihaouhak.com</a></p>
    </div>
  </div>
  <div class="wrap g-foot-bottom">
    <p>합격을 보장하지 않습니다. 개인에 따라 결과는 다릅니다.</p>
  </div>
</footer>

</body>
</html>
"""


def esc(s):
    return html.escape(s, quote=False)


def render_inline(s):
    """**강조** 와 [텍스트](url) 정도만 허용."""
    s = esc(s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s


def render_body(items):
    out = []
    for it in items:
        kind, val = it[0], it[1]
        if kind == "p":
            out.append(f"<p>{render_inline(val)}</p>")
        elif kind == "list":
            out.append('<ul class="g-list">' + "".join(f"<li>{render_inline(x)}</li>" for x in val) + "</ul>")
        elif kind == "ol":
            out.append('<ol class="g-olist">' + "".join(f"<li>{render_inline(x)}</li>" for x in val) + "</ol>")
        elif kind == "table":
            head = "".join(f"<th>{render_inline(h)}</th>" for h in val["head"])
            rows = "".join("<tr>" + "".join(f"<td>{render_inline(c)}</td>" for c in r) + "</tr>" for r in val["rows"])
            out.append(f'<div class="g-tablewrap"><table class="g-tb"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif kind == "note":
            out.append(f'<p class="g-note">{render_inline(val)}</p>')
        else:
            raise ValueError("unknown body kind: " + kind)
    return "\n".join(out)


def iso_date(s):
    m = re.match(r"\s*(\d{4})\D+(\d{1,2})\D+(\d{1,2})", s or "")
    if not m:
        return None
    return "%s-%02d-%02d" % (m.group(1), int(m.group(2)), int(m.group(3)))


def page_ldjson(p, title, desc_text):
    url = f"{SITE}/guide/{p['slug']}.html"
    date = iso_date(p.get("checked")) or "2026-12-12"
    article = {
        "@type": "Article",
        "@id": url + "#article",
        "headline": p["h1"] + " " + p["sub_tail"] if p.get("sub_tail") else p["h1"],
        "description": desc_text,
        "inLanguage": "ko",
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "image": {"@type": "ImageObject", "url": OG_IMAGE, "width": 1200, "height": 630},
        "author": {"@type": "Organization", "@id": ORG_ID, "name": "니하오유학"},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": "니하오유학"},
        "datePublished": date,
        "dateModified": date,
        "isPartOf": {"@id": WEBSITE_ID},
        "about": {"@type": "Thing", "name": p.get("about", "중국 대학 입학요강")},
    }
    crumbs = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "입학요강", "item": SITE + "/guide/"},
            {"@type": "ListItem", "position": 3, "name": p["crumb"], "item": url},
        ],
    }
    return ld_block({"@context": "https://schema.org", "@graph": [article, crumbs, organization_node()]})


def build_page(p, all_pages):
    slug = p["slug"]
    url = f"{SITE}/guide/{slug}.html"
    title = p["title"]
    desc_text = fit_desc(p["desc"])
    alts = []
    if p.get("alt_zh"):
        alts.append(f'<link rel="alternate" hreflang="zh-Hans" href="{p["alt_zh"]}">')
    if p.get("alt_en"):
        alts.append(f'<link rel="alternate" hreflang="en" href="{p["alt_en"]}">')
    zh_url = p.get("alt_zh") or f"{SITE}/zh/guide/"
    en_url = p.get("alt_en") or f"{SITE}/en/guide/"

    facts = "".join(f"<dt>{esc(k)}</dt><dd>{render_inline(v)}</dd>" for k, v in p["facts"])
    tags = "".join(
        f'<li class="{"is-key" if i == 0 else ""}">{esc(t)}</li>' for i, t in enumerate(p["tags"])
    )
    secs = []
    for s in p["secs"]:
        secs.append(
            f'<section class="g-sec" id="{s.get("id", "")}">'
            f'<h2><em>{esc(s["label"])}</em>{esc(s["h"])}</h2>{render_body(s["body"])}</section>'
        )

    srcs = []
    for s in p["sources"]:
        srcs.append(
            f'<li><a href="{s["url"]}" target="_blank" rel="noopener">{esc(s["label"])} ↗</a>'
            f'<span>{esc(s["note"])}</span></li>'
        )

    more = []
    for q in all_pages:
        if q["slug"] == slug or q["group"] != p["group"]:
            continue
        more.append(f'<li><a href="{q["slug"]}.html" lang="ko">{esc(q["crumb"])}</a></li>')
    more.append('<li><a href="./" lang="ko">입학요강 전체 보기</a></li>')
    more_html = ('<nav class="g-more"><h2>같은 주제의 다른 입학요강</h2><ul>' + "".join(more) + "</ul></nav>")

    head = HEAD.format(
        title=esc(title),
        desc=esc(desc_text),
        canonical=url,
        alts="\n".join(alts),
        og_image=OG_IMAGE,
        ldjson=page_ldjson(p, title, desc_text),
        brand_home="니하오유학 홈",
        crumb=esc(p["crumb"]),
        self_url=f"{slug}.html",
        zh_url=zh_url,
        en_url=en_url,
    )

    hero = f"""<section class="g-hero">
  <div class="wrap">
    <p class="eyebrow">{esc(p["eyebrow"])}</p>
    <h1>{esc(p["h1"])}<span class="g-en">{esc(p["sub"])}</span></h1>
    <p class="g-lead">{render_inline(p["lead"])}</p>
    <ul class="g-tags">{tags}</ul>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">상담 신청</a>
      <a class="btn btn-line" href="#sources">출처와 자료</a>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="g-facts"><h2>핵심 요약</h2><dl>{facts}</dl></div>
  {''.join(secs)}
  <section class="g-src" id="sources"><h2>출처와 자료</h2><ul>{''.join(srcs)}</ul>
    <p class="g-checked">확인 {esc(p.get("checked", "2026. 12. 12"))} · 일정·금액은 학교 공식 발표로 바뀔 수 있습니다.</p></section>
  <section class="g-sec" id="consult-cta">
    <h2><em>CONSULT</em>지원 전에 확인할 것</h2>
    <p>요강의 숫자와 일정은 학교가 다시 공지하면 바뀝니다. 원서 접수 전에 지원 자격(성적·HSK·CSCA·나이)과 마감일을 다시 맞춰 보고, 서류 준비 기간까지 계산해 두는 편이 안전합니다. 니하오유학은 학교별 최신 공지 확인과 원서·서류 준비를 함께 진행합니다.</p>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">상담 신청</a>
      <a class="btn btn-line" href="tel:+821030196990">전화 상담 010-3019-6990</a>
    </div>
  </section>
  {more_html}
</div>
"""
    foot = FOOT.format(
        note="일정·금액은 학교 공식 발표로 바뀔 수 있습니다.",
        site=SITE + "/",
    )
    return head + hero + foot


def hub_ldjson(pages):
    url = SITE + "/guide/"
    items = {
        "@type": "ItemList",
        "name": "2027 중국 대학 입학요강 (한국어)",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/guide/{p['slug']}.html", "name": p["crumb"]}
            for i, p in enumerate(pages)
        ],
    }
    page = {
        "@type": "CollectionPage",
        "@id": url + "#page",
        "name": "2027 중국 대학 입학요강",
        "description": "중국 주요 대학 학부·석박사, 중국정부장학금, 의대, 어학연수, 조기유학 요강을 한국어로 정리했습니다.",
        "inLanguage": "ko",
        "url": url,
        "isPartOf": {"@id": WEBSITE_ID},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": "니하오유학"},
    }
    crumbs = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "입학요강", "item": url},
        ],
    }
    return ld_block({"@context": "https://schema.org", "@graph": [page, items, crumbs, organization_node()]})


def build_hub(pages):
    title = "2027 중국 대학 입학요강 — 대학·장학금·의대·어학연수 | 니하오유학"
    desc = ("2027학년도 중국 대학 입학요강을 한국어로 정리했습니다. 북경대·칭화대·복단대·상해교통대·절강대 "
            "학부와 석박사, 중국정부장학금(CSC) A·B류, 의대 MBBS, 어학연수, 베이징 조기유학 마감일과 자격을 한눈에 봅니다.")
    groups = []
    for g in GROUP_ORDER:
        items = [p for p in pages if p["group"] == g]
        if not items:
            continue
        links = "".join(
            f'<li><a href="{p["slug"]}.html"><strong>{esc(p["crumb"])}</strong><span>{esc(p["hub_desc"])}</span></a></li>'
            for p in items
        )
        groups.append(
            f'<section class="g-sec"><h2><em>{esc(g.upper())}</em>{esc(GROUPS[g]["label"])}</h2>'
            f'<ul class="g-hub">{links}</ul></section>'
        )
    head = HEAD.format(
        title=title,
        desc=desc,
        canonical=SITE + "/guide/",
        alts='<link rel="alternate" hreflang="zh-Hans" href="' + SITE + '/zh/guide/">\n'
             '<link rel="alternate" hreflang="en" href="' + SITE + '/en/guide/">',
        og_image=OG_IMAGE,
        ldjson=hub_ldjson(pages),
        brand_home="니하오유학 홈",
        crumb="2027 입학요강",
        self_url="./",
        zh_url=SITE + "/zh/guide/",
        en_url=SITE + "/en/guide/",
    )
    hero = f"""<section class="g-hero">
  <div class="wrap">
    <p class="eyebrow">2027 ADMISSIONS · 한국어</p>
    <h1>2027 중국 대학 입학요강<span class="g-en">Major Chinese universities · scholarships · medicine · language</span></h1>
    <p class="g-lead">학부·석박사부터 중국정부장학금, 의대 MBBS, 어학연수, 베이징 조기유학까지 12편으로 정리했습니다. 각 페이지에 2027 마감일, 지원 자격, 서류, 학비와 다음 카페 정리본 링크를 함께 두었습니다.</p>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">상담 신청</a>
      <a class="btn btn-line" href="../#deadlines">2027 마감일 표 보기</a>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="g-facts"><h2>이렇게 보시면 됩니다</h2><dl>
    <dt>대학별 요강</dt><dd>북경대(학부·석박사)·칭화대·복단대·상해교통대·절강대 — 마감일과 전형, 학비를 학교별로</dd>
    <dt>장학금</dt><dd>중국정부장학금 B류(고수평·대학 추천)와 A류(한국 국립국제교육원 추천)</dd>
    <dt>의학 계열</dt><dd>영어 MBBS 30개교 학비·CSCA·어학 요건 비교와 단독 의대 안내</dd>
    <dt>어학연수·조기유학</dt><dd>73개교 어학연수 마감과 베이징 중·고교 국제부 입학 안내</dd>
  </dl></div>
  {''.join(groups)}
  <section class="g-src" id="sources"><h2>자료 기준</h2>
    <ul>
      <li><a href="https://cafe.daum.net/nihaoabroad" target="_blank" rel="noopener">다음 카페 · 니하오 유학 ↗</a><span>학교별 요강을 정리해 발행하는 곳</span></li>
      <li>각 페이지 하단에 그 요강의 다음 카페 글과 학교 공식 페이지 주소를 함께 두었습니다.</li>
    </ul>
    <p class="g-checked">확인 2026. 12. 12 · 일정·금액은 학교 공식 발표로 바뀔 수 있습니다.</p></section>
  <section class="g-sec" id="consult-cta">
    <h2><em>CONSULT</em>어느 학교가 맞는지부터</h2>
    <p>성적·중국어 수준·예산에 따라 지원할 수 있는 학교와 전형이 달라집니다. 원서 접수 전에 지원 자격과 마감일, 서류 준비 기간을 함께 계산해 두는 편이 안전합니다. 니하오유학은 학교별 최신 공지 확인과 원서·서류 준비를 함께 진행합니다.</p>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">상담 신청</a>
      <a class="btn btn-line" href="tel:+821030196990">전화 상담 010-3019-6990</a>
    </div>
  </section>
</div>
"""
    foot = FOOT.format(note="일정·금액은 학교 공식 발표로 바뀔 수 있습니다.", site=SITE + "/")
    out = os.path.join(ROOT, "guide", "index.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(head + hero + foot)


def load_pages():
    pages = []
    here = os.path.dirname(os.path.abspath(__file__))
    mods = sorted(f[:-3] for f in os.listdir(here) if f.startswith("ko_content_") and f.endswith(".py"))
    if here not in sys.path:
        sys.path.insert(0, here)
    for mod in mods:
        m = importlib.import_module(mod)
        pages.extend(m.PAGES)
    pages.sort(key=lambda p: (GROUP_ORDER.index(p["group"]), p.get("order", 99)))
    return pages


def main():
    pages = load_pages()
    if "--check" in sys.argv:
        missing = []
        for p in pages:
            f = os.path.join(ROOT, "guide", p["slug"] + ".html")
            if not os.path.exists(f):
                missing.append(f)
        print("pages:", len(pages), "missing:", len(missing))
        for m in missing:
            print("  missing", m)
        return
    os.makedirs(os.path.join(ROOT, "guide"), exist_ok=True)
    for p in pages:
        out = os.path.join(ROOT, "guide", p["slug"] + ".html")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(build_page(p, pages))
    build_hub(pages)
    print(f"built {len(pages)} Korean pages + 1 hub (/guide/)")
    for p in pages:
        print(f"  {p['group']:11s} /guide/{p['slug']}.html")
    try:
        import make_sitemap
        ents, _ = make_sitemap.build()
        print(f"sitemap.xml updated: {len(ents)} URLs")
    except Exception as exc:
        print("sitemap build skipped:", exc)


if __name__ == "__main__":
    main()
