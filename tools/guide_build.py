#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""니하오유학 홈페이지 — 중국어·영어 요강 상세 페이지 생성기

사용법:
    python3 tools/guide_build.py            # zh/guide/*.html, en/guide/*.html 생성
    python3 tools/guide_build.py --check    # 링크 점검만

콘텐츠는 tools/guide_content_*.py 의 PAGES 목록에서 온다.
각 페이지는 중국어·영어 두 벌을 함께 갖는다.
"""
import os
import re
import sys
import html
import json
import importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nihaouhak.com"
# 2026-12-27: 중국 베이징 현지 법인(영업집조 원문) — 푸터 맨 아래에 표기
LEGAL_LINE = {
    "zh": "北京当地注册法人: 北京思达递安教育咨询有限公司",
    "en": "Beijing Registered Entity: 北京思达递安教育咨询有限公司",
}

OG_IMAGE = SITE + "/assets/og-default.jpg"
LOGO_IMAGE = SITE + "/assets/logo-512.png"

# 검색엔진·구조화 데이터에 쓰는 회사 정보(홈페이지 하단·상담 안내와 같은 값)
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

def ld_block(data):
    """ld+json 스크립트 한 덩이. 본문에 </script>가 섞이지 않게 이스케이프."""
    s = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + s.replace("</", "<\\/") + "</script>"

def organization_node():
    node = {"@type": "Organization", "@id": ORG_ID}
    node.update(ORG)
    return node

def _tidy(out):
    """잘린 끝이 어색하지 않도록 꼬리 조사·접속사·구두점을 턴다."""
    out = out.rstrip(" ,，;；、·")
    EN_STOP = {"and", "with", "for", "of", "to", "in", "on", "at", "the", "a", "an",
               "by", "from", "plus", "or", "its", "as", "that", "than", "over", "under"}
    ZH_STOP = ("及", "与", "和", "以及", "或")
    changed = True
    while changed:
        changed = False
        words = out.rsplit(" ", 1)
        if len(words) == 2 and words[1].lower().strip(".,") in EN_STOP:
            out = words[0].rstrip(" ,，;；、·")
            changed = True
        for suf in ZH_STOP:
            if out.endswith(suf):
                out = out[: -len(suf)].rstrip(" ,，;；、·")
                changed = True
    return out


def fit_desc(s, limit):
    """검색 결과에 보이는 길이(중국어 100자·영어 158자)에 맞춰 자른다.

    - 조금 넘치는 길이(limit의 1.1배까지)는 그대로 둔다. 검색엔진이 자연스럽게 줄여 보여 준다.
    - 많이 넘치면 문장 끝 → 절(쉼표) 경계 순서로 자르고, 그도 안 되면 단어 경계에서 끊는다.
    """
    if not s or len(s) <= limit * 1.1:
        return s
    window = s[:limit]
    # 1) 문장 끝
    cut = max((window.rfind(x) for x in (". ", "。", "！", "!", "？", "?")), default=-1)
    if cut >= int(limit * 0.55):
        return _tidy(window[: cut + 1])
    # 2) 절 경계(쉼표): 구두점은 지우고 끝낸다
    cut = max((window.rfind(x) for x in (", ", "，", "；", "; ", "、")), default=-1)
    if cut >= int(limit * 0.6):
        return _tidy(window[:cut])
    # 3) 단어 경계 — 문장·절을 못 맞춘 경우엔 줄임표("…")로 잘렸음을 표시
    cut = window.rfind(" ")
    if cut >= int(limit * 0.6):
        return _tidy(window[:cut]) + "…"
    return _tidy(window) + "…"

CATS = {
    "grad": {"zh": "研究生课程", "en": "Graduate programs"},
    "undergrad": {"zh": "本科课程", "en": "Undergraduate programs"},
    "scholarship": {"zh": "奖学金", "en": "Scholarships"},
    "course": {"zh": "课程", "en": "Programs"},
}

L10N = {
    "zh": {
        "lang": "zh-Hans",
        "home": "首页",
        "admissions": "招生简章",
        "consult": "预约咨询",
        "consult_head": "预约咨询",
        "korean": "韩语原版",
        "cta_more": "查看其他简章",
        "facts_head": "关键信息",
        "src_head": "简章来源与学校官网",
        "src_korean": "韩语原版简章（社区）",
        "src_official": "学校官方页面",
        "more_head": "其他 2027 招生简章",
        "checked": "核对日期",
        "foot_note": "资料核对后如有变动，以学校官方公告为准。",
        "call": "咨询",
        "suffix": " | 你好留学",
    },
    "en": {
        "lang": "en",
        "home": "Home",
        "admissions": "Admissions",
        "consult": "Book a consultation",
        "consult_head": "Consult",
        "korean": "Korean original",
        "cta_more": "See other guides",
        "facts_head": "Key facts",
        "src_head": "Sources & official pages",
        "src_korean": "Original guide on our community (Korean)",
        "src_official": "Official university page",
        "more_head": "Other 2027 guides",
        "checked": "Checked",
        "foot_note": "Dates and terms can change; the university announcement is final.",
        "call": "Consult",
        "suffix": " | Nihao Study Abroad",
    },
}

HEAD = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">
{alt_ko_line}
<link rel="alternate" hreflang="zh-Hans" href="{alt_zh}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_zh}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="니하오유학">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_image_alt}">
<meta property="og:locale" content="{og}">
<meta property="og:locale:alternate" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_image}">
{ldjson}
<link rel="stylesheet" href="../../style.css">
<script defer src="/assets/ga4.js"></script>
</head>
<body>

<header class="g-head">
  <div class="wrap g-head-in">
    <a class="brand" href="../" aria-label="{brand_home}">
      <span class="brand-mark" aria-hidden="true">{brand_mark}</span>
      <span class="brand-text"><strong>{brand_name}</strong><small>1999</small></span>
    </a>
    <nav class="g-crumb" aria-label="breadcrumb">
      <a href="../">{home}</a><i>›</i>
      <a href="../#{cat_anchor}">{cat}</a><i>›</i>
      <strong>{crumb}</strong>
    </nav>
    <div class="lang" role="group" aria-label="Language">
      <a class="lang-btn" href="{ko_url}" target="_blank" rel="noopener" hreflang="ko" lang="ko"><span class="lb lb-long">한국어</span><span class="lb lb-short">KR</span></a>
      <a class="lang-btn{zh_on}" href="{zh_url}"{zh_cur}><span class="lb lb-zh">中文</span></a>
      <a class="lang-btn{en_on}" href="{en_url}"{en_cur}><span class="lb lb-long">English</span><span class="lb lb-short">EN</span></a>
    </div>
    <a class="btn btn-navy btn-sm" href="../#consult">{consult_head}</a>
  </div>
</header>

<main class="g-main-wrap">
"""

FOOT = """
</main>

<footer class="g-foot">
  <div class="wrap g-foot-in">
    <p>© 2026 {brand_name} · 1999 {city}</p>
    <p>{note}</p>
    <p><a href="../">{home}</a> · <a href="../#consult">{consult}</a> · <a href="../#deadlines">{admissions}</a></p>
  </div>
  <div class="wrap g-foot-bottom">
    <p>{legal}</p>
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
    # 같은 사이트 안의 상대 링크(예: sdnu-csc-2027.html)도 허용
    s = re.sub(r"\[([^\]]+)\]\(([A-Za-z0-9._/-]+\.html)\)", r'<a href="\2">\1</a>', s)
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
    """'2026. 12. 03' → '2026-12-03'. 없으면 None."""
    m = re.match(r"\s*(\d{4})\D+(\d{1,2})\D+(\d{1,2})", s or "")
    if not m:
        return None
    return "%s-%02d-%02d" % (m.group(1), int(m.group(2)), int(m.group(3)))

def guide_ldjson(p, lang, title, desc_text, cat):
    slug = p["slug"]
    url = f"{SITE}/{lang}/guide/{slug}.html"
    lang_name = "zh-Hans" if lang == "zh" else "en"
    brand = "你好留学" if lang == "zh" else "Nihao Study Abroad"
    home = f"{SITE}/{lang}/"
    hub = f"{SITE}/{lang}/guide/"
    date = iso_date(p.get("checked"))
    org = {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": brand,
        "url": home,
        "logo": {"@type": "ImageObject", "url": LOGO_IMAGE, "width": 512, "height": 512},
    }
    website = {
        "@type": "WebSite",
        "@id": WEBSITE_ID,
        "url": SITE + "/",
        "name": "니하오유학",
        "alternateName": ["你好留学", "Nihao Study Abroad"],
        "inLanguage": ["ko", "zh-Hans", "en"],
        "publisher": {"@id": ORG_ID},
    }
    article = {
        "@type": "Article",
        "@id": url + "#article",
        "headline": p[f"title_{lang}"][:110],
        "description": desc_text,
        "inLanguage": lang_name,
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "image": {"@type": "ImageObject", "url": OG_IMAGE, "width": 1200, "height": 630},
        "author": org,
        "publisher": org,
        "isPartOf": {"@id": WEBSITE_ID},
    }
    if date:
        article["datePublished"] = date
        article["dateModified"] = date
    crumbs = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L10N[lang]["home"], "item": home},
            {"@type": "ListItem", "position": 2, "name": CATS[p["cat"]][lang], "item": hub},
            {"@type": "ListItem", "position": 3, "name": p[f"crumb_{lang}"], "item": url},
        ],
    }
    return ld_block({"@context": "https://schema.org", "@graph": [website, article, crumbs]})

def ko_map():
    """한국어판(/guide/*.html)이 있는 zh·en slug 를 찾아 사이트 한국어 URL 로 잇는다.

    zh/en 페이지의 hreflang="ko" 는 예전에 다음 카페 글을 가리켰다(구글에 "한국어판은
    다른 사이트에 있다"고 선언한 셈). 이제 한국어판이 홈페이지에 있으면 그 URL 을,
    없으면 hreflang="ko" 줄 자체를 넣지 않는다.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    mapping = {}  # zh/en slug → /guide/{ko_slug}.html
    for f in sorted(os.listdir(here)):
        if not (f.startswith("ko_content_") and f.endswith(".py")):
            continue
        m = importlib.import_module(f[:-3])
        for p in getattr(m, "PAGES", []):
            ko_url = f"{SITE}/guide/{p['slug']}.html"
            # slug 이름이 같은 zh/en 페이지(예: early-study)도 같은 요강으로 본다
            mapping.setdefault(p["slug"], ko_url)
            for key in ("alt_zh", "alt_en"):
                u = p.get(key)
                if not u:
                    continue
                slug = u.rsplit("/", 1)[-1].replace(".html", "")
                mapping.setdefault(slug, ko_url)
    return mapping


def build_page(p, lang, all_pages, komap=None):
    L = L10N[lang]
    other = "en" if lang == "zh" else "zh"
    slug = p["slug"]
    zh_url = f"guide/{slug}.html" if lang == "zh" else f"../zh/guide/{slug}.html"
    en_url = f"guide/{slug}.html" if lang == "en" else f"../en/guide/{slug}.html"
    # 같은 언어 안에서의 상대경로
    if lang == "zh":
        zh_url = f"{slug}.html"
        en_url = f"../../en/guide/{slug}.html"
    else:
        en_url = f"{slug}.html"
        zh_url = f"../../zh/guide/{slug}.html"

    title = p[f"title_{lang}"] + L["suffix"]
    desc_text = fit_desc(p[f"desc_{lang}"], 100 if lang == "zh" else 158)
    crumb = p[f"crumb_{lang}"]
    brand_home = L["home"]
    cat = CATS[p["cat"]][lang]
    cat_anchor = {"grad": "deadlines", "undergrad": "courses", "scholarship": "scholarships", "course": "courses"}[p["cat"]]

    facts = "".join(f"<dt>{esc(k)}</dt><dd>{render_inline(v)}</dd>" for k, v in p[f"facts_{lang}"])
    tags = "".join(
        f'<li class="{"is-key" if i == 0 else ""}">{esc(t)}</li>' for i, t in enumerate(p[f"tags_{lang}"])
    )

    secs = []
    for s in p[f"secs_{lang}"]:
        secs.append(
            f'<section class="g-sec" id="{s.get("id", "")}">'
            f'<h2><em>{esc(s["label"])}</em>{esc(s["h"])}</h2>{render_body(s["body"])}</section>'
        )

    srcs = []
    for s in p["sources"]:
        label = s.get(f"note_{lang}") or (L["src_korean"] if s.get("kind") == "cafe" else L["src_official"])
        srcs.append(f'<li><a href="{s["url"]}" target="_blank" rel="noopener">{esc(s[f"label_{lang}"])} ↗</a>'
                    f"<span>{esc(label)}</span></li>")
    checked = p.get("checked", "2026. 12. 03")

    more = []
    for q in all_pages:
        if q["slug"] == slug:
            continue
        if q["cat"] != p["cat"]:
            continue
        more.append(f'<li><a href="{q["slug"]}.html">{esc(q[f"crumb_{lang}"])}</a></li>')
    more_html = ""
    if more:
        more_html = f'<nav class="g-more"><h2>{L["more_head"]}</h2><ul>' + "".join(more) + "</ul></nav>"

    ko_site = (komap or {}).get(slug)
    alt_ko_line = f'<link rel="alternate" hreflang="ko" href="{ko_site}">' if ko_site else ""
    ko_link = ko_site or p["ko_url"]

    head = HEAD.format(
        lang=L["lang"],
        title=esc(title),
        desc=esc(desc_text),
        canonical=f"{SITE}/{lang}/guide/{slug}.html",
        alt_ko_line=alt_ko_line,
        alt_zh=f"{SITE}/zh/guide/{slug}.html",
        alt_en=f"{SITE}/en/guide/{slug}.html",
        og="zh_CN" if lang == "zh" else "en_US",
        og_alt="en_US" if lang == "zh" else "zh_CN",
        og_image=OG_IMAGE,
        ldjson=guide_ldjson(p, lang, title, desc_text, cat),
        brand_home=esc(brand_home),
        brand_mark="你好",
        brand_name="你好留学" if lang == "zh" else "Nihao Study Abroad",
        og_image_alt=("你好留学 — 中国大学招生简章" if lang == "zh"
                      else "Nihao Study Abroad — Chinese university admissions"),
        home=L["home"],
        cat_anchor=cat_anchor,
        cat=esc(cat),
        crumb=esc(crumb),
        ko_url=ko_link,
        zh_url=zh_url,
        en_url=en_url,
        zh_on=" is-active" if lang == "zh" else "",
        en_on=" is-active" if lang == "en" else "",
        zh_cur=' aria-current="true"' if lang == "zh" else "",
        en_cur=' aria-current="true"' if lang == "en" else "",
        consult=L["consult"],
        consult_head=L["consult_head"],
    )

    hero = f"""<section class="g-hero">
  <div class="wrap">
    <p class="eyebrow">{esc(p[f"eyebrow_{lang}"])}</p>
    <h1>{esc(p[f"h1_{lang}"])}<span class="g-en">{esc(p[f"sub_{lang}"])}</span></h1>
    <p class="g-lead">{render_inline(p[f"lead_{lang}"])}</p>
    <ul class="g-tags">{tags}</ul>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">{L["consult"]}</a>
      <a class="btn btn-line" href="#sources">{esc(L["src_head"])}</a>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="g-facts"><h2>{esc(L["facts_head"])}</h2><dl>{facts}</dl></div>
  {''.join(secs)}
  <section class="g-src" id="sources"><h2>{esc(L["src_head"])}</h2><ul>{''.join(srcs)}</ul>
    <p class="g-checked">{esc(L["checked"])} {esc(checked)} · {esc(L["foot_note"])}</p></section>
  {more_html}
</div>
"""

    foot = FOOT.format(
        brand_name="你好留学" if lang == "zh" else "Nihao Study Abroad",
        city="北京" if lang == "zh" else "Beijing",
        note=esc(L["foot_note"]),
        home=L["home"],
        consult=L["consult"],
        admissions=L["admissions"],
        legal=LEGAL_LINE[lang],
    )
    return head + hero + foot


def hub_ldjson(lang, title, lead):
    """허브(요강 목록) 페이지: CollectionPage + BreadcrumbList."""
    url = f"{SITE}/{lang}/guide/"
    home = f"{SITE}/{lang}/"
    brand = "你好留学" if lang == "zh" else "Nihao Study Abroad"
    page = {
        "@type": "CollectionPage",
        "@id": url + "#page",
        "name": title,
        "description": lead,
        "inLanguage": "zh-Hans" if lang == "zh" else "en",
        "url": url,
        "isPartOf": {"@id": WEBSITE_ID},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": brand, "url": home},
    }
    crumbs = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L10N[lang]["home"], "item": home},
            {"@type": "ListItem", "position": 2, "name": title, "item": url},
        ],
    }
    return ld_block({"@context": "https://schema.org", "@graph": [page, crumbs]})

def build_hub(pages, lang):
    L = L10N[lang]
    groups = []
    order = ["grad", "undergrad", "scholarship", "course"]
    for cat in order:
        items = [p for p in pages if p["cat"] == cat]
        if not items:
            continue
        links = "".join(
            f'<li><a href="{p["slug"]}.html"><strong>{esc(p[f"crumb_{lang}"])}</strong>'
            f'<span>{esc(p[f"sub_{lang}"].split(chr(183))[0].strip() if lang == "zh" else p[f"sub_{lang}"])}</span></a></li>'
            for p in items
        )
        groups.append(
            f'<section class="g-sec"><h2><em>{esc(CATS[cat][lang])}</em>{esc(CATS[cat][lang])}</h2>'
            f'<ul class="g-hub">{links}</ul></section>'
        )
    title = "2027 招生简章" if lang == "zh" else "2027 admissions guides"
    lead = (
        "按大学、奖学金与课程整理。每页包含日程、申请资格、材料、学费与奖学金，并附韩语原版与学校官网链接。"
        if lang == "zh" else
        "Organised by university, scholarship and course. Each page carries dates, eligibility, documents, tuition and scholarships, with links to the Korean original and the university's own site."
    )
    head = HEAD.format(
        lang=L["lang"], title=title + L["suffix"], desc=lead,
        canonical=f"{SITE}/{lang}/guide/",
        alt_ko_line=f'<link rel="alternate" hreflang="ko" href="{SITE}/guide/">',
        alt_zh=f"{SITE}/zh/guide/", alt_en=f"{SITE}/en/guide/", og="zh_CN" if lang == "zh" else "en_US",
        og_alt="en_US" if lang == "zh" else "zh_CN",
        og_image=OG_IMAGE,
        ldjson=hub_ldjson(lang, title, lead),
        brand_home=L["home"], brand_mark="你好",
        brand_name="你好留学" if lang == "zh" else "Nihao Study Abroad",
        og_image_alt=("你好留学 — 中国大学招生简章" if lang == "zh"
                      else "Nihao Study Abroad — Chinese university admissions"),
        home=L["home"], cat_anchor="deadlines",
        cat="2027" if lang == "zh" else "2027", crumb=title,
        ko_url=f"{SITE}/guide/", zh_url="index.html" if lang == "zh" else "../../zh/guide/",
        en_url="index.html" if lang == "en" else "../../en/guide/",
        zh_on=" is-active" if lang == "zh" else "", en_on=" is-active" if lang == "en" else "",
        zh_cur=' aria-current="true"' if lang == "zh" else "",
        en_cur=' aria-current="true"' if lang == "en" else "",
        consult=L["consult"],
        consult_head=L["consult_head"],
    )
    hero = f"""<section class="g-hero">
  <div class="wrap">
    <p class="eyebrow">2027 ADMISSIONS</p>
    <h1>{esc(title)}</h1>
    <p class="g-lead">{esc(lead)}</p>
    <div class="g-cta">
      <a class="btn btn-gold" href="../#consult">{L["consult"]}</a>
      <a class="btn btn-line" href="../#deadlines">{L["admissions"]}</a>
    </div>
  </div>
</section>

<div class="wrap">
  {''.join(groups)}
</div>
"""
    foot = FOOT.format(
        brand_name="你好留学" if lang == "zh" else "Nihao Study Abroad",
        city="北京" if lang == "zh" else "Beijing",
        note=esc(L["foot_note"]), home=L["home"], consult=L["consult"], admissions=L["admissions"],
        legal=LEGAL_LINE[lang],
    )
    page_html = head + hero + foot
    try:
        import deadline_banner
        page_html = page_html.replace(
            "<body>",
            "<body>\n\n" + deadline_banner.render(lang, "", "../#deadlines") + "\n",
            1,
        )
        page_html = page_html.replace(
            "</body>", '<script src="../../script.js"></script>\n</body>', 1
        )
    except Exception as exc:
        print("hub banner skipped:", exc)
    out = os.path.join(ROOT, lang, "guide", "index.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page_html)


def main():
    pages = []
    here = os.path.dirname(os.path.abspath(__file__))
    mods = sorted(
        f[:-3] for f in os.listdir(here)
        if f.startswith("guide_content_") and f.endswith(".py")
    )
    if here not in sys.path:
        sys.path.insert(0, here)
    for mod in mods:
        m = importlib.import_module(mod)
        pages.extend(m.PAGES)

    # 순서: 대학(마감일표 순) → 장학금 → 과정
    order = {"grad": 0, "undergrad": 1, "scholarship": 2, "course": 3}
    pages.sort(key=lambda p: (order[p["cat"]], p.get("order", 99)))

    if "--check" in sys.argv:
        missing = []
        for p in pages:
            for lang in ("zh", "en"):
                f = os.path.join(ROOT, lang, "guide", p["slug"] + ".html")
                if not os.path.exists(f):
                    missing.append(f)
        print("pages:", len(pages), "missing:", len(missing))
        for m in missing:
            print("  missing", m)
        return

    try:
        komap = ko_map()
    except Exception as exc:  # 한국어 콘텐츠 오류로 중국어·영어 페이지 생성이 막히지 않게
        print("ko_map skipped:", exc)
        komap = {}
    print(f"Korean counterparts: {len(set(komap.values()))} pages")

    for p in pages:
        for lang in ("zh", "en"):
            out = os.path.join(ROOT, lang, "guide", p["slug"] + ".html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(build_page(p, lang, pages, komap))
    for lang in ("zh", "en"):
        build_hub(pages, lang)
    print(f"built {len(pages)} pages x 2 languages = {len(pages)*2} files + 2 hub pages")
    for p in pages:
        print(f"  {p['cat']:11s} {p['slug']}")
    # sitemap.xml 도 항상 함께 갱신(새 요강이 자동으로 검색엔진 목록에 들어가게)
    try:
        import make_sitemap
        ents, _ = make_sitemap.build()
        print(f"sitemap.xml updated: {len(ents)} URLs")
    except Exception as exc:  # 사이트맵 실패가 페이지 생성을 막지는 않는다
        print("sitemap build skipped:", exc)
    try:
        import deadline_banner
        touched = deadline_banner.sync()
        print("deadline banner synced:", ", ".join(touched))
    except Exception as exc:
        print("deadline banner skipped:", exc)


if __name__ == "__main__":
    main()
