# -*- coding: utf-8 -*-
"""2027-01-02 09:00 동기화 — 3개 언어 첫 화면에 카페 V6Iw/312(2027 명문대 본과 87개교 핵심 요약) 반영.

· 312 「2027 중국 명문대 본과 핵심 요약 · 대표 12곳 등록비·마감일·서류」 → undergrad-2027-overview (undergrad, order 0)
· 단일 학교 마감 공지가 아니므로 daybar 회전 공지(rot-item)·마감일 표 행은 넣지 않고,
  본과(UNDERGRADUATE) 카드의 cc-link 와 히어로 eyebrow 줄만 추가한다.
· deadline_banner.json: 지난 항목(2027-01-01 2건) 삭제·version 2027-01-02a 는 별도 스크립트에서 처리 완료.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

KO_LABEL = ("2027 중국 명문대 본과 87개교 핵심 요약 — 대표 12곳 등록비·마감일·자기소개서·추천서"
            "(등록비 400~830위안·자기소개서 60개교·추천서 32개교·CSCA 87개교·가장 이른 마감 상해교통대 1월 5일) 보기")
ZH_LABEL = ("2027 中国名校本科 87 校总览 — 代表 12 校报名费·截止日·个人陈述·推荐信"
            "（报名费 400~830 元 · 个人陈述 60 校 · 推荐信 32 校 · CSCA 87 校 · 最早截止 上海交通大学 1 月 5 日）")
EN_LABEL = ("2027 bachelor's admissions at 87 Chinese universities — 12 universities compared on fees, deadlines, "
            "personal statements and references (fees ¥400–830 · personal statement 60 schools · reference 32 · "
            "CSCA all 87 · earliest Shanghai Jiao Tong 5 January)")
SLUG = "undergrad-2027-overview"


def insert_in_undergrad_card(lines, html_line):
    """UNDERGRADUATE 코스 카드의 </article> 바로 앞에 한 줄을 넣는다."""
    start = None
    for i, ln in enumerate(lines):
        if "UNDERGRADUATE" in ln and "cc-tag" in ln:
            start = i
            break
    if start is None:
        # 1회차 실패 시: UNDERGRADUATE 문자열이 들어간 가장 가까운 앞선 라인
        for i, ln in enumerate(lines):
            if "UNDERGRADUATE" in ln:
                start = i
                break
    assert start is not None, "UNDERGRADUATE card not found"
    for j in range(start, min(start + 4000, len(lines))):
        if "</article>" in lines[j]:
            lines.insert(j, html_line)
            return j
    raise RuntimeError("end of undergrad card not found")


def insert_after_last(lines, needle, new_line):
    idx = [i for i, ln in enumerate(lines) if needle in ln]
    assert idx, "needle not found: " + needle
    lines.insert(idx[-1] + 1, new_line)


def main():
    # ---------- ko ----------
    p = os.path.join(ROOT, "index.html")
    lines = open(p, encoding="utf-8").read().split("\n")
    txt = "\n".join(lines)
    if "V6Iw/312" not in txt:
        insert_in_undergrad_card(
            lines,
            '        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/312" target="_blank" rel="noopener">'
            + KO_LABEL.replace("&", "&amp;") + ' <span aria-hidden="true">↗</span></a>',
        )
        insert_after_last(
            lines,
            '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/',
            '    <p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/312" target="_blank" rel="noopener">'
            + KO_LABEL.replace("&", "&amp;") + ' <span aria-hidden="true">↗</span></a></p>',
        )
        open(p, "w", encoding="utf-8").write("\n".join(lines))
        print("ko updated")
    else:
        print("ko already has 312")

    # ---------- zh / en ----------
    for lang, label in (("zh", ZH_LABEL), ("en", EN_LABEL)):
        p = os.path.join(ROOT, lang, "index.html")
        lines = open(p, encoding="utf-8").read().split("\n")
        txt = "\n".join(lines)
        if SLUG in txt:
            print(lang, "already has slug")
            continue
        link = 'guide/%s.html' % SLUG
        insert_in_undergrad_card(
            lines,
            '        <a class="cc-link cc-link-ext" href="%s">%s <span aria-hidden="true">↗</span></a>'
            % (link, label.replace("&", "&amp;").replace("'", "&#39;")),
        )
        if lang == "zh":
            needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
            line = ('    <p class="eyebrow eyebrow-light">你好留学 1999 · <a href="%s">%s <span aria-hidden="true">↗</span></a></p>'
                    % (link, label.replace("&", "&amp;")))
        else:
            needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
            line = ('    <p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="%s">%s <span aria-hidden="true">↗</span></a></p>'
                    % (link, label.replace("&", "&amp;").replace("'", "&#39;")))
        insert_after_last(lines, needle, line)
        open(p, "w", encoding="utf-8").write("\n".join(lines))
        print(lang, "updated")


if __name__ == "__main__":
    main()
