# -*- coding: utf-8 -*-
"""2026-12-31 13:00 동기화 — 3개 언어 첫 화면에 신규 2곳(카페 V6Iw/293·294) 반영.

· 293 上海交通大学 2027 暑期汉语项目 → sjtu-summer-2027 (course, 2027-05-15)
· 294 北京科技大学 2027 鼎新奖学金 → ustb-dingxin-2027 (scholarship, 2027-04-30)

더불어 재발행분 3편(292·295·296)의 카페 직링크를 첫 화면에서 교체한다
(Oul3/957 → V6Iw/292 · Oul3/1043 → V6Iw/295 · Oul2/829 → V6Iw/296).
deadline_banner.json 에 신규 2건을 더해 version 을 2026-12-31d 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)


S = [
    dict(slug="ustb-dingxin-2027", cafe=294, order=190, date="2027-04-30",
         ko_rot="북경과기대 2027 딩신장학금", zh_rot="北京科技大学 2027 年鼎新奖学金", en_rot="USTB 2027 Dingxin Scholarship",
         ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
         ko="북경과기대학교 2027 국제학생 딩신(鼎新)장학금(교내 장학금·학부·석·박 신입·2027-04-30 마감·2027년 9월 입학·전액=학비·교내 기숙사비·생활비·종합 의료보험/부분=1개 이상·기간 학부 4년·석 2~3년·박 4년·매년 심사·나이 학부 만 30·석 만 40·박 만 45세 이하·중문 학부 HSK 4급·석박 HSK 5급·영문 학부 IELTS 5.5·TOEFL 70·석박 IELTS 6.0·TOEFL 80·학부 CSCA 필수·신청비 600위안 불환·학비 학부 23,300·석 31,600~37,600·박 41,600~47,600위안/년·기숙 2인 1,500·4인 750위안/월·보험 800위안/년·서류 12종·석박은 CSC 고수평 우선 신청 시 딩신 심사 기회)",
         zh="北京科技大学 2027 年国际学生鼎新奖学金（校内奖学金·本科·硕士·博士新生·2027-04-30 截止·2027 年 9 月入学·全额=学费·校内宿舍费·生活费·综合医疗保险/部分=其中一项以上·期间 本科 4 年·硕士 2~3 年·博士 4 年·每年评审·年龄 本科 30·硕士 40·博士 45 周岁以下·中文授课 本科 HSK 4 级·硕士博士 HSK 5 级·英文授课 本科 IELTS 5.5·TOEFL 70·硕博 IELTS 6.0·TOEFL 80·本科 CSCA 必交·报名费 600 元不退·学费 本科 23,300·硕士 31,600~37,600·博士 41,600~47,600 元/年·宿舍 双人间 1,500·四人间 750 元/月·保险 800 元/年·材料 12 项·硕士博士先申请 CSC 高水平可同时获得鼎新评审机会）",
         en="University of Science and Technology Beijing 2027 Dingxin Scholarship for international students (a university award · new bachelor's, master's and PhD students · closes 30 April 2027 · entry September 2027 · full = tuition, on-campus housing, stipend and comprehensive medical insurance / partial = one or more of these · bachelor's four years, master's two to three, PhD four · annual review · under 30, under 40 and under 45 · HSK Level 4 for bachelor's and Level 5 for master's and PhD in Chinese-taught tracks · IELTS 5.5 or TOEFL 70 for bachelor's, IELTS 6.0 or TOEFL 80 for master's and PhD in English-taught · CSCA required for bachelor's · 600 RMB non-refundable application fee · tuition 23,300 bachelor's, 31,600-37,600 master's, 41,600-47,600 PhD RMB a year · housing 1,500 twin or 750 four-bed RMB a month · insurance 800 RMB a year · 12 documents · master's and PhD applicants who first apply for CSC High-Level also get a Dingxin review)",
         ko_note="<b>2027-04-30 마감</b>·2027-09 입학 · <b>학부·석·박 신입</b> 교내 장학금 · <b>전액</b>=학비·교내 기숙사비·생활비·보험 / 부분=1개 이상 · <b>학부 4년·석 2~3년·박 4년</b>·매년 심사 · <b>만 30·40·45세 이하</b> · 중문 학부 HSK 4급·석박 HSK 5급 · 영문 학부 IELTS 5.5·석박 IELTS 6.0 · <b>학부 CSCA 필수</b> · 신청비 600위안 불환 · 학비 학부 23,300·석 31,600~37,600·박 41,600~47,600위안/년 · 서류 12종",
         zh_note="<b>2027-04-30 截止</b>·2027-09 入学 · <b>本科·硕士·博士新生</b>校内奖学金 · <b>全额</b>=学费·校内宿舍费·生活费·保险 / 部分=一项以上 · <b>本科 4 年·硕士 2~3 年·博士 4 年</b>·每年评审 · <b>30·40·45 周岁以下</b> · 中文授课 本科 HSK 4 级·硕博 HSK 5 级 · 英文授课 本科 IELTS 5.5·硕博 IELTS 6.0 · <b>本科 CSCA 必交</b> · 报名费 600 元不退 · 学费 本科 23,300·硕士 31,600~37,600·博士 41,600~47,600 元/年 · 材料 12 项",
         en_note="<b>Closes 30 April 2027</b> · entry September 2027 · <b>new bachelor's, master's and PhD students</b>, a university award · <b>full</b> = tuition, on-campus housing, stipend and insurance / partial = one or more · <b>four, two to three and four years</b>, annual review · <b>under 30, 40 and 45</b> · HSK Level 4 (bachelor's) and Level 5 (master's, PhD) · IELTS 5.5 or TOEFL 70 for bachelor's, IELTS 6.0 or TOEFL 80 for master's and PhD · <b>CSCA required for bachelor's</b> · 600 RMB non-refundable fee · tuition 23,300 / 31,600-37,600 / 41,600-47,600 RMB a year · 12 documents"),
    dict(slug="sjtu-summer-2027", cafe=293, order=155, date="2027-05-15",
         ko_rot="상해교통대 2027 여름 중국어 연수", zh_rot="上海交通大学 2027 年暑期汉语项目", en_rot="SJTU 2027 Summer Chinese Programme",
         ko_date="2027년 5월 15일", zh_date="2027年5月15日", en_date="15 May 2027",
         ko="상해교통대학교 2027 여름 중국어 연수(인문학원·서휘캠퍼스·2027-07-05~07-30 4주·2027-05-15 마감·월~금 08:20~11:40 하루 4교시(45분)·학비 5,000위안·등록비 450위안 불환·선택과목 1개 포함(서예·태극권·한자)·보험 1개월 160위안·만 18~55세·학력 요건 없음·12명 이상 개강·반 평균 20명·4단계 속성반(입문·기초·제고·중고급)+비즈니스 중국어반·입학일 분반시험·서류 2종(여권·증명사진)+비자 사본·X1·X2 또는 거류허가 필요·기숙사 미제공·결업증서·성적증명·985·쌍일류)",
         zh="上海交通大学 2027 年暑期汉语项目（人文学院·徐汇校区·2027-07-05~07-30 共 4 周·2027-05-15 截止·周一至周五 08:20~11:40 每天 4 课时（45 分钟）·学费 5,000 元·报名费 450 元不退·含选修 1 门（书法·太极拳·汉字）·保险 1 个月 160 元·18~55 周岁·无学历要求·12 人以上开班·班均 20 人·4 个等级速成班（入门·基础·提高·中高级）+商务汉语班·报名当天分班考试·材料 2 项（护照·证件照）+签证副本·须 X1·X2 或居留许可·不提供宿舍·结业证书·成绩证明·985·双一流）",
         en="Shanghai Jiao Tong University 2027 Summer Chinese Programme (School of Humanities · Xuhui campus · 5-30 July 2027, four weeks · closes 15 May 2027 · Monday to Friday 08:20-11:40, four 45-minute periods a day · tuition 5,000 RMB · 450 RMB non-refundable registration fee · one elective included (calligraphy, tai chi, Chinese characters) · insurance 160 RMB a month · aged 18-55 · no education requirement · opens with 12 students, about 20 a class · four intensive levels (beginner, elementary, intermediate, upper-intermediate) plus business Chinese · placement test on registration day · 2 documents (passport, photo) plus a visa copy · an X1, X2 or residence permit is required · no dormitory · completion certificate and transcript · 985 · Double First-Class)",
         ko_note="<b>2027-05-15 마감</b>·<b>2027-07-05~07-30 4주</b>·서휘캠퍼스 · <b>월~금 08:20~11:40 하루 4교시</b> · <b>학비 5,000위안</b>·등록비 450위안 불환·선택 1개 포함 · <b>만 18~55세</b>·학력 요건 없음·<b>12명 이상 개강</b> · 4단계 속성반+비즈니스 중국어반 · 서류 2종 · X1·X2 또는 거류허가 · <b>기숙사 미제공</b>",
         zh_note="<b>2027-05-15 截止</b>·<b>2027-07-05~07-30 共 4 周</b>·徐汇校区 · <b>周一至周五 08:20~11:40 每天 4 课时</b> · <b>学费 5,000 元</b>·报名费 450 元不退·含选修 1 门 · <b>18~55 周岁</b>·无学历要求·<b>12 人以上开班</b> · 4 个等级速成班+商务汉语班 · 材料 2 项 · X1·X2 或居留许可 · <b>不提供宿舍</b>",
         en_note="<b>Closes 15 May 2027</b> · <b>5-30 July 2027, four weeks</b>, Xuhui campus · <b>Monday to Friday 08:20-11:40, four periods a day</b> · <b>tuition 5,000 RMB</b>, 450 RMB non-refundable fee, one elective included · <b>aged 18-55</b>, no education requirement, <b>opens with 12 students</b> · four intensive levels plus business Chinese · 2 documents · X1, X2 or residence permit · <b>no dormitory</b>"),
]

SHORT = {
    'ustb-dingxin-2027': ('북경과기대 2027 딩신장학금', '北京科技大学 2027 年鼎新奖学金', 'USTB 2027 Dingxin Scholarship'),
    'sjtu-summer-2027': ('상해교통대 2027 여름 중국어 연수', '上海交通大学 2027 年暑期汉语项目', 'SJTU 2027 Summer Chinese Programme'),
}

# 재발행분 3편 — 첫 화면 카페 직링크만 최신 글로 교체
REPLACE = [
    ('https://cafe.daum.net/nihaoabroad/Oul3/957', 'https://cafe.daum.net/nihaoabroad/V6Iw/292'),
    ('https://cafe.daum.net/nihaoabroad/Oul3/1043', 'https://cafe.daum.net/nihaoabroad/V6Iw/295'),
    ('https://cafe.daum.net/nihaoabroad/Oul2/829', 'https://cafe.daum.net/nihaoabroad/V6Iw/296'),
]

DATED = sorted(S, key=lambda x: x['date'])
ALL = DATED


def main():
    # ---------- 카페 직링크 교체(3개 언어) ----------
    for rel in ('index.html', os.path.join('zh', 'index.html'), os.path.join('en', 'index.html')):
        path = os.path.join(ROOT, rel)
        txt = open(path, encoding='utf-8').read()
        n = 0
        for old, new in REPLACE:
            c = txt.count(old)
            if c:
                txt = txt.replace(old, new)
                n += c
        open(path, 'w', encoding='utf-8').write(txt)
        print(rel, 'cafe links replaced', n)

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
        disp = '%s. %s. %s' % (y, m, d)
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

    # ---------- zh / en ----------
    for lang, rot_word, date_word in (
        ('zh', '截止', '截止'),
        ('en', 'closes', 'closes'),
    ):
        path = os.path.join(ROOT, lang, 'index.html')
        lines = open(path, encoding='utf-8').read().split('\n')
        txt = '\n'.join(lines)
        todo = [s for s in DATED if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
        print(lang, 'todo', len(todo))
        if todo:
            rot = []
            for s in todo:
                if lang == 'zh':
                    label = '%s截止 · %s' % (esc_text(s['zh_rot']), esc_text(s['zh_date']))
                else:
                    label = '%s closes · %s' % (esc_text(s['en_rot']), esc_text(s['en_date']))
                rot += [
                    '      <a class="rot-item" href="guide/%s.html">' % s['slug'],
                    '        <span class="dd" data-date="%s"></span>' % s['date'],
                    '        <span class="rot-t">%s</span>' % label,
                    '      </a>',
                ]
            insert_after_last_anchor(lines, 'class="rot-item" href="guide/', rot)
        txt = '\n'.join(lines)
        if lang == 'zh':
            needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
            eyebrow = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>'
            cc = '        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>'
            uni = '<td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>'
            datelabel = '最早截止的一轮'
            date2 = '自费·普通申请'
            notelabel = '备注'
            rotname = 'zh_rot'
        else:
            needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
            eyebrow = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>'
            cc = '        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>'
            uni = '<td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>'
            datelabel = 'First round to close'
            date2 = 'Self-funded · general'
            notelabel = 'Notes'
            rotname = 'en_rot'
        todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">%s · <a href="guide/%s.html"' % ('你好留学 1999' if lang == 'zh' else 'NIHAO STUDY ABROAD 1999', s['slug'])) not in txt]
        print(lang, 'eyebrow todo', len(todo))
        if todo:
            insert_after_last_line_with(lines, needle, [eyebrow % (s['slug'], esc_text(s[rotname])) for s in todo])
        txt = '\n'.join(lines)
        todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
        print(lang, 'cc todo', len(todo))
        if todo:
            insert_after_last_line_with(lines, '<a class="cc-link cc-link-ext" href="guide/',
                                        [cc % (s['slug'], esc_text(s[rotname])) for s in todo])
        txt = '\n'.join(lines)
        rows = []
        for s in ALL:
            if ('uni-link" href="guide/%s.html"' % s['slug']) in txt:
                continue
            y, m, d = s['date'].split('-')
            disp = '%s. %s. %s' % (y, m, d)
            note_key = 'zh_note' if lang == 'zh' else 'en_note'
            rows += [
                '<tr>',
                '            ' + uni % (s['slug'], esc_text(s[rotname])),
                '            <td class="date" data-label="%s"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (datelabel, disp, s['date']),
                '            <td class="date2" data-label="%s"><span class="dash">—</span></td>' % date2,
                '            <td class="note" data-label="%s">%s</td>' % (notelabel, s[note_key]),
                '          </tr>',
            ]
        print(lang, 'rows add', len(rows) // 5)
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
        d['version'] = '2026-12-31d'
        d['updated'] = '2026-12-31 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
