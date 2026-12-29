# -*- coding: utf-8 -*-
"""2026-12-30 08:40 전 채널 반영 — 홈페이지 채널 바·푸터·schema sameAs (틱톡·샤오홍슈·누락 4채널).

원장님 승인(2026-12-30 08:38 KST "전부 반영해 주세요") 반영분.
- sameAs(30개 HTML + guide_build.py·ko_guide_build.py ORG): 틱톡·카카오톡 채널·티스토리·
  중국유학멘토·유학블로그(parkhj1018) 추가, 유튜브는 채널 ID 주소로 통일.
  샤오홍슈는 확인된 공개 URL이 없어 sameAs에 넣지 않는다(임의 URL 금지).
- 채널 바(ko/zh/en index): 중국유학멘토 · 네이버 클립 · 틱톡 · 샤오홍슈(링크 없는 ID 카드) ·
  카카오톡 채널 · 티스토리 6개 추가.
- 푸터 '채널' 칸(ko/zh/en index): 같은 채널들 추가.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OLD_SAMEAS = ('"sameAs":["https://cafe.daum.net/nihaoabroad","https://cafe.naver.com/nihaouhak01",'
              '"https://blog.naver.com/nihaouhak01","https://www.youtube.com/@%EB%8B%88%ED%95%98%EC%98%A4%EC%9C%A0%ED%95%99",'
              '"https://clip.naver.com/@nihao_beijing"]')
NEW_SAMEAS_LIST = [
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
]
NEW_SAMEAS = '"sameAs":[' + ",".join('"%s"' % u for u in NEW_SAMEAS_LIST) + ']'

OLD_ORG_SAMEAS = '''    "sameAs": [
        "https://cafe.daum.net/nihaoabroad",
        "https://cafe.naver.com/nihaouhak01",
        "https://blog.naver.com/nihaouhak01",
        "https://www.youtube.com/@%EB%8B%88%ED%95%98%EC%98%A4%EC%9C%A0%ED%95%99",
        "https://clip.naver.com/@nihao_beijing",
    ],'''
NEW_ORG_SAMEAS = '    "sameAs": [\n' + "".join('        "%s",\n' % u for u in NEW_SAMEAS_LIST) + '    ],'

# ---------- 채널 바에 넣을 카드 (유튜브 카드 뒤에 끼워 넣는다) ----------
KO_YOUTUBE_END = '''      <a class="chan" href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">
        <span class="chan-ic">▶</span>
        <span class="chan-txt"><strong>유튜브</strong><small>니하오유학 · 중국 유학 정보</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
'''
KO_NEW_CARDS = '''      <a class="chan" href="https://blog.naver.com/nihao_uhak" target="_blank" rel="noopener">
        <span class="chan-ic">M</span>
        <span class="chan-txt"><strong>중국유학멘토</strong><small>명문대·의대·장학금 비교</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://clip.naver.com/@nihao_beijing" target="_blank" rel="noopener">
        <span class="chan-ic">C</span>
        <span class="chan-txt"><strong>네이버 클립</strong><small>@nihao_beijing · 중국 대학 입시·장학금</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://www.tiktok.com/@nihaouhak" target="_blank" rel="noopener">
        <span class="chan-ic">T</span>
        <span class="chan-txt"><strong>틱톡</strong><small>@nihaouhak · 중국 유학 짧은 영상</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <span class="chan is-id">
        <span class="chan-ic">红</span>
        <span class="chan-txt"><strong>샤오홍슈</strong><small>니하오유학 | 你好留学 · 小红书号 42994644486</small></span>
      </span>
      <a class="chan" href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener">
        <span class="chan-ic">K</span>
        <span class="chan-txt"><strong>카카오톡 채널</strong><small>니하오유학 · 공개 상담 창구</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://king-all.tistory.com" target="_blank" rel="noopener">
        <span class="chan-ic">S</span>
        <span class="chan-txt"><strong>티스토리</strong><small>니하오 중국유학 · 매일 1편</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
'''

ZH_YOUTUBE_END = '''      <a class="chan" href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">
        <span class="chan-ic">▶</span>
        <span class="chan-txt"><strong>YouTube</strong><small>你好留学 · 中国留学资讯</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
'''
ZH_NEW_CARDS = '''      <a class="chan" href="https://blog.naver.com/nihao_uhak" target="_blank" rel="noopener">
        <span class="chan-ic">M</span>
        <span class="chan-txt"><strong>中国留学导师博客</strong><small>名校 · 医科 · 奖学金对比</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://clip.naver.com/@nihao_beijing" target="_blank" rel="noopener">
        <span class="chan-ic">C</span>
        <span class="chan-txt"><strong>Naver Clip</strong><small>@nihao_beijing · 中国大学入学·奖学金</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://www.tiktok.com/@nihaouhak" target="_blank" rel="noopener">
        <span class="chan-ic">T</span>
        <span class="chan-txt"><strong>TikTok</strong><small>@nihaouhak · 中国留学短视频</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <span class="chan is-id">
        <span class="chan-ic">红</span>
        <span class="chan-txt"><strong>小红书</strong><small>你好留学 · 小红书号 42994644486</small></span>
      </span>
      <a class="chan" href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener">
        <span class="chan-ic">K</span>
        <span class="chan-txt"><strong>KakaoTalk 频道</strong><small>你好留学 · 公开咨询窗口</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://king-all.tistory.com" target="_blank" rel="noopener">
        <span class="chan-ic">S</span>
        <span class="chan-txt"><strong>Tistory</strong><small>你好留学 · 每日更新</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
'''

EN_YOUTUBE_END = '''      <a class="chan" href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">
        <span class="chan-ic">▶</span>
        <span class="chan-txt"><strong>YouTube</strong><small>Nihao Study Abroad · study in China news</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
'''
EN_NEW_CARDS = '''      <a class="chan" href="https://blog.naver.com/nihao_uhak" target="_blank" rel="noopener">
        <span class="chan-ic">M</span>
        <span class="chan-txt"><strong>Mentor blog</strong><small>Top universities · medicine · scholarships</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://clip.naver.com/@nihao_beijing" target="_blank" rel="noopener">
        <span class="chan-ic">C</span>
        <span class="chan-txt"><strong>Naver Clip</strong><small>@nihao_beijing · admissions · scholarships</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://www.tiktok.com/@nihaouhak" target="_blank" rel="noopener">
        <span class="chan-ic">T</span>
        <span class="chan-txt"><strong>TikTok</strong><small>@nihaouhak · China study shorts</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <span class="chan is-id">
        <span class="chan-ic">红</span>
        <span class="chan-txt"><strong>Xiaohongshu (RedNote)</strong><small>니하오유학 | 你好留学 · ID 42994644486</small></span>
      </span>
      <a class="chan" href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener">
        <span class="chan-ic">K</span>
        <span class="chan-txt"><strong>KakaoTalk channel</strong><small>Nihao Study Abroad · public inquiries</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
      <a class="chan" href="https://king-all.tistory.com" target="_blank" rel="noopener">
        <span class="chan-ic">S</span>
        <span class="chan-txt"><strong>Tistory</strong><small>Nihao China Study · daily post</small></span>
        <span class="chan-out" aria-hidden="true">↗</span>
      </a>
'''

# ---------- 푸터 '채널' 칸 ----------
KO_FOOT_OLD = '''        <a href="https://blog.naver.com/parkhj1018" target="_blank" rel="noopener">유학블로그</a>
        <a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">문화블로그</a>
        <a href="guide/">한국어 입학요강 22편</a>
        <a href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">유튜브 니하오유학</a>'''
KO_FOOT_NEW = '''        <a href="https://blog.naver.com/parkhj1018" target="_blank" rel="noopener">유학블로그</a>
        <a href="https://blog.naver.com/nihao_uhak" target="_blank" rel="noopener">중국유학멘토</a>
        <a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">문화블로그</a>
        <a href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">유튜브 니하오유학</a>
        <a href="https://clip.naver.com/@nihao_beijing" target="_blank" rel="noopener">네이버 클립 @nihao_beijing</a>
        <a href="https://www.tiktok.com/@nihaouhak" target="_blank" rel="noopener">틱톡 @nihaouhak</a>
        <span>샤오홍슈 小红书号 42994644486</span>
        <a href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener">카카오톡 채널</a>
        <a href="https://king-all.tistory.com" target="_blank" rel="noopener">티스토리</a>
        <a href="guide/">한국어 입학요강 22편</a>'''

ZH_FOOT_OLD = '''        <a href="https://blog.naver.com/parkhj1018" target="_blank" rel="noopener">留学博客</a>
        <a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">文化博客</a>
        <a href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">YouTube 你好留学</a>'''
ZH_FOOT_NEW = '''        <a href="https://blog.naver.com/parkhj1018" target="_blank" rel="noopener">留学博客</a>
        <a href="https://blog.naver.com/nihao_uhak" target="_blank" rel="noopener">中国留学导师博客</a>
        <a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">文化博客</a>
        <a href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">YouTube 你好留学</a>
        <a href="https://clip.naver.com/@nihao_beijing" target="_blank" rel="noopener">Naver Clip @nihao_beijing</a>
        <a href="https://www.tiktok.com/@nihaouhak" target="_blank" rel="noopener">TikTok @nihaouhak</a>
        <span>小红书 42994644486</span>
        <a href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener">KakaoTalk 频道</a>
        <a href="https://king-all.tistory.com" target="_blank" rel="noopener">Tistory</a>'''

EN_FOOT_OLD = '''        <a href="https://blog.naver.com/parkhj1018" target="_blank" rel="noopener">Study blog</a>
        <a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">Culture blog</a>
        <a href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">YouTube · Nihao Study Abroad</a>'''
EN_FOOT_NEW = '''        <a href="https://blog.naver.com/parkhj1018" target="_blank" rel="noopener">Study blog</a>
        <a href="https://blog.naver.com/nihao_uhak" target="_blank" rel="noopener">Mentor blog</a>
        <a href="https://blog.naver.com/nihaouhak01" target="_blank" rel="noopener">Culture blog</a>
        <a href="https://www.youtube.com/channel/UCG9w4H1hdzgDnflJ1P5QCqA" target="_blank" rel="noopener">YouTube · Nihao Study Abroad</a>
        <a href="https://clip.naver.com/@nihao_beijing" target="_blank" rel="noopener">Naver Clip @nihao_beijing</a>
        <a href="https://www.tiktok.com/@nihaouhak" target="_blank" rel="noopener">TikTok @nihaouhak</a>
        <span>Xiaohongshu (RedNote) ID 42994644486</span>
        <a href="https://pf.kakao.com/_xoEMkX" target="_blank" rel="noopener">KakaoTalk channel</a>
        <a href="https://king-all.tistory.com" target="_blank" rel="noopener">Tistory</a>'''

CSS_OLD = """.chan.is-off { opacity: .48; border-style: dashed; }"""
CSS_NEW = """.chan.is-id { cursor: default; }
.chan.is-id:hover { background: rgba(255, 255, 255, .035); border-color: rgba(255, 255, 255, .15); transform: none; }
.chan.is-off { opacity: .48; border-style: dashed; }"""


def sub1(text, old, new, label):
    if new.strip() and new in text and old not in text:
        print("  skip (already)", label)
        return text
    n = text.count(old)
    if n != 1:
        raise SystemExit("!! %s: expected 1 occurrence, got %d" % (label, n))
    return text.replace(old, new)


def main():
    changed = []
    # 1) sameAs across all HTML
    for dp, dn, fn in os.walk(ROOT):
        if ".git" in dp.split(os.sep):
            continue
        for f in fn:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dp, f)
            t = open(p, encoding="utf-8").read()
            if OLD_SAMEAS in t:
                t = t.replace(OLD_SAMEAS, NEW_SAMEAS)
                open(p, "w", encoding="utf-8").write(t)
                changed.append(os.path.relpath(p, ROOT))
    print("sameAs html:", len(changed))

    # 2) ORG sameAs in builders
    for tool in ("tools/guide_build.py", "tools/ko_guide_build.py"):
        p = os.path.join(ROOT, tool)
        t = open(p, encoding="utf-8").read()
        if NEW_ORG_SAMEAS not in t:
            t = sub1(t, OLD_ORG_SAMEAS, NEW_ORG_SAMEAS, tool)
            open(p, "w", encoding="utf-8").write(t)
            print("patched", tool)

    # 3) index pages: channel bar + footer
    for rel, yt, cards, fo, fnw in (
        ("index.html", KO_YOUTUBE_END, KO_NEW_CARDS, KO_FOOT_OLD, KO_FOOT_NEW),
        ("zh/index.html", ZH_YOUTUBE_END, ZH_NEW_CARDS, ZH_FOOT_OLD, ZH_FOOT_NEW),
        ("en/index.html", EN_YOUTUBE_END, EN_NEW_CARDS, EN_FOOT_OLD, EN_FOOT_NEW),
    ):
        p = os.path.join(ROOT, rel)
        t = open(p, encoding="utf-8").read()
        if cards.strip() not in t:
            t = sub1(t, yt, yt + cards, rel + " chan")
        if fnw.strip() not in t:
            t = sub1(t, fo, fnw, rel + " foot")
        open(p, "w", encoding="utf-8").write(t)
        print("patched", rel)

    # 4) CSS
    p = os.path.join(ROOT, "style.css")
    t = open(p, encoding="utf-8").read()
    if ".chan.is-id" not in t:
        t = sub1(t, CSS_OLD, CSS_NEW, "style.css")
        open(p, "w", encoding="utf-8").write(t)
        print("patched style.css")


if __name__ == "__main__":
    main()
