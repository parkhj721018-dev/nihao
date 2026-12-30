# -*- coding: utf-8 -*-
"""2026-12-31 07:30 야간 동기화 — 3개 언어 첫 화면에 신규 2곳(카페 V6Iw/286·287) 반영.

· 286 海南大学 2027-2028 海南省政府国际学生奖学金 → hainanu-pgss-2027 (scholarship, 2027-05-01)
· 287 江南大学 2027 春季汉语进修 → jiangnan-language-2027 (course, 2027-01-08)

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 2건을 더해 version 을 2026-12-31b 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="jiangnan-language-2027", cafe=287, order=151, date="2027-01-08",
         ko_rot="강남대 2027 봄 중국어 연수", zh_rot="江南大学 2027 春季汉语进修", en_rot="Jiangnan University Spring 2027 Chinese Language",
         ko_date="2027년 1월 8일", zh_date="2027年1月8日", en_date="8 January 2027",
         ko="강남대학교 2027 봄 중국어 연수(비학위·인문학원·2027-01-08 마감·2027-03-01 개강·2월 25~26일 등록·영기점·초급·중급·중상급·고급 5단계·1학기 16주(7월 7일까지)·1년 과정 2028년 1월 7일까지·월~금 오전 8:50~12:05·주당 핵심 12시간+선택 4~7시간·학비 1학기 7,000위안·1년 14,000위안·단기 월 3,000위안·신청비 400위안 불환·보험 학기 400위안·만 18~50세·HSK 없이 지원·서류 8종·온라인 신청 후 1개월 내 합격 통지·JW202/DQ·X 학습비자·비자 거절 전액 환불·등록 2주 내 50% 환불)",
         zh="江南大学 2027 年春季汉语进修（非学历·人文学院·2027-01-08 截止·2027-03-01 开课·2027-02-25~26 注册·零起点·初级·中级·中高级·高级 5 个等级·一学期 16 周至 7 月 7 日·一年课程至 2028-01-07·周一至周五 8:50~12:05·每周核心 12 小时+选修 4~7 小时·学费一学期 7,000 元·一年 14,000 元·短期 3,000 元/月·报名费 400 元不退·保险费 400 元/学期·18~50 周岁·不要求 HSK·材料 8 项·在线申请后 1 个月内发录取通知书·JW202/DQ·X 学习签证·拒签全退·注册 2 周内退 50%）",
         en="Jiangnan University Spring 2027 Chinese Language Programme (non-degree · School of Humanities · closes 8 January 2027 · starts 1 March 2027 · registration 25–26 February · five levels from beginner to advanced · 16 weeks a semester to 7 July · one-year track to 7 January 2028 · Monday–Friday 8:50–12:05 · 12 core hours + 4–7 elective hours a week · tuition 7,000 RMB a semester or 14,000 a year · short-term 3,000 RMB a month · application fee 400 RMB non-refundable · insurance 400 RMB a semester · aged 18–50 · no HSK required · 8 documents · electronic admission notice within one month of applying · JW202/DQ · X student visa · full refund if visa refused · 50% within 2 weeks of registration)",
         ko_note="<b>2027-01-08 마감</b>·2027-03-01 개강·2월 25~26일 등록 · 5단계(영기점~고급)·16주 · <b>월~금 오전</b> 주당 핵심 12시간+선택 4~7시간 · <b>학비 7,000위안/학기</b>·1년 14,000위안 · 신청비 400위안 불환·보험 400위안/학기 · <b>만 18~50세·HSK 없이 지원</b> · 서류 8종 · 온라인 신청 후 1개월 내 합격 통지",
         zh_note="<b>2027-01-08 截止</b>·2027-03-01 开课·2 月 25~26 日注册 · 5 个等级（零起点~高级）·16 周 · <b>周一至周五上午</b> 每周核心 12 小时+选修 4~7 小时 · <b>学费 7,000 元/学期</b>·一年 14,000 元 · 报名费 400 元不退·保险费 400 元/学期 · <b>18~50 周岁·不要求 HSK</b> · 材料 8 项 · 在线申请后 1 个月内发录取通知书",
         en_note="<b>Closes 8 Jan 2027</b> · starts 1 Mar 2027, registration 25–26 Feb · five levels (beginner–advanced) · 16 weeks · <b>weekday mornings</b>, 12 core hours + 4–7 elective hours a week · <b>tuition 7,000 RMB a semester</b>, 14,000 a year · application fee 400 RMB non-refundable, insurance 400 RMB a semester · <b>aged 18–50, no HSK required</b> · 8 documents · admission notice within one month of applying"),
    dict(slug="hainanu-pgss-2027", cafe=286, order=188, date="2027-05-01",
         ko_rot="하이난대 하이난성 정부장학금", zh_rot="海南大学 海南省政府国际学生奖学金", en_rot="Hainan University Hainan Provincial Government Scholarship",
         ko_date="2027년 5월 1일", zh_date="2027年5月1日", en_date="1 May 2027",
         ko="하이난대학교 2027-2028 하이난성 정부 국제학생 장학금(211·쌍일류·2027-05-01 마감·학부·석사·박사·원칙상 신입생·전액: 열대권 대학연맹 프로젝트—학비·생활비·종합의료보험·교내 숙소·부분: 대학 자체 모집·하이난-아세안 유학생 장학금—학비·보험·숙소·학부 만 30·석사 만 35·박사 만 40세 이하·중문 HSK 4급 180(인문학원 석사 6급 180)·영문 IELTS 6.0(단과 6.0)·TOEFL 560·인터넷 78·어학 성적 2025년 5월 이후·서류 11종·여권 2028년 3월 이후·학습계획 1,000~1,500자·추천서 2통·체검 6개월·무범죄 6개월·학부 CSCA 필수·하이난대 국제학생 서비스 플랫폼 신청·7월 합격 통지·JW202·8~9월 입학·매년 연도 평가)",
         zh="海南大学 2027-2028 年海南省政府国际学生奖学金（211·双一流·2027-05-01 截止·本科·硕士·博士·原则上新生·全额：热带地区大学联盟项目—学费·生活费·综合医疗保险·校内住宿·部分：学校自设项目·海南—东盟留学生奖学金—学费·保险·校内住宿·本科 30·硕士 35·博士 40 周岁以下·中文 HSK 4 级 180（人文学院硕士 6 级 180）·英文 IELTS 6.0（单项 6.0）·TOEFL 560·网考 78·语言成绩 2025 年 5 月以后·材料 11 项·护照 2028 年 3 月之后·学习计划 1,000~1,500 字·推荐信 2 封·体检表 6 个月·无犯罪 6 个月·本科须 CSCA·海南大学国际学生服务平台申请·7 月录取通知书·JW202·8~9 月入学·每年年度评审）",
         en="Hainan University 2027–2028 Hainan Provincial Government Scholarship for International Students (211 · Double First-Class · closes 1 May 2027 · bachelor's, master's and PhD · in principle new students · full: Tropical Universities Alliance project — tuition, stipend, comprehensive medical insurance and on-campus accommodation · partial: university projects and Hainan–ASEAN scholarship — tuition, insurance and accommodation · bachelor's under 30, master's under 35, PhD under 40 · Chinese HSK Level 4 at 180 (Humanities master's Level 6 at 180) · English IELTS 6.0 (no band below 6.0), TOEFL 560 / internet 78 · language scores after May 2025 · 11 documents · passport beyond March 2028 · study plan 1,000–1,500 characters · two recommendation letters · medical form 6 months · non-criminal record 6 months · CSCA required for bachelor's · apply on the Hainan University international student service platform · admission notice and JW202 in July · enrolment August–September · annual review)",
         ko_note="<b>2027-05-01 마감</b>·211·쌍일류 · <b>학부·석·박(원칙상 신입생)</b> · <b>전액</b> 학비·생활비·보험·교내 숙소(열대권 대학연맹 프로젝트) / <b>부분</b> 학비·보험·숙소(자체 모집·하이난-아세안) · <b>학부 30·석사 35·박사 40세 이하</b> · 중문 <b>HSK 4급 180</b>(인문학원 석사 6급 180)·영문 IELTS 6.0·TOEFL 560·78 · 서류 11종·<b>학부 CSCA</b>·여권 2028-03 이후 · 7월 결과·JW202·8~9월 입학 · 매년 연도 평가",
         zh_note="<b>2027-05-01 截止</b>·211·双一流 · <b>本科·硕士·博士（原则上新生）</b> · <b>全额</b> 学费·生活费·保险·校内住宿（热带地区大学联盟项目） / <b>部分</b> 学费·保险·住宿（自设项目·海南—东盟） · <b>本科 30·硕士 35·博士 40 周岁以下</b> · 中文 <b>HSK 4 级 180</b>（人文学院硕士 6 级 180）·英文 IELTS 6.0·TOEFL 560·78 · 材料 11 项·<b>本科 CSCA</b>·护照 2028-03 之后 · 7 月结果·JW202·8~9 月入学 · 每年年度评审",
         en_note="<b>Closes 1 May 2027</b> · 211 · Double First-Class · <b>bachelor's, master's and PhD (in principle new students)</b> · <b>full</b>: tuition, stipend, insurance, on-campus accommodation (Tropical Universities Alliance) / <b>partial</b>: tuition, insurance, accommodation (university projects, Hainan–ASEAN) · <b>bachelor's under 30, master's under 35, PhD under 40</b> · Chinese <b>HSK Level 4 at 180</b> (Humanities master's Level 6 at 180) · English IELTS 6.0, TOEFL 560/78 · 11 documents · <b>CSCA for bachelor's</b> · passport beyond March 2028 · result July, JW202, enrolment August–September · annual review"),
]

SHORT = {
    'hainanu-pgss-2027': ('하이난대 하이난성 정부장학금', '海南大学 海南省政府国际学生奖学金', 'Hainan University Hainan Provincial Government Scholarship'),
    'jiangnan-language-2027': ('강남대 2027 봄 중국어 연수', '江南大学 2027 春季汉语进修', 'Jiangnan University Spring 2027 Chinese Language'),
}

DATED = sorted(S, key=lambda x: x['order'])
ALL = DATED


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
        disp = s.get('date_ko') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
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
        disp = s.get('date_zh') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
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
        disp = s.get('date_en') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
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
    TODAY = '2026-12-31'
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
        d['version'] = '2026-12-31b'
        d['updated'] = '2026-12-31 07:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
