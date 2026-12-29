# -*- coding: utf-8 -*-
"""2026-12-30 07:30 야간 동기화 — 3개 언어 첫 화면에 신규 2곳(카페 V6Iw/251·252) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 2건을 더해 version 을 2026-12-30c 로 올린다.

V6Iw/250(서안교통대 대학원)은 기존 페이지(xjtu-grad-2027)와 같은 2027 요강이라
새 페이지를 만들지 않고 기존 페이지의 카페 링크만 교체했다(uni_z35.py).
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="sysu-mia-2027", cafe=251, order=251, date="2027-02-22",
         ko_rot="중산대 국제사무 석사 MIA", zh_rot="中山大学 国际事务硕士 MIA", en_rot="Sun Yat-sen University MIA",
         ko_date="2027년 2월 22일", zh_date="2027年2月22日", en_date="22 February 2027",
         ko="중산대 2027 국제사무 전공석사(MIA·국제관계학원·주하이 캠퍼스·전일제 2년·전 과목 영어 수업·1차 2027-02-22·2차 2027-04-30 마감·학사 학위·IELTS Academic 6.0(단과 5.5)·TOEFL iBT 72(단과 15)·영어 수업 학력 면제·HSK 불요·서류 9종(여권 2027-12-01 이후·학위증+인증·성적표·영어 성적·추천서 2통·학습연구계획 1,500자·체격검사 6개월·무범죄 6개월·보조)·신청비 400위안(불환·미납 시 무효)·학비 연 30,000위안(2년 60,000위안)·5개 트랙(글로벌 거버넌스·국제 비즈니스 협상·국제법·국제 커뮤니케이션·해상 실크로드)·1924년 설립·211·985·쌍일류·11개 쌍일류 학과·재학생 약 7만 명·국제학생 약 500명·장학금은 외국인유학생사무실 별도 안내)",
         zh="中山大学 2027 国际事务专业硕士（MIA）（国际关系学院·珠海校区·全日制 2 年·全英文授课·第 1 批 2027-02-22·第 2 批 2027-04-30 截止·学士学位·IELTS Academic 6.0（单项 5.5）或 TOEFL iBT 72（单项 15）·全英文学历可免·材料 9 项（护照 2027-12-01 后有效·学位证及认证报告·本科成绩单·英语成绩·推荐信 2 封·学习研究计划约 1,500 字·《外国人体格检查记录》6 个月·无犯罪记录证明·辅助材料）·申请费 400 元（不退·不缴无效）·学费 30,000 元/年（2 年 60,000 元）·5 个方向（全球治理与国际组织·国际商务谈判与海外利益保护·国际法与领土争端·国际传播与国际话语·海上丝绸之路沿线国研究）·1924 年创办·211·985·双一流·11 个双一流学科·在校生约 7 万人·国际学生约 500 人·奖学金按外国留学生办公室项目另行公布）",
         en="Sun Yat-sen University 2027 Master of International Affairs (MIA) (School of International Relations · Zhuhai campus · full-time 2 years · taught entirely in English · round 1 closes 22 February 2027, round 2 closes 30 April 2027 · bachelor's degree · IELTS Academic 6.0 (no band under 5.5) or TOEFL iBT 72 (no section under 15), waived for English-taught degrees · 9 documents (passport valid beyond 1 December 2027 · degree certificate and verification report · undergraduate transcript · English score · two recommendation letters · study and research plan of about 1,500 characters · Foreigner Physical Examination Record 6 months · non-criminal record · supporting documents) · application fee 400 RMB (non-refundable, application invalid without payment) · tuition 30,000 RMB a year (60,000 RMB for two years) · 5 tracks (global governance and international organisations · international business negotiation and protection of overseas interests · international law and territorial disputes · international communication and discourse · studies of Maritime Silk Road countries) · founded 1924 · 211 · 985 · Double First-Class · 11 Double First-Class disciplines · about 70,000 students · about 500 international students · scholarships announced separately by the Office for International Students)",
         ko_note="<b>1차 2027-02-22 · 2차 2027-04-30 마감</b>·국제관계학원 주하이 캠퍼스·전일제 2년·<b>전 과목 영어 수업</b> · 학사 학위·<b>IELTS Academic 6.0(단과 5.5)·TOEFL iBT 72(단과 15)</b>·영어 수업 학력 면제·HSK 불요 · 5개 트랙(글로벌 거버넌스·국제 비즈니스 협상·국제법·국제 커뮤니케이션·해상 실크로드) · 학비 30,000위안/년(2년 60,000위안)·신청비 400위안(불환)",
         zh_note="<b>第 1 批 2027-02-22 · 第 2 批 2027-04-30 截止</b>·国际关系学院珠海校区·全日制 2 年·<b>全英文授课</b> · 学士学位·<b>IELTS Academic 6.0（单项 5.5）·TOEFL iBT 72（单项 15）</b>·全英文学历可免·无需 HSK · 5 个方向（全球治理与国际组织·国际商务谈判与海外利益保护·国际法与领土争端·国际传播与国际话语·海上丝绸之路沿线国研究） · 学费 30,000 元/年（2 年 60,000 元）·申请费 400 元（不退）",
         en_note="<b>Round 1 closes 22 February 2027 · round 2 closes 30 April 2027</b> · School of International Relations, Zhuhai campus · full-time 2 years · <b>taught entirely in English</b> · bachelor's degree · <b>IELTS Academic 6.0 (no band under 5.5) · TOEFL iBT 72 (no section under 15)</b> · waived for English-taught degrees · no HSK required · 5 tracks (global governance and international organisations · international business negotiation and protection of overseas interests · international law and territorial disputes · international communication and discourse · studies of Maritime Silk Road countries) · tuition 30,000 RMB a year (60,000 RMB for two years) · application fee 400 RMB (non-refundable)"),
    dict(slug="tsinghua-sem-2027", cafe=252, order=252, date="2027-02-26",
         ko_rot="칭화대 경제관리학원 석사", zh_rot="清华大学 经济管理学院 硕士", en_rot="Tsinghua SEM master's",
         ko_date="2027년 2월 26일", zh_date="2027年2月26日", en_date="26 February 2027",
         ko="칭화대 경제관리학원 2027 국제학생 석사(금융석사 MoF·경영석사 MiM·칭화-컬럼비아 비즈니스 분석 복수석사 TCMiBA·2027-02-26 17:00 마감·선전국제대학원 금융석사 3차 2027-05-15 17:00·학사 학위·HSK 5급 180·원 중국 국적자는 외국 국적 취득 6년 이상·금융석사 전 과정 198,000위안·경영석사 연 30,000위안·TCMiBA 칭화 연 30,000위안+컬럼비아 학비·신청비 800위안·보험 800위안/년·기숙 2인실 하루 40위안·3인실 30위안·서류 9종(개인 진술·이력서 중·영 각 1부, 학위·인증, 성적, HSK, 추천서 2~3통, 여권, 국적 신분 자료)·중국정부·베이징시·프로그램 장학금·1984년 설립·AACSB·EQUIS·국제학생 406명)",
         zh="清华大学经济管理学院 2027 国际学生硕士（金融硕士 MoF·管理硕士 MiM·清华-哥伦比亚商务分析双硕士 TCMiBA·2027-02-26 17:00 截止·深圳国际研究生院金融硕士第 3 批 2027-05-15 17:00 截止·学士学位·HSK 5 级 180·原中国国籍者须取得外国国籍 6 年以上·金融硕士全程 198,000 元·管理硕士 30,000 元/年·TCMiBA 清华 30,000 元/年 + 哥伦比亚大学学费·申请费 800 元·保险费 800 元/年·宿舍 2 人间 40 元/床/日·3 人间 30 元/床/日·材料 9 项（个人陈述·简历中英文各一份、学位证与认证报告、成绩单、HSK、推荐信 2~3 封、护照、国籍身份材料）·中国政府奖学金·北京市奖学金·项目奖学金·1984 年建院·AACSB·EQUIS·国际学生 406 人）",
         en="Tsinghua University School of Economics and Management 2027 international master's (Master of Finance MoF · Master in Management MiM · Tsinghua–Columbia double master's in business analytics TCMiBA · closes 26 February 2027 at 17:00 · Shenzhen International Graduate School finance round 3 closes 15 May 2027 at 17:00 · bachelor's degree · HSK level 5 at 180 · former Chinese nationals: foreign nationality for 6+ years · Master of Finance 198,000 RMB in total · MiM 30,000 RMB a year · TCMiBA 30,000 RMB a year at Tsinghua plus Columbia tuition · application fee 800 RMB · insurance 800 RMB a year · dormitory 40 RMB per bed per day (double room), 30 RMB (triple room) · 9 documents (personal statement and CV in Chinese and English, degree certificate and verification report, transcript, HSK, 2–3 recommendation letters, passport, nationality documents) · Chinese Government, Beijing Municipal and programme scholarships · founded 1984 · AACSB · EQUIS · 406 international students)",
         ko_note="<b>2027-02-26 17:00 마감</b>·금융석사(MoF)·경영석사(MiM)·TCMiBA·선전국제대학원 금융석사 3차 <b>2027-05-15 17:00</b> · 학사 학위·<b>HSK 5급 180</b>·원 중국 국적자는 외국 국적 6년 이상 · 금융석사 전 과정 198,000위안·경영석사 연 30,000위안·TCMiBA 칭화 연 30,000위안+컬럼비아 학비 · 신청비 800위안·보험 800위안/년·기숙 2인실 40위안·3인실 30위안/베드/일 · 서류 9종(개인 진술·이력서 중·영, 추천서 2~3통, HSK 5급 180)",
         zh_note="<b>2027-02-26 17:00 截止</b>·金融硕士（MoF）·管理硕士（MiM）·TCMiBA·深圳国际研究生院金融硕士第 3 批 <b>2027-05-15 17:00</b> · 学士学位·<b>HSK 5 级 180</b>·原中国国籍者须外国国籍 6 年以上 · 金融硕士全程 198,000 元·管理硕士 30,000 元/年·TCMiBA 清华 30,000 元/年 + 哥伦比亚学费 · 申请费 800 元·保险 800 元/年·宿舍 2 人间 40 元/床/日·3 人间 30 元/床/日 · 材料 9 项（个人陈述·简历中英文·推荐信 2~3 封·HSK 5 级 180）",
         en_note="<b>Closes 26 February 2027 at 17:00</b> · MoF · MiM · TCMiBA · Shenzhen International Graduate School finance round 3 <b>15 May 2027 at 17:00</b> · bachelor's degree · <b>HSK level 5 at 180</b> · former Chinese nationals: foreign nationality 6+ years · MoF 198,000 RMB in total · MiM 30,000 RMB a year · TCMiBA 30,000 RMB a year at Tsinghua plus Columbia tuition · application fee 800 RMB · insurance 800 RMB a year · dormitory 40 RMB (double room) or 30 RMB (triple room) per bed per day · 9 documents (personal statement and CV in Chinese and English, 2–3 recommendation letters, HSK level 5 at 180)"),
]

U = []

SHORT = {
    'sysu-mia-2027': ('중산대 국제사무 석사 MIA', '中山大学 国际事务硕士 MIA', 'Sun Yat-sen University MIA'),
    'tsinghua-sem-2027': ('칭화대 경제관리학원 석사', '清华大学 经济管理学院 硕士', "Tsinghua SEM master's"),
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
        d['version'] = '2026-12-30c'
        d['updated'] = '2026-12-30 07:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
