# -*- coding: utf-8 -*-
"""2027-01-01 17:00 동기화 — 3개 언어 첫 화면에 신규 1곳(카페 V6Iw/311) 반영.

· 311 北京大学 2027 外国留学生研究生新生奖学金 3 项 → pku-grad-scholarship-2027 (scholarship, 2027-03-08)

deadline_banner.json 에 신규 1건을 더해 version 을 2027-01-01c 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)


S = [
    dict(slug="pku-grad-scholarship-2027", cafe=311, order=192, date="2027-03-08",
         ko_rot="북경대 2027 대학원 신입생 장학금 3종", zh_rot="北京大学 2027 研究生新生奖学金", en_rot="Peking University 2027 new graduate scholarships",
         ko_date="2027년 3월 8일", zh_date="2027年3月8日", en_date="8 March 2027",
         ko="북경대학교 2027 외국인 유학생 대학원 신입생 장학금 3종(중국정부장학금 '고수평 연구생' B류·기관코드 10001·북경대 외국인 유학생 장학금·베이징시 외국인 유학생 정부 장학금·2027-09 입학 석·박 신입생·북경대 국제학생 관리 서비스 플랫폼(studyatpku.com) 首页→奖学金申请→新生奖学金申请에서 한 번 신청·세 장학금 함께 심사해 최종 한 장학금만·북경대 마감 2027-03-08 10:30(베이징 시간)·CSC 시스템 마감 2027-03-18 24:00(B류·10001·전공 하나만·예비입학 서류는 2027-02-25 이후 '장학금 신청 증명')·2027년 전일제 자비 입학 신청(2026-10-26~12-25) 이미 제출한 사람만·학비 전액 또는 일부 면제+생활비·숙소·의료보험·석 2~3년·박 4~5년·입학 시 석 35세·박 40세 이하·매년 연도 심사·CSC 서류 12종(학습계획 1,000자 이상·추천서 2통)·체격검사표·무범죄 기록 증명 못 내면 '체격검사 설명'·'무범죄 기록 서약서' 대체·결과 2027년 6월 이메일)",
         zh="北京大学 2027 年外国留学生研究生新生奖学金 3 项（中国政府奖学金「高水平研究生」B 类·机构代码 10001·北京大学外国留学生奖学金·北京市外国留学生政府奖学金·2027-09 入学硕士·博士新生·在北京大学国际学生管理服务平台 studyatpku.com「首页→奖学金申请→新生奖学金申请」提交一次、三项合并评审、最终只获一项·北京大学截止 2027-03-08 10:30（北京时间）· CSC 系统截止 2027-03-18 24:00（B 类·10001·专业只能填 1 个·预录取材料为 2027-02-25 起下载的「奖学金申请证明」）· 须已提交 2027 年全日制自费入学申请（2026-10-26~12-25）· 学费全部或部分免除+生活费·住宿·医疗保险·硕士 2~3 年·博士 4~5 年·入学时硕士 35 周岁·博士 40 周岁以下·每年年度评审·CSC 申请材料 12 项（学习计划 1,000 字以上·推荐信 2 封）· 无法提交体检表·无犯罪记录证明者可签《体检说明》《无犯罪记录承诺书》代替·结果 2027 年 6 月邮件）",
         en="Peking University 2027 new graduate scholarships for international students, three schemes (Chinese Government Scholarship High Level Graduate Program Type B, agency code 10001 · PKU Foreign Student Scholarship · Beijing Municipal Government Scholarship · September 2027 entry, new master's and doctoral students · one application on Peking University's International Student Service Platform studyatpku.com, 首页 → 奖学金申请 → 新生奖学金申请, three schemes reviewed together, one awarded · PKU deadline 8 March 2027, 10:30 Beijing time · CSC system deadline 18 March 2027, 24:00, Type B, code 10001, one major only, pre-admission document is the Scholarship Application Certificate from 25 February 2027 · only for those who already submitted the 2027 full-time self-funded admission application, 26 Oct – 25 Dec 2026 · tuition wholly or partly waived plus stipend, accommodation and medical insurance · master's 2–3 years, doctoral 4–5 years · under 35 (master's) or 40 (doctoral) at entry · annual review · 12 CSC documents including a study plan of 1,000+ characters and two recommendation letters · Physical Examination Statement and Statement on No Criminal Record may replace the form and police record · result by email in June 2027)",
         ko_note="<b>2027-03-08 10:30 마감</b>(CSC 2027-03-18 24:00)·2027-09 입학 석·박 신입생 · <b>장학금 3종</b> CSC 고수평(B류·<b>기관코드 10001</b>)·북경대·베이징시 · <b>한 번 신청·세 장학금 함께 심사, 최종 한 장학금만</b> · 학비 전액 또는 일부 면제+생활비·숙소·의료보험 · <b>2027년 전일제 자비 입학 신청(2026-10-26~12-25) 제출자만</b> · 입학 시 석 35세·박 40세 이하 · 매년 연도 심사 · CSC 서류 12종",
         zh_note="<b>2027-03-08 10:30 截止</b>（CSC 2027-03-18 24:00）·2027-09 入学硕士·博士新生 · <b>奖学金 3 项</b> 中国政府奖学金高水平研究生（B 类·<b>机构代码 10001</b>）·北京大学·北京市 · <b>一次申请、三项合并评审，最终只获一项</b> · 学费全部或部分免除+生活费·住宿·医疗保险 · <b>仅限已提交 2027 年全日制自费入学申请（2026-10-26~12-25）者</b> · 硕士 35 周岁·博士 40 周岁以下 · 每年年度评审 · CSC 材料 12 项",
         en_note="<b>Closes 8 March 2027, 10:30</b> (CSC 18 March 2027, 24:00) · September 2027 entry, new master's and doctoral students · <b>three schemes</b>: CSC High Level Graduate (Type B, <b>agency code 10001</b>), PKU and Beijing municipal · <b>one application, three schemes reviewed together, one awarded</b> · tuition wholly or partly waived plus stipend, accommodation and medical insurance · <b>only for holders of a submitted 2027 full-time self-funded admission application (26 Oct – 25 Dec 2026)</b> · under 35 (master's) or 40 (doctoral) · annual review · 12 CSC documents"),
]

SHORT = {
    'pku-grad-scholarship-2027': ('북경대 2027 대학원 신입생 장학금 3종', '北京大学 2027 研究生新生奖学金 3 项', 'Peking University 2027 new graduate scholarships (3 schemes)'),
}

DATED = sorted(S, key=lambda x: x['date'])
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
            insert_after_last_line_with(lines, '<a class="cc-link cc-link-ext" href="guide/', [cc % (s['slug'], esc_text(s[rotname])) for s in todo])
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
    TODAY = '2027-01-01'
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
        d['version'] = '2027-01-01c'
        d['updated'] = '2027-01-01 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
