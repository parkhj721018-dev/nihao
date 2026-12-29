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
        "https://blog.naver.com/parkhj1018",
        "https://blog.naver.com/nihao_uhak",
        "https://blog.naver.com/nihaouhak01",
        "https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA",
        "https://clip.naver.com/@nihao_beijing",
        "https://www.tiktok.com/@nihaouhak",
        "https://pf.kakao.com/_xoEMkX",
        "https://king-all.tistory.com",
    ],
}
ORG_ID = SITE + "/#organization"
WEBSITE_ID = SITE + "/#website"

GROUPS = {
    "uni": {"label": "대학별 입학요강", "anchor": "courses"},
    "scholarship": {"label": "중국정부장학금(CSC)", "anchor": "scholarships"},
    "medical": {"label": "의학 계열", "anchor": "courses"},
    "course": {"label": "어학연수·조기유학", "anchor": "courses"},
    "info": {"label": "비용·준비 가이드", "anchor": "cost"},
}
GROUP_ORDER = ["uni", "scholarship", "medical", "course", "info"]


def ld_block(data):
    s = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + s.replace("</", "<\\/") + "</script>"


def organization_node():
    node = {"@type": "Organization", "@id": ORG_ID}
    node.update(ORG)
    return node


def website_node():
    return {
        "@type": "WebSite",
        "@id": WEBSITE_ID,
        "url": SITE + "/",
        "name": "니하오유학",
        "alternateName": ["你好留学", "Nihao Study Abroad"],
        "inLanguage": ["ko", "zh-Hans", "en"],
        "publisher": {"@id": ORG_ID},
    }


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
      <p>카카오톡 채널 <a href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener noreferrer">pf.kakao.com/_xoEMkX</a> · 위챗 parkhj1018 · 97zhen@hanmail.net</p>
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
    <p>중국 베이징 현지 법인: 北京思达递安教育咨询有限公司</p>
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
    return ld_block({"@context": "https://schema.org", "@graph": [website_node(), article, crumbs, organization_node()]})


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


def _a(href, text, cls=""):
    # 허브는 /guide/ 안에 있으므로 한국어 요강은 같은 폴더, zh/en 판은 ../ 로 올라간다
    if href.startswith("guide/"):
        href = href[len("guide/"):]
    elif href.startswith("zh/guide/") or href.startswith("en/guide/"):
        href = "../" + href
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{href}"{c}>{esc(text)}</a>'


def _tbl(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="g-tablewrap"><table class="g-tb"><thead><tr>{th}</tr></thead>'
            f"<tbody>{tr}</tbody></table></div>")


# ── 2027학년도 마감 캘린더 — 각 줄의 날짜·조건은 그 요강 페이지(또는 같은 내용의 zh/en 판)에 적힌 값
CAL = [
    ("2026. 12. 10", "복단대 석·박사 1차 마감", "guide/fudan.html", "복단대 2027 석·박사"),
    ("2026. 12. 18 13:30", "상해중학 국제부 1학년 1차 등록 마감", "guide/shsid-elementary-2027.html", "상해중학 국제부 초1"),
    ("2026. 12. 25", "베이징대 석·박사 중문 과정 마감", "guide/pku-grad.html", "베이징대 석·박사"),
    ("2026. 12. 25 20:00", "화동사범대 봄 중국어 연수 서류 마감", "guide/ecnu-language.html", "화동사범대 봄 어학연수"),
    ("2026. 12. 25", "남경대 봄 장기 중국어 연수 마감", "guide/nju-language-2027.html", "남경대 봄 어학연수"),
    ("2026. 12. 31", "절강대 CSC B류(고수평) 마감", "guide/zju.html", "절강대 2027 요강"),
    ("2027. 1. 10", "상하이대 봄 장기 중국어 연수 마감", "guide/shu-language.html", "상하이대 봄 어학연수"),
    ("2027. 1. 25", "베이징 회문중 봄(3월) 학기 마감", "guide/huiwen-intl.html", "베이징 회문중 국제부"),
    ("2027. 1. 25~2. 28", "중국정부장학금 B류(고수평) 학교별 마감", "guide/csc-high-level.html", "CSC B류(고수평)"),
    ("2027. 2. 5", "중국정부장학금 A류(한국 추천) 마감", "guide/csc-korea-type-a.html", "CSC A류(한국 추천)"),
    ("2027. 2. 19", "베이징대 학부 공통 마감", "guide/pku-undergrad.html", "베이징대 학부 4대 전형"),
    ("2027. 2. 26", "베이징대 의학부 학부 1차 마감", "guide/pku-med-undergrad.html", "베이징대 의학부 학부"),
    ("2027. 2. 26", "복단대 학부 1차 마감", "guide/fudan.html", "복단대 2027 요강"),
    ("2027. 2. 26", "복단대 의대 2027 MBBS 1차 마감", "guide/fudan-mbbs-2027.html", "복단대 의대 MBBS"),
    ("2027. 2. 28", "칭화대 학부 2차 마감", "guide/tsinghua.html", "칭화대 2027 요강"),
    ("2027. 2. 28", "절강대 학부·석·박사 마감", "guide/zju.html", "절강대 2027 요강"),
    ("2027. 3. 31", "베이징대 의학부 학부 2차 마감", "guide/pku-med-undergrad.html", "베이징대 의학부 학부"),
    ("2027. 3. 31", "상해교통대 의학원 학부 마감", "guide/shsmu-med-2027.html", "상해교통대 의학원 학부"),
    ("2027. 4. 15", "복단대 의대 2027 MBBS 2차 마감", "guide/fudan-mbbs-2027.html", "복단대 의대 MBBS"),
    ("2027. 5. 30", "쓰촨대 화시 MBBS 마지막 차수", "guide/scu-mbbs.html", "쓰촨대 화시 MBBS"),
    ("2027. 6. 6", "북경임업대 장학금(베이징시 정부·감지북림) 마감", "guide/bjfu-undergrad-2027.html", "북경임업대 학부"),
    ("2027. 6. 15", "북경임업대 학부 마감", "guide/bjfu-undergrad-2027.html", "북경임업대 학부"),
    ("2027. 6. 30", "시안교통대 의학부 MBBS·BDS (선착순)", "guide/xjtu-med-2027.html", "시안교통대 MBBS·BDS"),
    ("2027. 8. 25", "베이징 회문중 가을(9월) 학기 마감", "guide/huiwen-intl.html", "베이징 회문중 국제부"),
]

# ── 대학별 요강 표: (학교, 과정, 마감·핵심 조건, 링크, 언어)
UNIS = [
    ("베이징", [
        ("베이징대", "학부(본과) 4대 전형", "2027. 2. 19 · 입학시험·면필시·보야·미래지도자", "guide/pku-undergrad.html", "ko"),
        ("베이징대", "석사·박사", "중문 과정 2026. 12. 25 · HSK 6급+작문", "guide/pku-grad.html", "ko"),
        ("베이징대 의학부", "학부 — 임상 6년·구강 5년", "1차 2027. 2. 26 · HSK 5·6급 · CSCA 4과목", "guide/pku-med-undergrad.html", "ko"),
        ("칭화대", "학부·대학원", "학부 2차 2027. 2. 28 · 영어 수업 40개", "guide/tsinghua.html", "ko"),
        ("북경임업대", "학부(본과) — 39개 전공", "2027. 6. 15 · HSK 4급 · CSCA(임학원 화학) · 연 24,800위안", "guide/bjfu-undergrad-2027.html", "ko"),
        ("베이징사범대", "석사·박사", "중·영문 수업 · 학교 공지 기준", "zh/guide/bnu.html", "zh"),
        ("중국인민대", "석사(중문)", "2027 요강 · 83개 전공(박사 별도)", "zh/guide/ruc.html", "zh"),
        ("베이징항공항천대", "석사·박사", "2027 요강", "zh/guide/buaa.html", "zh"),
        ("대외경제무역대", "석사·박사", "중문 14·영문 16개 전공", "zh/guide/uibe-grad.html", "zh"),
        ("베이징대", "예과(어학·예비)", "2027 봄·가을 학기", "zh/guide/pku-prep.html", "zh"),
    ]),
    ("상하이", [
        ("복단대", "학부·석·박사·MBBS", "학부 1차 2027. 2. 26 · 석·박사 1차 12. 10", "guide/fudan.html", "ko"),
        ("복단대 의대", "임상의학(MBBS) 영어 6년", "1차 2027. 2. 26 · IELTS 6.5 · 연 75,000위안", "guide/fudan-mbbs-2027.html", "ko"),
        ("상해교통대", "학부·석·박사", "학부 3차 접수 · CSC 1차 12. 15", "guide/sjtu.html", "ko"),
        ("상해교통대 의학원", "학부 — 임상·구강 5년", "2027. 3. 31 · HSK 5급 200점 · CSCA 4과목", "guide/shsmu-med-2027.html", "ko"),
        ("화동사범대", "봄 중국어 연수", "2026. 12. 25 · 학기 12,000·16,000위안", "guide/ecnu-language.html", "ko"),
        ("상하이대", "봄 장기 중국어 연수", "2027. 1. 10 · 학기 10,300위안", "guide/shu-language.html", "ko"),
        ("상해중학 국제부", "초등 1학년(조기유학)", "1차 2026. 12. 18 · 학기 7만 위안", "guide/shsid-elementary-2027.html", "ko"),
        ("동제대", "학부(본과)", "중문 수업 · 27개 학원 69개 전공", "zh/guide/tongji-undergrad.html", "zh"),
        ("화동사범대", "학부(본과)", "67개 전공 · HSK 4·5급", "zh/guide/ecnu-undergrad.html", "zh"),
        ("상해재경대", "학부(본과)", "14개 전공 · 중·영문 수업", "zh/guide/sufe-undergrad.html", "zh"),
        ("상하이외대", "예과", "2027 봄·가을 · 학기 19,800위안", "zh/guide/sisu-prep.html", "zh"),
    ]),
    ("지방·기타", [
        ("절강대", "학부·석·박사", "2027. 2. 28 · CSC B 12. 31 · MBBS 6.8만 위안", "guide/zju.html", "ko"),
        ("남경대", "봄 장기 중국어 연수", "2026. 12. 25 · 학기 10,500위안", "guide/nju-language-2027.html", "ko"),
        ("쓰촨대 화시", "임상의학 MBBS(영어 6년)", "1차 2026. 12. 15 · 학비 연 45,000위안", "guide/scu-mbbs.html", "ko"),
        ("시안교통대", "의학부 MBBS·BDS(영어 6년)", "2027. 6. 30 선착순 · 6만·8만 위안", "guide/xjtu-med-2027.html", "ko"),
        ("남경대", "학부(본과)", "C9 · 중문 수업", "zh/guide/nju-undergrad.html", "zh"),
        ("하문대", "임상의학 MBBS", "영어 6년 · 연 38,000위안 · 자비 2027. 5. 31", "zh/guide/xmu-mbbs.html", "zh"),
        ("산둥대", "임상의학 MBBS", "영어 6년 · 2027. 5. 31", "zh/guide/sdu-mbbs.html", "zh"),
        ("남경의과대", "임상의학 MBBS", "영어 수업 · 신입생 전원 장학금", "zh/guide/njmu-mbbs.html", "zh"),
        ("중국약과대", "학부(본과)", "24개 전공 · 영문 4개", "zh/guide/cpu-undergrad.html", "zh"),
        ("하얼빈공업대", "학부(본과)", "중문 73 · 영문 다수", "zh/guide/hit-undergrad.html", "zh"),
    ]),
    ("조기유학", [
        ("칭화대부중 국제부(THIS)", "1~11학년", "수시 · 학비 19.3만~22.6만 위안", "guide/this.html", "ko"),
        ("베이징 회문중 국제부", "중·고등 유학생반", "봄 2027. 1. 25 · 고교 68,000위안(기숙 포함)", "guide/huiwen-intl.html", "ko"),
        ("상해중학 국제부", "초등 1학년", "1차 2026. 12. 18 · 학기 7만 위안", "guide/shsid-elementary-2027.html", "ko"),
        ("베이징 조기유학 종합", "초·중·고 안내", "북사대부중·십일학교·칭화부중·55중", "guide/early-study.html", "ko"),
        ("베이징 도향호학교(THISDL)", "국제학생", "연중 수시", "zh/guide/thisdl.html", "zh"),
        ("북사대부중 외국학생부", "중·고등", "학기 23,100위안", "zh/guide/bjsdfz-intl.html", "zh"),
        ("화동사대 2부속중 국제부", "6~11학년", "2026. 12. 18 마감", "zh/guide/ecnu2-intl-2027.html", "zh"),
    ]),
]

FAQS = [
    ("중국 유학은 언제부터 준비해야 하나요?",
     "9월 학기 기준으로 원서 접수는 대학별로 12월부터 6월까지 나뉘어 있습니다. 베이징대 석·박사 중문 과정은 2026년 12월 25일, 중국정부장학금 A류(한국 추천)는 2027년 2월 5일, B류(고수평)는 학교별로 1~3월입니다. 목표 대학 요강을 1년 전에 확인해 두는 편이 안전합니다."),
    ("중국 대학 입학에 HSK가 꼭 필요한가요?",
     "수업 언어에 따라 다릅니다. 중국어 수업은 HSK 4~6급을 요구하는 경우가 많고, 영어 수업은 IELTS·TOEFL로 지원합니다. 예를 들어 베이징대 의학부는 임상의학 HSK 5급·구강의학 6급, 상해교통대 의학원은 HSK 5급 200점 또는 6급 180점입니다. 쓰촨대 화시 MBBS처럼 영어로 수업하는 과정은 HSK를 요구하지 않습니다."),
    ("CSCA가 무엇인가요?",
     "중국 대학 학부에 지원하는 외국인을 위한 학업 평가 시험으로, 대학이 과목을 지정합니다. 베이징대 의학부는 중국어·수학·물리·화학 네 과목, 쓰촨대 화시 MBBS는 수학·물리·화학 세 과목(영어 시험지), 시안교통대 의학부는 수학·화학 두 과목입니다. 성적표가 서류에 들어가므로 시험일과 발표일을 마감일에서 거꾸로 계산해야 합니다."),
    ("중국정부장학금(CSC)은 어떻게 신청하나요?",
     "A류는 주재 중국 대사관이나 국립국제교육원 같은 파견부처의 추천을 받아 신청하고, B류(고수평)는 지망 대학에 직접 냅니다. A류는 2027년 2월 5일 마감으로 안내되어 있고, B류는 대학별로 1~3월에 나뉩니다. 두 경로는 CSCA 응시 과목도 다를 수 있어 따로 준비해야 합니다."),
    ("어학연수와 본과(학부)는 무엇이 다른가요?",
     "어학연수는 학위가 아닌 수료 과정이라 수료증이 나오고 HSK 성적이 따라오지 않습니다. 본과는 학위 과정으로 졸업하면 학사 학위를 받습니다. 어학연수 뒤에 본과로 진학하려면 그 대학의 본과 요강 조건을 새로 갖춰야 합니다."),
    ("3월 학기 어학연수는 언제 마감되나요?",
     "대부분 12월 하순에서 1월 사이에 닫힙니다. 화동사범대 봄 학기는 2026년 12월 25일 20시, 남경대 봄 학기는 2026년 12월 25일, 상하이대 봄 학기는 2027년 1월 10일입니다. 정원이 차면 그보다 먼저 마감되므로 12월 초에는 서류를 갖추는 편이 좋습니다."),
    ("중국 의대는 영어로 다닐 수 있나요?",
     "영어 수업 과정을 여는 대학이 있습니다. 쓰촨대 화시 임상의학(MBBS)과 시안교통대 의학부 MBBS·BDS는 6년 영어 수업이고, 각각 연 45,000위안과 60,000·80,000위안입니다. 반면 베이징대 의학부와 상해교통대 의학원의 외국인 학부는 중국어 수업만 열고 있습니다."),
    ("중국 의대 입학에 나이 제한이 있나요?",
     "대학마다 다릅니다. 베이징대 의학부는 만 18~25세, 쓰촨대 화시 MBBS는 만 18세 이상·원칙적으로 25세 미만, 시안교통대 의학부는 만 25세 미만입니다. 만 18세 미만이면 보호자 위임 서류를 요구하는 경우가 있습니다."),
    ("조기유학은 몇 학년부터 가능한가요?",
     "초등 1학년부터 받는 학교가 있습니다. 상해중학 국제부는 1학년 신입을 뽑고, 칭화대부중 국제부(THIS)는 1~11학년을 받습니다. 베이징 회문중 국제부는 중·고등 유학생반을 운영하며, 고등부는 HSK 4급 이상과 학년 학과시험이 필요합니다."),
    ("베이징·상하이 조기유학 비용은 얼마인가요?",
     "학교별 차이가 큽니다. 베이징 회문중 고등부는 연 68,000위안에 교내 기숙사가 포함되고, 칭화대부중 국제부(THIS)는 초등 193,000위안·중등 216,000위안·고등 226,000위안(2026-2027 기준)입니다. 상해중학 국제부는 초등 학기 7만 위안(연 14만 위안)이고 등록비 1,000위안은 별도입니다."),
    ("원서는 어디에 내나요?",
     "대학마다 자체 온라인 지원 시스템이 있습니다. 각 요강 페이지의 '출처와 자료'에 학교 공식 접수 페이지만 따로 표시해 두었고, 다음 카페 정리본에는 접수 과정이 한국어로 정리되어 있습니다."),
    ("서류는 무엇을 준비해야 하나요?",
     "공통으로 여권, 졸업·성적 증명(공증), 어학 성적(HSK·IELTS 등), 신체검사표가 들어갑니다. 의대는 재정 증명(베이징대 의학부 40만 위안, 상해교통대 의학원 10만 위안)이 더해지고, 신체검사표와 범죄경력 증명은 6개월 유효인 경우가 많습니다."),
    ("마감일이 지났는데 지원할 수 있나요?",
     "대학에 따라 추가 차수가 있습니다. 쓰촨대 화시 MBBS는 네 차례로 나뉘어 마지막이 2027년 5월 30일이고, 베이징대 의학부는 2차가 2027년 3월 31일까지입니다. 차수가 없으면 다음 학기 요강이 나올 때까지 기다려야 합니다."),
    ("중국 유학 비용은 어느 정도인가요?",
     "학비만 보면 어학연수는 학기 1만 위안 안팎(상하이대 10,300위안, 남경대 10,500위안, 화동사범대 12,000·16,000위안), 본과는 연 1만 5,000~4만 위안대, 의대는 연 29,000~80,000위안입니다. 기숙사·보험·생활비는 따로 들고, 기숙사는 하루 단위로 받는 학교도 있습니다."),
]

FAQ_SHORT = [
    ("중국 유학, 어디서부터 보면 되나요?",
     "이 페이지에서 네 갈래(어학연수·본과·석·박사·조기유학)로 나눠 보고, 마감 캘린더에서 날짜를 확인한 뒤 대학별 요강으로 들어가면 됩니다."),
]


def hub_ldjson(pages):
    url = SITE + "/guide/"
    items = {
        "@type": "ItemList",
        "name": "2027 중국 유학 입학요강·가이드 (한국어)",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/guide/{p['slug']}.html", "name": p["crumb"]}
            for i, p in enumerate(pages)
        ],
    }
    page = {
        "@type": "CollectionPage",
        "@id": url + "#page",
        "name": "중국 유학 총정리 — 2027 입학요강·마감일·장학금",
        "description": ("중국 유학을 어학연수·본과(학부)·석·박사·조기유학 네 갈래로 정리하고, "
                        "2027학년도 마감 캘린더와 대학별 입학요강, 중국정부장학금, 비용·서류를 한 페이지에 모았습니다."),
        "inLanguage": "ko",
        "url": url,
        "isPartOf": {"@id": WEBSITE_ID},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": "니하오유학"},
    }
    faq = {
        "@type": "FAQPage",
        "@id": url + "#faq",
        "inLanguage": "ko",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQS
        ],
    }
    crumbs = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "중국 유학 총정리", "item": url},
        ],
    }
    return ld_block({"@context": "https://schema.org", "@graph": [website_node(), page, items, faq, crumbs, organization_node()]})


def build_hub(pages):
    title = "중국 유학 총정리 — 2027 입학요강·마감일·장학금 | 니하오유학"
    desc = ("중국 유학을 어학연수·본과(학부)·석·박사·조기유학 네 갈래로 정리했습니다. 2027학년도 마감 캘린더, "
            "대학별 입학요강, 중국정부장학금(CSC) A·B류, 의대 MBBS, 3월 학기 어학연수, 베이징·상하이 조기유학을 한 페이지에서 확인하세요.")

    # 1) 네 갈래
    types_rows = [
        ["<b>어학연수</b>", "중국어를 먼저 배우려는 학생·직장인", "한 학기 16~18주",
         _a("guide/language.html", "중국 어학연수 73개교 정리") + " · " + _a("guide/ecnu-language.html", "화동사범대 봄")],
        ["<b>본과(학부)</b>", "고등학교 졸업 후 학사 과정", "4~6년",
         _a("guide/pku-undergrad.html", "베이징대 학부 4대 전형") + " · " + _a("guide/tsinghua.html", "칭화대")],
        ["<b>석사·박사</b>", "학사·석사 졸업 후 대학원", "2~4년",
         _a("guide/pku-grad.html", "베이징대 석·박사") + " · " + _a("guide/fudan.html", "복단대")],
        ["<b>조기유학</b>", "초·중·고 과정을 중국에서", "학년 단위",
         _a("guide/early-study.html", "베이징 조기유학") + " · " + _a("guide/this.html", "칭화대부중 국제부")],
    ]

    # 2) 마감 캘린더
    cal_rows = [[d, t, _a(href, label)] for d, t, href, label in CAL]

    # 3) 대학별 표
    uni_html = []
    for group, rows in UNIS:
        body = []
        for name, prog, cond, href, lang in rows:
            link = _a(href, name + (" (중국어·영어판)" if lang == "zh" else ""))
            body.append([link, prog, cond])
        uni_html.append(
            f'<h3 class="g-sub-h">{esc(group)}</h3>' + _tbl(["학교", "과정", "마감·핵심 조건"], body)
        )

    # 4) 장학금 네 갈래
    sch_rows = [
        ["<b>중국정부장학금 A류</b>", "주재 중국 대사관·국립국제교육원 등 파견부처 추천", "2027. 2. 5",
         _a("guide/csc-korea-type-a.html", "CSC A류(한국 추천)")],
        ["<b>중국정부장학금 B류(고수평)</b>", "지망 대학에 직접 신청", "학교별 1~3월",
         _a("guide/csc-high-level.html", "CSC B류(고수평)")],
        ["<b>성·시 정부 장학금</b>", "지방정부가 대학을 통해 지급", "학교별 공지",
         _a("zh/guide/zju-zhejiang-scholarship-2027.html", "저장성 정부장학금") + " · " +
         _a("zh/guide/shanghai-sgs-2027.html", "상하이시 정부장학금")],
        ["<b>대학 자체·국제중문교사 장학금</b>", "대학이 자체 재원으로 지급, 국제중문교사 장학금은 별도", "학교별 공지",
         _a("zh/guide/scholarships-local.html", "지방·대학·국제중문교사 장학금")],
    ]

    # 5) FAQ
    faq_html = "".join(f"<dt>{esc(q)}</dt><dd>{esc(a)}</dd>" for q, a in FAQS + FAQ_SHORT)

    head = HEAD.format(
        title=title,
        desc=desc,
        canonical=SITE + "/guide/",
        alts='<link rel="alternate" hreflang="zh-Hans" href="' + SITE + '/zh/guide/">\n'
             '<link rel="alternate" hreflang="en" href="' + SITE + '/en/guide/">',
        og_image=OG_IMAGE,
        ldjson=hub_ldjson(pages),
        brand_home="니하오유학 홈",
        crumb="중국 유학 총정리",
        self_url="./",
        zh_url=SITE + "/zh/guide/",
        en_url=SITE + "/en/guide/",
    )

    hero = f"""<section class="g-hero">
  <div class="wrap">
    <p class="eyebrow">2027 CHINA STUDY · 한국어 총정리</p>
    <h1>중국 유학 총정리<span class="g-en">2027학년도 입학요강 · 마감일 · 장학금 · 대학별 요강</span></h1>
    <p class="g-lead">중국 유학을 어학연수·본과(학부)·석·박사·조기유학 네 갈래로 나눠 정리했습니다. 2027학년도 마감 캘린더에서 날짜를 확인하고, 대학별 입학요강에서 자격·서류·학비를 보고, 장학금 네 갈래와 비용·서류 체크리스트까지 이 한 페이지에서 이어집니다.</p>
    <ul class="g-tags"><li class="is-key">입학요강·가이드 {len(pages)}편</li><li>마감 캘린더 {len(CAL)}줄</li><li>자주 묻는 질문 {len(FAQS)}문항</li></ul>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">상담 신청</a>
      <a class="btn btn-line" href="#calendar">2027 마감 캘린더</a>
      <a class="btn btn-line" href="#universities">대학별 입학요강</a>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="g-facts"><h2>이 페이지에서 보는 순서</h2><dl>
    <dt>① 네 갈래</dt><dd>어학연수 / 본과(학부) / 석·박사 / 조기유학 — 내 상황이 어디에 해당하는지부터</dd>
    <dt>② 마감 캘린더</dt><dd>2027학년도 주요 마감일을 날짜 순으로. 12월 25일과 2월 말에 큰 문이 몰려 있습니다</dd>
    <dt>③ 대학별 요강</dt><dd>베이징·상하이·지방·조기유학으로 나눈 표에서 학교를 골라 상세 요강으로</dd>
    <dt>④ 장학금·비용</dt><dd>중국정부장학금 A·B류와 성·시 장학금, 학비·기숙사·보험 계산</dd>
  </dl></div>

  <section class="g-sec" id="types"><h2><em>TYPES</em>중국 유학 네 갈래</h2>
    <p>중국 유학은 크게 네 갈래입니다. 같은 대학이라도 갈래에 따라 요강·마감일·학비가 완전히 다르므로, 먼저 어디에 해당하는지 정하는 것이 출발점입니다.</p>
    {_tbl(["갈래", "누가 가나", "기간", "요강"], types_rows)}
    <p class="g-note">어학연수는 학위가 아닌 수료 과정입니다. 본과·대학원으로 이어가려면 그 대학의 학위 과정 요강 조건을 따로 갖춰야 합니다.</p>
  </section>

  <section class="g-sec" id="calendar"><h2><em>CALENDAR</em>2027학년도 마감 캘린더</h2>
    <p>각 줄의 날짜는 해당 요강 페이지에 적힌 마감일입니다. 날짜가 이른 순서로 놓았으니, 지금 준비 중인 과정의 줄부터 확인하세요.</p>
    {_tbl(["마감", "무엇이 닫히나", "요강"], cal_rows)}
    <p class="g-note">마감일은 학교가 다시 공지하면 바뀝니다. 원서 접수 전에 그 요강 페이지에서 날짜를 한 번 더 확인하세요.</p>
  </section>

  <section class="g-sec" id="universities"><h2><em>UNIVERSITIES</em>대학별 입학요강</h2>
    <p>한국어로 전문을 정리한 요강과, 중국어·영어판만 있는 요강을 함께 두었습니다. 표에서 학교를 고르면 자격·서류·학비·일정이 나옵니다.</p>
    {''.join(uni_html)}
  </section>

  <section class="g-sec" id="scholarships"><h2><em>SCHOLARSHIPS</em>장학금 네 갈래</h2>
    <p>중국 유학 장학금은 주는 곳에 따라 네 갈래로 나뉩니다. 같은 학생이라도 어느 갈래로 신청하느냐에 따라 마감일과 준비 서류가 달라집니다.</p>
    {_tbl(["갈래", "어디로 내나", "마감", "요강"], sch_rows)}
    <p class="g-note">장학금은 학비·기숙사·생활비를 면제하지만 접수료나 보험까지 없애지는 않는 경우가 많습니다. 합격 뒤 등록금과 생활비를 함께 계산해 두세요.</p>
  </section>

  <section class="g-sec" id="cost"><h2><em>COST</em>비용·비자·서류 체크리스트</h2>
    <h3 class="g-sub-h">비용·준비 총정리</h3>
    <ul class="g-list">
      <li><a href="china-study-cost-2027.html"><b>중국유학 비용 2027 총정리</b></a> — 어학연수부터 석·박사, 의대 MBBS까지 학비·기숙사·생활비와 1년 총비용 계산</li>
      <li><a href="china-study-prep-2027.html"><b>중국유학 준비 순서 2027</b></a> — 고교 2학년부터 출국까지 7단계 (HSK·CSCA·서류 10종·장학금·X1 비자)</li>
    </ul>
    <h3 class="g-sub-h">학비와 생활비</h3>
    <ul class="g-list">
      <li><b>어학연수</b> — 학기 10,000~16,000위안(상하이대 10,300, 남경대 10,500, 화동사범대 12,000·16,000). 교재와 기숙사 별도.</li>
      <li><b>본과(학부)</b> — 연 15,000~40,000위안대. 전공과 학교에 따라 다르고, 같은 학교에서도 이과·예체능이 더 비쌉니다.</li>
      <li><b>의대</b> — 상해교통대 의학원 29,000, 베이징대 의학부 45,000, 쓰촨대 화시 MBBS 45,000, 시안교통대 MBBS 60,000·BDS 80,000위안.</li>
      <li><b>기숙사</b> — 하루 단위로 받는 학교(쓰촨대 화시 2인실 1일 42위안)와 학기 단위로 받는 학교가 있습니다. 교내 침대는 한정되어 있어 예약이 필요합니다.</li>
      <li><b>보험</b> — 유학생 종합보험 가입이 등록 조건입니다(베이징대 의학부 연 800위안, 상하이대 학기 400위안).</li>
    </ul>
    <h3 class="g-sub-h">비자</h3>
    <ul class="g-list">
      <li>학기 단위 어학연수는 <b>X2</b>, 1년 이상 학위·장기 과정은 <b>X1</b> 비자로 들어갑니다.</li>
      <li>합격 통지서와 JW202(또는 JW201) 서류를 받아 본국 중국 대사관·영사관에서 신청합니다.</li>
      <li>입국 후 30일 안에 체류허가를 신청하고, 그때 <b>외국인 신체검사표 원본</b>이 필요합니다. 검사 결과는 6개월만 유효합니다.</li>
    </ul>
    <h3 class="g-sub-h">서류</h3>
    <ul class="g-list">
      <li>여권(유효기간 확인) · 증명사진</li>
      <li>졸업증명서·성적증명서 — <b>공증본</b> 또는 학교 직인본, 졸업 예정자는 예졸업증명</li>
      <li>어학 성적 — HSK(중국어 수업) 또는 IELTS·TOEFL(영어 수업)</li>
      <li>CSCA 성적 — 학부 지원 시 대학이 지정한 과목</li>
      <li>재정 증명 — 베이징대 의학부 40만 위안, 상해교통대 의학원 10만 위안, 쓰촨대 5,000달러 권장</li>
      <li>신체검사표·범죄경력 증명 — 대개 6개월 이내 발급분</li>
      <li>추천서·자기소개서·학습계획 — 대학원과 일부 학부에서 요구</li>
    </ul>
    <p class="g-note">서류는 스캐너로 만든 컬러 스캔본을 올리는 것이 원칙입니다. 휴대폰 사진은 반려되는 경우가 있습니다.</p>
  </section>

  <section class="g-sec" id="faq"><h2><em>FAQ</em>자주 묻는 질문</h2>
    <div class="g-facts g-faq"><h2>질문과 답</h2><dl>{faq_html}</dl></div>
  </section>

  <section class="g-src" id="sources"><h2>자료 기준</h2>
    <ul>
      <li><a href="https://cafe.daum.net/nihaoabroad" target="_blank" rel="noopener">다음 카페 · 니하오 유학 ↗</a><span>학교별 요강을 원문으로 정리해 발행하는 곳</span></li>
      <li>각 요강 페이지 하단에 그 요강의 다음 카페 정리본과 학교 공식 페이지 주소를 함께 두었습니다.</li>
    </ul>
    <p class="g-checked">확인 2026. 12. 17 · 일정·금액은 학교 공식 발표로 바뀔 수 있습니다.</p></section>

  <section class="g-sec" id="consult-cta">
    <h2><em>CONSULT</em>어느 갈래·어느 학교가 맞는지부터</h2>
    <p>성적과 중국어 수준, 예산, 목표 시기에 따라 지원할 수 있는 학교와 전형이 달라집니다. 원서 접수 전에 지원 자격과 마감일, 서류 준비 기간을 함께 계산해 두는 편이 안전합니다. 니하오유학은 학교별 최신 공지 확인과 원서·서류 준비를 함께 진행합니다.</p>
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
