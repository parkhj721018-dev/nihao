#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-17 21시 회차 — 첫 화면(3개 언어) 반영: 카드 링크·마감일 표·D-day.

표는 tbody 전체를 다시 조립한다(행 삽입 위치가 밀리지 않도록).
"""
import re

NEW_ROWS = [
    dict(date="2026-12-31", ko="서북공업대 석·박사", zh="西北工业大学 硕博", en="NWPU graduate",
         cafe="Oul2/856", guide="npu-grad-2027.html",
         first="2026. 12. 31", second="2027. 04. 30",
         ko_note="4차 접수 · CSC 02-28 · 지도교수 필수",
         zh_note="四批 · CSC 2 月 28 日 · 须导师接收函",
         en_note="Four rounds, CSC 28 Feb, supervisor letter required",
         zh_school="西北工业大学", en_school="NPU"),
    dict(date="2027-01-15", ko="중국전매대 중국어 연수", zh="中国传媒大学 汉语进修", en="CUC Chinese language",
         cafe="7jVm/149", guide="cuc-language.html",
         first="2027. 01. 15", second="2027. 01. 15",
         ko_note="봄 3월 개강 · 학기 12,000 · 강화 15,000",
         zh_note="春季 3 月开课 · 学期 12,000 · 强化 15,000",
         en_note="March start, 12,000 a semester, 15,000 intensive",
         zh_school="中国传媒大学", en_school="CUC"),
    dict(date="2027-01-31", ko="대련의과대 MBBS", zh="大连医科大学 MBBS", en="DMU MBBS",
         cafe="Oul3/999", guide="dmu-mbbs-2027.html",
         first="2027. 01. 31", second='<span class="dash">—</span>',
         ko_note="봄학기 CSCA 수학·화학 01-31 · 영어 6년 4.2만",
         zh_note="春季 CSCA 数学·化学 1 月 31 日 · 英文 6 年 4.2 万元",
         en_note="Spring CSCA in maths and chemistry by 31 Jan, six years at 42,000",
         zh_school="大连医科大学", en_school="DMU"),
    dict(date="2027-02-25", ko="화중과기대 대학원", zh="华中科技大学 研究生", en="HUST graduate",
         cafe="Oul2/855", guide="hust-grad-2027.html",
         first="2027. 02. 25", second="2027. 02. 25",
         ko_note="CSC 포함 · 중문 석 2.5만부터",
         zh_note="含 CSC · 中文硕士 2.5 万元起",
         en_note="CSC included, Chinese master's from 25,000",
         zh_school="华中科技大学", en_school="HUST"),
    dict(date="2027-02-28", ko="상하이체육대 대학원", zh="上海体育大学 硕博", en="SUS graduate",
         cafe="Oul2/854", guide="sus-grad-2027.html",
         first="2027. 02. 28", second="2027. 04. 30",
         ko_note="CSC 02-28 · 상하이시·총장 04-30",
         zh_note="CSC 2 月 28 日 · 上海政府·校长奖 4 月 30 日",
         en_note="CSC 28 Feb, municipal and President's 30 Apr",
         zh_school="上海体育大学", en_school="SUS"),
    dict(date="2027-03-05", ko="서안전자과기대", zh="西安电子科技大学", en="Xidian University",
         cafe="Oul3/996", guide="xidian-undergrad-2027.html",
         first="2027. 03. 05", second="2027. 07. 02",
         ko_note="1차 03-05 · 3차 07-02 · 영문 7",
         zh_note="1 批 3 月 5 日 · 3 批 7 月 2 日 · 英文 7 个",
         en_note="Round one 5 March, round three 2 July, seven in English",
         zh_school="西安电子科技大学", en_school="Xidian"),
    dict(date="2027-03-31", ko="중국과학기술대", zh="中国科学技术大学", en="USTC",
         cafe="Oul3/998", guide="ustc-undergrad-2027.html",
         first="2027. 03. 31", second="2027. 03. 31",
         ko_note="전공 40 전원 중문 · HSK 5 필수",
         zh_note="40 个专业全中文 · 须 HSK 5 级",
         en_note="40 majors all in Chinese, HSK 5 required",
         zh_school="中国科学技术大学", en_school="USTC"),
    dict(date="2027-04-15", ko="화중과기대 학부", zh="华中科技大学 本科", en="HUST bachelor's",
         cafe="Oul3/997", guide="hust-undergrad-2027.html",
         first="2027. 04. 15", second="2027. 06. 30",
         ko_note="1차 04-15 · 2차 06-30 · 영문 5",
         zh_note="1 批 4 月 15 日 · 2 批 6 月 30 日 · 英文 5 个",
         en_note="Rounds on 15 April and 30 June, five in English",
         zh_school="华中科技大学", en_school="HUST"),
]

NEW_ROT = [
    dict(date="2026-12-31", cafe="Oul2/856", guide="npu-grad-2027.html",
         ko="서북공업대 2027 석·박 1차 마감 · 12월 31일",
         zh="西北工业大学 2027 硕博第一批截止 · 12 月 31 日",
         en="NPU 2027 graduate, first round closes · 31 December"),
    dict(date="2027-01-15", cafe="7jVm/149", guide="cuc-language.html",
         ko="중국전매대 2027 봄 중국어 연수 마감 · 2027년 1월 15일",
         zh="中国传媒大学 2027 春季汉语进修截止 · 2027 年 1 月 15 日",
         en="CUC 2027 spring Chinese course closes · 15 January 2027"),
    dict(date="2027-01-31", cafe="Oul3/999", guide="dmu-mbbs-2027.html",
         ko="대련의과대 2027 봄 MBBS CSCA 제출 마감 · 2027년 1월 31일",
         zh="大连医科大学 2027 春季 MBBS 提交 CSCA 截止 · 2027 年 1 月 31 日",
         en="DMU 2027 spring MBBS, CSCA scores due · 31 January 2027"),
    dict(date="2027-02-25", cafe="Oul2/855", guide="hust-grad-2027.html",
         ko="화중과기대 2027 대학원 마감 · 2027년 2월 25일",
         zh="华中科技大学 2027 研究生截止 · 2027 年 2 月 25 日",
         en="HUST 2027 graduate programmes close · 25 February 2027"),
]


def row_html(lang, r):
    if lang == "ko":
        href = "https://cafe.daum.net/nihaoabroad/" + r["cafe"]
        ext = ' target="_blank" rel="noopener"'
        title = ' title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기"'
        aria = ' aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"' % r["ko"]
        labels = ("대학", "가장 먼저 닫히는 문", "자비·일반 접수", "비고")
        name, school, note = r["ko"], "", r["ko_note"]
    elif lang == "zh":
        href = "guide/" + r["guide"]
        ext, title, aria = '', ' title="在本站阅读该校 2027 招生简章"', ' aria-label="2027 招生简章 — 本站中文版"'
        labels = ("学校", "最早截止的一轮", "自费·普通申请", "备注")
        name, school, note = r["zh"], r["zh_school"], r["zh_note"]
    else:
        href = "guide/" + r["guide"]
        ext, title, aria = '', ' title="Read the 2027 guide on this site"', ' aria-label="2027 guide — site edition"'
        labels = ("University", "First door to close", "Self-funded", "Note")
        name, school, note = r["en"], r["en_school"], r["en_note"]
    school_span = '<span class="zh">%s</span>' % school if school else ""
    return (
        '          <tr>\n'
        '            <td class="uni" data-label="%s"><a class="uni-link" href="%s"%s%s%s><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a>%s</td>\n'
        '            <td class="date" data-label="%s"><b>%s</b><span class="dd" data-date="%s"></span></td>\n'
        '            <td class="date2" data-label="%s">%s</td>\n'
        '            <td class="note" data-label="%s">%s</td>\n'
        '          </tr>\n'
    ) % (labels[0], href, ext, title, aria, name, school_span, labels[1], r["first"], r["date"],
         labels[2], r["second"], labels[3], note)


def rot_html(lang, r):
    if lang == "ko":
        href = "https://cafe.daum.net/nihaoabroad/" + r["cafe"]
        ext = ' target="_blank" rel="noopener"'
        text = r["ko"]
    else:
        href = "guide/" + r["guide"]
        ext = ''
        text = r["zh"] if lang == "zh" else r["en"]
    return ('      <a class="rot-item" href="%s"%s>\n'
            '        <span class="dd" data-date="%s"></span>\n'
            '        <span class="rot-t">%s</span>\n'
            '      </a>\n') % (href, ext, r["date"], text)


def date_tuple(s):
    m = re.match(r'(\d{4})\.\s*(\d{2})(?:\.\s*(\d{2}))?', s)
    if not m:
        return (9999, 99, 99)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3) or 0))


def rebuild_rows(html, lang):
    i = html.find('<table class="dl">')
    tb = html.find('<tbody>', i)
    te = html.find('</tbody>', tb)
    body = html[tb + len('<tbody>'):te]
    rows = re.findall(r'<tr>\s*<td class="uni".*?</tr>\s*', body, re.S)
    entries = []
    for r in rows:
        b = re.search(r'<b>(.*?)</b>', r)
        entries.append((date_tuple(b.group(1)) if b else (9999, 99, 99), r.rstrip() + "\n"))
    for r in NEW_ROWS:
        d = (int(r["date"][:4]), int(r["date"][5:7]), int(r["date"][8:10]))
        entries.append((d, row_html(lang, r)))
    entries.sort(key=lambda x: x[0])  # stable: existing rows keep order within a date
    new_body = "\n" + "\n".join(e[1] for e in entries) + "\n        "
    return html[:tb + len('<tbody>')] + new_body + html[te:]


def rebuild_rot(html, lang):
    i = html.find('id="daybar"')
    j = html.find('daybar-link', i)
    seg = html[i:j]
    items = re.findall(r'<a class="rot-item".*?</a>\s*', seg, re.S)
    head_end = seg.find('<div class="daybar-rot') if '<div class="daybar-rot' in seg else None
    # keep everything before the first rot-item and after the last one
    first = seg.find(items[0]) if items else -1
    last = seg.find(items[-1]) + len(items[-1]) if items else -1
    prefix, suffix = seg[:first], seg[last:]
    entries = []
    for it in items:
        m = re.search(r'data-date="([\d-]+)"', it)
        entries.append((m.group(1) if m else '9999-99-99', it))
    for r in NEW_ROT:
        entries.append((r["date"], rot_html(lang, r)))
    entries.sort(key=lambda x: x[0])
    return html[:i] + prefix + "".join(e[1] for e in entries) + suffix + html[j:]


CARD_LINKS = {
    "ko": [
        ("Oul3/995", [
            ("Oul3/996", "서안전자과기대 2027 본과(영문 7·중문 1·8개 트랙·1차 3월 5일) 입학요강 보기"),
            ("Oul3/997", "화중과기대 2027 본과(중문 1.8만~3.3만·영문 5개·1차 4월 15일) 입학요강 보기"),
            ("Oul3/998", "중국과학기술대 2027 본과(전공 40 전원 중문·HSK 5급·3월 31일) 입학요강 보기"),
            ("Oul3/999", "대련의과대 2027 봄 MBBS(영어 6년·연 4.2만·CSCA 1월 31일) 입학요강 보기"),
        ]),
        ("Oul2/853", [
            ("Oul2/854", "상하이체육대 2027 석·박사(석 2.5만·박 3.3만·4월 30일) 입학요강 보기"),
            ("Oul2/855", "화중과기대 2027 대학원(중문 석 2.5만부터·2월 25일) 입학요강 보기"),
            ("Oul2/856", "서북공업대 2027 석·박사(4차 접수·CSC 2월 28일·지도교수 필수) 입학요강 보기"),
        ]),
        ("V6Iw/18", [
            ("V6Iw/20", "상하이체육대 2027 상하이시·총장장학금(학비·숙소·생활비·4월 30일) 보기"),
        ]),
    ],
    "zh": [
        ("sus-undergrad-2027.html", [
            ("xidian-undergrad-2027.html", "查看 2027 西安电子科技大学本科（英文 7·中文 1·共 8 个方向·1 批 3 月 5 日）简章"),
            ("hust-undergrad-2027.html", "查看 2027 华中科技大学本科（中文 1.8~3.3 万元·英文 5 个·1 批 4 月 15 日）简章"),
            ("ustc-undergrad-2027.html", "查看 2027 中国科学技术大学本科（40 个专业全中文·HSK 5 级·3 月 31 日）简章"),
            ("dmu-mbbs-2027.html", "查看 2027 大连医科大学春季 MBBS（英文 6 年·4.2 万元·CSCA 1 月 31 日）简章"),
        ]),
        ("ruc-cpc-2027.html", [
            ("sus-grad-2027.html", "查看 2027 上海体育大学硕博（硕士 2.5 万·博士 3.3 万·4 月 30 日）简章"),
            ("hust-grad-2027.html", "查看 2027 华中科技大学研究生（中文硕士 2.5 万元起·2 月 25 日）简章"),
            ("npu-grad-2027.html", "查看 2027 西北工业大学硕博（四批·CSC 2 月 28 日·须导师接收函）简章"),
        ]),
        ("jlu-csc-2027.html", [
            ("sus-scholarship-2027.html", "查看 2027 上海体育大学上海市政府·校长奖学金（学费·住宿·生活费·4 月 30 日）简章"),
        ]),
    ],
    "en": [
        ("sus-undergrad-2027.html", [
            ("xidian-undergrad-2027.html", "Read the 2027 Xidian University bachelor's guide (seven in English, one in Chinese, 8 tracks, first round 5 March)"),
            ("hust-undergrad-2027.html", "Read the 2027 HUST bachelor's guide (18,000 to 33,000 RMB in Chinese, five in English, first round 15 April)"),
            ("ustc-undergrad-2027.html", "Read the 2027 USTC bachelor's guide (40 majors, all in Chinese, HSK 5, 31 March)"),
            ("dmu-mbbs-2027.html", "Read the 2027 DMU spring MBBS guide (six years in English, 42,000 RMB, CSCA by 31 January)"),
        ]),
        ("ruc-cpc-2027.html", [
            ("sus-grad-2027.html", "Read the 2027 Shanghai University of Sport graduate guide (25,000 master's, 33,000 doctoral, 30 April)"),
            ("hust-grad-2027.html", "Read the 2027 HUST graduate guide (Chinese master's from 25,000 RMB, 25 February)"),
            ("npu-grad-2027.html", "Read the 2027 NPU graduate guide (four rounds, CSC 28 February, supervisor letter required)"),
        ]),
        ("jlu-csc-2027.html", [
            ("sus-scholarship-2027.html", "Read the 2027 SUS municipal and President's scholarship guide (tuition, housing, stipend, 30 April)"),
        ]),
    ],
}

LINK_TPL = {
    "ko": '        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/%s" target="_blank" rel="noopener">%s <span aria-hidden="true">↗</span></a>\n',
    "zh": '        <a class="cc-link cc-link-ext" href="guide/%s">%s <span aria-hidden="true">↗</span></a>\n',
    "en": '        <a class="cc-link cc-link-ext" href="guide/%s">%s <span aria-hidden="true">↗</span></a>\n',
}


def add_cards(html, lang):
    for anchor, links in CARD_LINKS[lang]:
        pat = re.compile(r' *<a class="cc-link cc-link-ext" href="[^"]*' + re.escape(anchor) + r'"[^\n]*\n')
        m = pat.search(html)
        if not m:
            print("  ! anchor not found:", lang, anchor)
            continue
        block = ''.join(LINK_TPL[lang] % (slug, text) for slug, text in links)
        html = html[:m.end()] + block + html[m.end():]
    return html


def main():
    for path, lang in [("index.html", "ko"), ("zh/index.html", "zh"), ("en/index.html", "en")]:
        html = open(path, encoding="utf-8").read()
        html = rebuild_rows(html, lang)
        html = rebuild_rot(html, lang)
        html = add_cards(html, lang)
        open(path, "w", encoding="utf-8").write(html)
        n = len(re.findall(r'<td class="uni"', html))
        print(path, "rows:", n)


main()
