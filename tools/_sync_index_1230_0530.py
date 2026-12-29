# -*- coding: utf-8 -*-
"""2026-12-30 05:30 야간 동기화 — 3개 언어 첫 화면에 신규 2곳(카페 V6Iw/245·246) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 2건을 더해 version 을 2026-12-30b 로 올린다.

V6Iw/247(남경대 학부)·248(절강공업대 석·박사)·249(서안교통대 학부)는 기존 페이지(nju-undergrad·
zjut-grad-2027·xjtu-undergrad)와 같은 2027 요강이라 중복 페이지를 만들지 않고 기존 페이지의
카페 링크만 교체했다(uni_h.py·uni_k.py·z110.py).
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="chd-054-2027", cafe=246, order=246, date="2027-01-08",
         ko_rot="장안대 0.5+4 학부 직통", zh_rot="长安大学 0.5+4 本科直通", en_rot="Chang'an University 0.5+4 pathway",
         ko_date="2027년 1월 8일", zh_date="2027年1月8日", en_date="8 January 2027",
         ko="장안대 2027 국제학생 '0.5+4' 학부 직통 과정(교육부 직속 211·985 우세학과 혁신 플랫폼·쌍일류·시안·1학기 중국어 예과+4년 학부·예과 이수·진학 조건 충족 시 재신청 없이 학부 진학·2027년 봄학기 시작·2027-01-08 마감·만 25세 이하·고졸(예비졸업 가능)·HSK 3급 180(인문학원 4급 180)·영문 IELTS 6.0·TOEFL 80·Duolingo 100·CSCA 전원 2027-05-31까지·진학 조건 HSK 4급 180/CSCA 합격/예과 수료·위규 없음·서류 11종·신청비 400위안·예과 학비 8,000위안·학부 16,000위안/년·기숙 3,600위안/학기·7,200위안/년 선착순·예과 후 장학금)",
         zh="长安大学 2027 国际学生「0.5+4」本科直通项目（教育部直属 211·985 优势学科创新平台·双一流·西安·1 学期汉语预科+4 年本科·预科结业·达到升学条件后免申请直升本科·2027 年春季学期开始·2027-01-08 截止·25 周岁以下·高中毕业（可交预毕业证明）·HSK 3 级 180（人文学院 4 级 180）·英文 IELTS 6.0·TOEFL 80·Duolingo 100·CSCA 全员 2027-05-31 前·升学条件 HSK 4 级 180 / CSCA 合格 / 预科全部合格·无违规·材料 11 项·申请费 400 元·预科学费 8,000 元·本科 16,000 元/年·宿舍 3,600 元/学期·7,200 元/年先到先得·预科后综合评定奖学金）",
         en="Chang'an University 2027 international '0.5+4' direct bachelor's pathway (MOE-affiliated 211 · 985 Advantage Discipline Innovation Platform · Double First-Class · Xi'an · one-semester Chinese foundation + 4-year bachelor's · direct progression without a new application after the foundation · starts spring semester 2027 · closes 8 January 2027 · under 25 · senior high school graduate (provisional certificate accepted) · HSK 3 at 180 (Humanities HSK 4 at 180) · English IELTS 6.0, TOEFL 80, Duolingo 100 · CSCA for all by 31 May 2027 · progression HSK 4 at 180 / CSCA pass / foundation fully passed, no violations · 11 documents · application fee 400 RMB · foundation tuition 8,000 RMB · bachelor's 16,000 RMB a year · dormitory 3,600 RMB a semester, 7,200 RMB a year first come first served · scholarship assessed after the foundation)",
         ko_note="<b>2027-01-08 마감</b>·2027년 봄학기 1학기 예과 + 4년 학부 · <b>예과 이수·조건 충족 시 재신청 없이 학부 진학</b> · 만 25세 이하·고졸 · <b>HSK 3급 180</b>(인문학원 4급 180)·영문 IELTS 6.0·TOEFL 80·Duolingo 100 · CSCA 전원(2027-05-31) · 진학 조건 HSK 4급 180·CSCA 합격·예과 전 과정 합격 · 예과 학비 8,000위안·학부 16,000위안/년·기숙 3,600위안/학기·7,200위안/년·신청비 400위안(불환)",
         zh_note="<b>2027-01-08 截止</b>·2027 年春季 1 学期预科 + 4 年本科 · <b>预科结业·达到条件后免申请直升本科</b> · 25 周岁以下·高中毕业 · <b>HSK 3 级 180</b>（人文学院 4 级 180）·英文 IELTS 6.0·TOEFL 80·Duolingo 100 · CSCA 全员（2027-05-31）· 升学条件 HSK 4 级 180·CSCA 合格·预科全课程合格 · 预科学费 8,000 元·本科 16,000 元/年·宿舍 3,600 元/学期·7,200 元/年·申请费 400 元（不退）",
         en_note="<b>Closes 8 January 2027</b> · one-semester foundation in spring 2027 + 4-year bachelor's · <b>progression to the degree without a new application if requirements are met</b> · under 25 · senior high school graduate · <b>HSK 3 at 180</b> (Humanities HSK 4 at 180) · English IELTS 6.0 · TOEFL 80 · Duolingo 100 · CSCA for all (by 31 May 2027) · progression HSK 4 at 180 · CSCA pass · foundation fully passed · foundation tuition 8,000 RMB · bachelor's 16,000 RMB a year · dormitory 3,600 RMB a semester, 7,200 RMB a year · application fee 400 RMB (non-refundable)"),
    dict(slug="chd-undergrad-2027", cafe=245, order=245, date="2027-06-15",
         ko_rot="장안대 학부", zh_rot="长安大学 本科", en_rot="Chang'an University bachelor's",
         ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
         ko="장안대 2027 국제학생 학부(교육부 직속 211·985 우세학과 혁신 플랫폼·쌍일류·시안·4년(건축학 5년)·중문 19개 학원·영문 8개 학원·2027년 9월 입학·자비 2027-06-15 마감·CSC A 2027-05-31·B 1차 2027-02-28·2차 2027-03-31·중앙아시아 장학금 2027-03-31·일대일로 장학금 2027-05-31·총장장학금 2027-03-31·CSCA 2027-05-31까지·만 25세 이하·고졸·성적표 불합격 과목 없음·HSK 4급 180(인문학원 5급 180)·영문 IELTS 6.0·TOEFL iBT 80·Duolingo 100·전 학력 수업 언어 면제·서류 11종(여권 2028-03-01 이후·고졸 증명·성적표·어학·CSCA·학습계획 800자·체격검사표 6개월·무범죄 6개월·미성년 위탁서·자비 5만 위안 재정보증)·신청비 400위안(CSC 600위안 불환)·학비 16,000위안/년·기숙 2인실 7,200위안/년·CSC 기관코드 10710·중아시아 장학금 월 1,500위안×12개월·일대일로 1등 학비 전액·2등 50%·총장장학금 학비 25%+월 1,500위안×10개월)",
         zh="长安大学 2027 国际学生本科（教育部直属 211·985 优势学科创新平台·双一流·西安·4 年（建筑学 5 年）·中文授课 19 个学院·英文授课 8 个学院·2027 年 9 月入学·自费 2027-06-15 截止·CSC A 2027-05-31·B 第一批 2027-02-28·第二批 2027-03-31·西安市中亚国家奖学金 2027-03-31·西安市一带一路奖学金 2027-05-31·校长奖学金 2027-03-31·CSCA 2027-05-31 前·25 周岁以下·高中毕业·成绩单无不及格·HSK 4 级 180（人文学院 5 级 180）·英文 IELTS 6.0·TOEFL iBT 80·Duolingo 100·前学历授课语言免试·材料 11 项（护照 2028-03-01 后有效·高中毕业证·成绩单·语言成绩·CSCA·学习计划 800 字·《外国人体格检查记录》6 个月·无犯罪记录 6 个月·未满 18 周岁监护材料·自费 5 万元以上经济担保）·申请费 400 元（CSC 600 元不退）·学费 16,000 元/年·宿舍 2 人间 7,200 元/年·CSC 机构代码 10710·中亚国家奖学金 1,500 元/月×12 个月·一带一路奖学金 一等 学费全免·二等 50%·校长奖学金 学费 25%+1,500 元/月×10 个月）",
         en="Chang'an University 2027 international bachelor's (MOE-affiliated 211 · 985 Advantage Discipline Innovation Platform · Double First-Class · Xi'an · 4 years (architecture 5) · Chinese-taught in 19 schools, English-taught in 8 · September 2027 entry · self-funded closes 15 June 2027 · CSC Type A 31 May 2027, Type B round 1 on 28 February 2027, round 2 on 31 March 2027 · Xi'an Central Asia scholarship 31 March 2027 · Xi'an Belt and Road scholarship 31 May 2027 · President's Scholarship 31 March 2027 · CSCA by 31 May 2027 · under 25 · senior high school graduate · no failed subjects · HSK 4 at 180 (Humanities HSK 5 at 180) · English IELTS 6.0, TOEFL iBT 80, Duolingo 100 · waived if previous education taught in Chinese or English · 11 documents (passport valid beyond 1 March 2028 · diploma · transcripts · language score · CSCA · study plan 800 characters · Foreigner Physical Examination Record 6 months · non-criminal record 6 months · guardians' documents if under 18 · self-funded financial guarantee of 50,000 RMB) · application fee 400 RMB (600 RMB for CSC, non-refundable) · tuition 16,000 RMB a year · dormitory double room 7,200 RMB a year · CSC agency code 10710 · Central Asia scholarship 1,500 RMB a month for 12 months · Belt and Road scholarship first class full tuition, second class 50% · President's Scholarship 25% of tuition plus 1,500 RMB a month for 10 months)",
         ko_note="<b>자비 2027-06-15 마감</b>·2027년 9월 입학·4년(건축학 5년) · <b>중문 19개 학원·영문 8개 학원</b>·만 25세 이하·고졸 · <b>HSK 4급 180</b>(인문학원 5급 180)·영문 IELTS 6.0·TOEFL 80·Duolingo 100 · <b>CSCA 전원 필수(2027-05-31)</b> · 학비 16,000위안/년·기숙 7,200위안/년(2인실)·신청비 400위안(CSC 600위안) · CSC(B) 1차 <b>2027-02-28</b>·2차 03-31·기관 10710·중아시아 장학금 03-31·일대일로 05-31·총장장학금 03-31 · 서류 11종(여권 2028-03-01 이후·고졸 증명·성적·학습계획 800자·체격검사 6개월·무범죄·5만 위안 재정보증)",
         zh_note="<b>自费 2027-06-15 截止</b>·2027 年 9 月入学·4 年（建筑学 5 年）· <b>中文授课 19 个学院·英文授课 8 个学院</b>·25 周岁以下·高中毕业 · <b>HSK 4 级 180</b>（人文学院 5 级 180）·英文 IELTS 6.0·TOEFL 80·Duolingo 100 · <b>CSCA 全员必交（2027-05-31）</b> · 学费 16,000 元/年·宿舍 7,200 元/年（2 人间）·申请费 400 元（CSC 600 元） · CSC（B）第一批 <b>2027-02-28</b>·第二批 03-31·机构 10710·中亚国家奖学金 03-31·一带一路 05-31·校长奖学金 03-31 · 材料 11 项（护照 2028-03-01 后有效·高中毕业证·成绩单·学习计划 800 字·体格检查 6 个月·无犯罪·5 万元经济担保）",
         en_note="<b>Self-funded closes 15 June 2027</b> · September 2027 entry · 4 years (architecture 5) · <b>Chinese-taught in 19 schools · English-taught in 8</b> · under 25 · senior high school graduate · <b>HSK 4 at 180</b> (Humanities HSK 5 at 180) · English IELTS 6.0 · TOEFL 80 · Duolingo 100 · <b>CSCA for all (by 31 May 2027)</b> · tuition 16,000 RMB a year · dormitory 7,200 RMB a year (double room) · application fee 400 RMB (600 for CSC) · CSC (Type B) round 1 <b>28 February 2027</b>, round 2 31 March · agency 10710 · Xi'an Central Asia scholarship 31 March · Belt and Road 31 May · President's Scholarship 31 March · 11 documents (passport beyond 1 March 2028 · diploma · transcripts · study plan 800 characters · medical record 6 months · non-criminal record · financial guarantee 50,000 RMB)"),
]

U = []

SHORT = {
    'chd-054-2027': ('장안대 0.5+4 학부 직통', '长安大学 0.5+4 本科直通', "Chang'an 0.5+4 bachelor's pathway"),
    'chd-undergrad-2027': ('장안대 학부', '长安大学 本科', "Chang'an University bachelor's"),
}

DATED = sorted(S, key=lambda x: x['order'])
ALL = sorted(S + U, key=lambda x: x['order'])


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in DATED if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko todo', len(todo))
    if todo:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">' % s['cafe'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s 마감 · %s</span>' % (esc_text(s['ko_rot']), esc_text(s['ko_date'])),
                '      </a>',
            ]
        insert_after_last_anchor(lines, 'class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/', rot)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in ALL:
        marker = 'uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']
        if marker in txt:
            continue
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
            '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
            '          </tr>',
        ]
        add_n += 1
    print('ko rows add', add_n)
    if rows:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- zh ----------
    path = os.path.join(ROOT, 'zh', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in DATED if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
    print('zh todo', len(todo))
    if todo:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="guide/%s.html">' % s['slug'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s截止 · %s</span>' % (esc_text(s['zh_rot']), esc_text(s['zh_date'])),
                '      </a>',
            ]
        insert_after_last_anchor(lines, 'class="rot-item" href="guide/', rot)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    print('zh eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    print('zh cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in ALL:
        marker = 'uni-link" href="guide/%s.html"' % s['slug']
        if marker in txt:
            continue
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
            '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
            '          </tr>',
        ]
        add_n += 1
    print('zh rows add', add_n)
    if rows:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- en ----------
    path = os.path.join(ROOT, 'en', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in DATED if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
    print('en todo', len(todo))
    if todo:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="guide/%s.html">' % s['slug'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s closes · %s</span>' % (esc_text(s['en_rot']), esc_text(s['en_date'])),
                '      </a>',
            ]
        insert_after_last_anchor(lines, 'class="rot-item" href="guide/', rot)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    print('en eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    print('en cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in ALL:
        marker = 'uni-link" href="guide/%s.html"' % s['slug']
        if marker in txt:
            continue
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
            '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
            '          </tr>',
        ]
        add_n += 1
    print('en rows add', add_n)
    if rows:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    TODAY = '2026-12-30'
    before = len(d['items'])
    kept = [it for it in d['items'] if it.get('date', '') >= TODAY]
    removed = before - len(kept)
    d['items'] = kept
    slugs = {it.get('slug') for it in d['items']}
    add = []
    for s in DATED:
        if s['slug'] in slugs:
            continue
        k, z, e = SHORT[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
    if add or removed:
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-30b'
        d['updated'] = '2026-12-30 05:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
