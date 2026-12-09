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
import importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://nihaouhak.com"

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
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ko" href="{alt_ko}">
<link rel="alternate" hreflang="zh-Hans" href="{alt_zh}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_zh}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{og}">
<link rel="stylesheet" href="../../style.css">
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


def build_page(p, lang, all_pages):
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

    head = HEAD.format(
        lang=L["lang"],
        title=esc(title),
        desc=esc(p[f"desc_{lang}"]),
        canonical=f"{SITE}/{lang}/guide/{slug}.html",
        alt_ko=p["ko_url"],
        alt_zh=f"{SITE}/zh/guide/{slug}.html",
        alt_en=f"{SITE}/en/guide/{slug}.html",
        og="zh_CN" if lang == "zh" else "en_US",
        brand_home=esc(brand_home),
        brand_mark="你好",
        brand_name="你好留学" if lang == "zh" else "Nihao Study Abroad",
        home=L["home"],
        cat_anchor=cat_anchor,
        cat=esc(cat),
        crumb=esc(crumb),
        ko_url=p["ko_url"],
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
    )
    return head + hero + foot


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
        alt_ko=f"{SITE}/" if lang == "zh" else f"{SITE}/",
        alt_zh=f"{SITE}/zh/guide/", alt_en=f"{SITE}/en/guide/", og="zh_CN" if lang == "zh" else "en_US",
        brand_home=L["home"], brand_mark="你好",
        brand_name="你好留学" if lang == "zh" else "Nihao Study Abroad",
        home=L["home"], cat_anchor="deadlines",
        cat="2027" if lang == "zh" else "2027", crumb=title,
        ko_url=f"{SITE}/", zh_url="index.html" if lang == "zh" else "../../zh/guide/",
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
    )
    out = os.path.join(ROOT, lang, "guide", "index.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(head + hero + foot)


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

    for p in pages:
        for lang in ("zh", "en"):
            out = os.path.join(ROOT, lang, "guide", p["slug"] + ".html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(build_page(p, lang, pages))
    for lang in ("zh", "en"):
        build_hub(pages, lang)
    print(f"built {len(pages)} pages x 2 languages = {len(pages)*2} files + 2 hub pages")
    for p in pages:
        print(f"  {p['cat']:11s} {p['slug']}")


if __name__ == "__main__":
    main()
