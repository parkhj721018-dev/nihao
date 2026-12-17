# -*- coding: utf-8 -*-
"""12-17 13시 회차: 카드·회전 알림·기준일 갱신 (3개 언어)"""

KES = [
 ("index.html", [
  # 기준일
  ("기준일 2026. 11. 27 · 12. 02 · 12. 09 · 12. 10 · 12. 11 · 12. 12 · 12. 13 · 12. 14 · 12. 15 · 12. 16 재확인",
   "기준일 2026. 11. 27 · 12. 02 · 12. 09 · 12. 10 · 12. 11 · 12. 12 · 12. 13 · 12. 14 · 12. 15 · 12. 16 · 12. 17 재확인"),
  # 회전 알림: 선두에 상해중학(12.18) 삽입 + is-on 이동
  ('<a class="rot-item is-on" href="https://cafe.daum.net/nihaoabroad/Oul3/931" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-20"></span>\n        <span class="rot-t">칭화대 수학과학 선도인재 2차 접수 마감 · 12월 20일</span>',
   '<a class="rot-item is-on" href="https://cafe.daum.net/nihaoabroad/Oul4/249" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-18"></span>\n        <span class="rot-t">상해중학국제부 2027 초1 1차 마감 · 12월 18일 13:30</span>\n      </a>\n      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/Oul3/931" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-20"></span>\n        <span class="rot-t">칭화대 수학과학 선도인재 2차 접수 마감 · 12월 20일</span>'),
  # 회전 알림: 심천대 12.30 (하문대 앞)
  ('<a class="rot-item" href="https://cafe.daum.net/nihaoabroad/7jVm/130" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-30"></span>',
   '<a class="rot-item" href="https://cafe.daum.net/nihaoabroad/7jVm/141" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-30"></span>\n        <span class="rot-t">심천대 2027 봄 중국어 연수 마감 · 12월 30일</span>\n      </a>\n      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/7jVm/130" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-30"></span>'),
  # 회전 알림: 천진대·윈난대 12.31 (화중과기 앞)
  ('<a class="rot-item" href="https://cafe.daum.net/nihaoabroad/7jVm/124" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">화중과기대 봄학기 어학연수 마감 · 12월 31일</span>',
   '<a class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/13" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">윈난대 윈난성 정부장학금 마감 · 12월 31일</span>\n      </a>\n      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/7jVm/143" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">천진대 2027 봄 중국어 연수 마감 · 12월 31일</span>\n      </a>\n      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/7jVm/124" target="_blank" rel="noopener">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">화중과기대 봄학기 어학연수 마감 · 12월 31일</span>'),
  # 조기유학 카드
  ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul4/248" target="_blank" rel="noopener">북경사범대학부속중학교 외국학생부 2027 입학요강 보기 <span aria-hidden="true">↗</span></a>',
   '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul4/250" target="_blank" rel="noopener">화동사대 2부속중 국제부 2027 입학요강(6~11학년·시험 3월·6월) 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul4/249" target="_blank" rel="noopener">상해중학국제부 2027 초1(12월 18일 1차·학비 연 14만 위안) 입학요강 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul4/248" target="_blank" rel="noopener">북경사범대학부속중학교 외국학생부 2027 입학요강 보기 <span aria-hidden="true">↗</span></a>'),
  # 석·박사 카드
  ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul2/849" target="_blank" rel="noopener">쓰촨대 2027 석·박사(석 268·박 283개 전공, 2차 2월 28일) 입학요강 보기 <span aria-hidden="true">↗</span></a>',
   '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul2/849" target="_blank" rel="noopener">쓰촨대 2027 석·박사(석 268·박 283개 전공, 2차 2월 28일) 입학요강 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul2/850" target="_blank" rel="noopener">중국약과대 2027 석·박사(약학·중약학·생물학·6월까지) 입학요강 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul2/851" target="_blank" rel="noopener">중국과학원대 2027 국제 연구생(석 3년·박 3~4년·4월 15일) 입학요강 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/Oul2/852" target="_blank" rel="noopener">랴오닝대 2027 국제학생(석·박 6월 30일·학부 7월 31일·어학 2월 8일) 입학요강 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/15" target="_blank" rel="noopener">저장과기대 2027 CSC 고수평(석사만·기관 11057·3월 10일) 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/14" target="_blank" rel="noopener">동북대 2027 랴오닝성 장학금(박사만·월 3,500위안·3월 31일) 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/17" target="_blank" rel="noopener">절강대 2027 저장성 정부장학금(학부 2만·대학원 3만·2월 28일) 보기 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/13" target="_blank" rel="noopener">윈난대 2027 윈난성 정부장학금(학비·숙소·생활비 전액·12월 31일) 보기 <span aria-hidden="true">↗</span></a>'),
  # 어학연수 목록
  (' · <a href="https://cafe.daum.net/nihaoabroad/7jVm/142" target="_blank" rel="noopener">남경대 2027 봄 장기 중국어 연수(학기 10,500위안·12월 25일 마감) 요강 보기 <span aria-hidden="true">↗</span></a></p>',
   ' · <a href="https://cafe.daum.net/nihaoabroad/7jVm/142" target="_blank" rel="noopener">남경대 2027 봄 장기 중국어 연수(학기 10,500위안·12월 25일 마감) 요강 보기 <span aria-hidden="true">↗</span></a> · <a href="https://cafe.daum.net/nihaoabroad/7jVm/141" target="_blank" rel="noopener">심천대 2027 봄 중국어 연수(18주·학비 11,000위안·12월 30일 마감·교내 기숙 없음) 요강 보기 <span aria-hidden="true">↗</span></a> · <a href="https://cafe.daum.net/nihaoabroad/7jVm/143" target="_blank" rel="noopener">천진대 2027 봄 중국어 연수(학기 7,000위안·12월 31일 마감·반 15명) 요강 보기 <span aria-hidden="true">↗</span></a></p>'),
 ]),
 ("zh/index.html", [
  ("核对日期 2026. 11. 27 · 12. 02 · 12. 09 · 12. 10 · 12. 11 · 12. 12 · 12. 13 · 12. 14 · 12. 15 · 12. 16 复核",
   "核对日期 2026. 11. 27 · 12. 02 · 12. 09 · 12. 10 · 12. 11 · 12. 12 · 12. 13 · 12. 14 · 12. 15 · 12. 16 · 12. 17 复核"),
  ('<a class="rot-item is-on" href="guide/tsinghua-leaders.html">\n        <span class="dd" data-date="2026-12-20"></span>\n        <span class="rot-t">清华大学数学领军计划（第二批次）报名截止 · 12月20日</span>',
   '<a class="rot-item is-on" href="guide/shsid-elementary-2027.html">\n        <span class="dd" data-date="2026-12-18"></span>\n        <span class="rot-t">上海中学国际部 2027 一年级首场截止 · 12月18日 13:30</span>\n      </a>\n      <a class="rot-item" href="guide/tsinghua-leaders.html">\n        <span class="dd" data-date="2026-12-20"></span>\n        <span class="rot-t">清华大学数学领军计划（第二批次）报名截止 · 12月20日</span>'),
  ('<a class="rot-item" href="guide/xmu-language.html">\n        <span class="dd" data-date="2026-12-30"></span>',
   '<a class="rot-item" href="guide/szu-language-2027.html">\n        <span class="dd" data-date="2026-12-30"></span>\n        <span class="rot-t">深圳大学 2027 春季汉语进修截止 · 12月30日</span>\n      </a>\n      <a class="rot-item" href="guide/xmu-language.html">\n        <span class="dd" data-date="2026-12-30"></span>'),
  ('<a class="rot-item" href="guide/hust-language.html">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">华中科技大学汉语进修申请截止 · 12月31日</span>',
   '<a class="rot-item" href="guide/ynu-yunnan-scholarship-2027.html">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">云南大学 云南省政府奖学金截止 · 12月31日</span>\n      </a>\n      <a class="rot-item" href="guide/tju-language-2027.html">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">天津大学 2027 春季汉语进修截止 · 12月31日</span>\n      </a>\n      <a class="rot-item" href="guide/hust-language.html">\n        <span class="dd" data-date="2026-12-31"></span>\n        <span class="rot-t">华中科技大学汉语进修申请截止 · 12月31日</span>'),
  ('<a class="cc-link cc-link-ext" href="guide/bjsdfz-intl.html">查看北京师范大学附属中学外籍学生部2027简章 <span aria-hidden="true">↗</span></a>',
   '<a class="cc-link cc-link-ext" href="guide/bjsdfz-intl.html">查看北京师范大学附属中学外籍学生部2027简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/shsid-elementary-2027.html">查看上海中学国际部 2027 学年一年级（首场 12 月 18 日截止）简章 <span aria-hidden="true">↗</span></a>'),
  ('<a class="cc-link cc-link-ext" href="guide/scu-grad-2027.html">查看 2027 四川大学硕士·博士（268·283 个专业·第二批 2 月 28 日）简章',
   '<a class="cc-link cc-link-ext" href="guide/cpu-grad-2027.html">查看 2027 中国药科大学研究生（药学·中药学·6 月截止·CSC B 类 2 月 28 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/ucas-grad-2027.html">查看 2027 中国科学院大学国际研究生（硕 3 年·博 3~4 年·4 月 15 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/lnu-2027.html">查看 2027 辽宁大学国际学生（硕博 6 月 30 日·本科 7 月 31 日·汉语进修 2 月 8 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/zust-csc-2027.html">查看 2027 浙江科技大学 CSC 高水平（硕士·机构号 11057·3 月 10 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/neu-liaoning-scholarship-2027.html">查看 2027 东北大学辽宁省政府奖学金（博士 30 名·3 月 31 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/zju-zhejiang-scholarship-2027.html">查看 2027 浙江大学浙江省政府奖学金（本科 2 万·研究生 3 万·2 月 28 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/ynu-yunnan-scholarship-2027.html">查看 2027 云南大学云南省政府奖学金（全额·12 月 31 日）简章 <span aria-hidden="true">↗</span></a>\n        <a class="cc-link cc-link-ext" href="guide/scu-grad-2027.html">查看 2027 四川大学硕士·博士（268·283 个专业·第二批 2 月 28 日）简章'),
  (' · <a href="guide/nju-language-2027.html">',
   ' · <a href="guide/szu-language-2027.html">深圳大学 2027 春季汉语进修（18 周·11,000 元·12 月 30 日） <span aria-hidden="true">↗</span></a> · <a href="guide/tju-language-2027.html">天津大学 2027 春季汉语进修（7,000 元/学期·12 月 31 日） <span aria-hidden="true">↗</span></a> · <a href="guide/nju-language-2027.html">'),
 ]),
 ("en/index.html", [
  ("Checked 2026. 11. 27 · re-checked 12. 02, 12. 09, 12. 10, 12. 11, 12. 12, 12. 13, 12. 14, 12. 15 and 12. 16",
   "Checked 2026. 11. 27 · re-checked 12. 02, 12. 09, 12. 10, 12. 11, 12. 12, 12. 13, 12. 14, 12. 15, 12. 16 and 12. 17"),
  ('<a class="rot-item is-on" href="guide/tsinghua-leaders.html">\n        <span class="dd" data-date="2026-12-20"></span>\n        <span class="rot-t">Tsinghua Yau Leaders Program, second round · 20 December</span>',
   '<a class="rot-item is-on" href="guide/shsid-elementary-2027.html">\n        <span class="dd" data-date="2026-12-18"></span>\n        <span class="rot-t">SHSID Grade 1, first round closes · 18 December, 13:30</span>\n      </a>\n      <a class="rot-item" href="guide/tsinghua-leaders.html">\n        <span class="dd" data-date="2026-12-20"></span>\n        <span class="rot-t">Tsinghua Yau Leaders Program, second round · 20 December</span>'),
 ]),
]

for path, edits in KES:
    s = open(path, encoding="utf-8").read()
    for old, new in edits:
        n = s.count(old)
        if n != 1:
            print("!! %s : %d matches for %r" % (path, n, old[:60]))
            continue
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print("done", path)
