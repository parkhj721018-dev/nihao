# -*- coding: utf-8 -*-
"""2026-12-31 17:00 동기화 — 3개 언어 첫 화면에 신규 1곳(카페 V6Iw/301) 반영.

· 301 中国人民大学 2027 国际学生本科 → ruc-undergrad-2027 (undergrad, 2027-03-31)

더불어 재발행분 4편(297·298·299·300)의 카페 직링크를 첫 화면에서 교체한다
(7jVm/164 → V6Iw/297 · Oul3/1011 → V6Iw/298 · Oul2/857 → V6Iw/299 · Oul2/830 → V6Iw/300).
deadline_banner.json 에 신규 1건을 더해 version 을 2026-12-31e 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)


S = [
    dict(slug="ruc-undergrad-2027", cafe=301, order=182, date="2027-03-31",
         ko_rot="중국인민대 2027 학부", zh_rot="中国人民大学 2027 本科", en_rot="Renmin University of China 2027 bachelor's",
         ko_date="2027년 3월 31일", zh_date="2027年3月31日", en_date="31 March 2027",
         ko="중국인민대학교 2027 국제학생 학부(2027-09 입학·4년·중문 수업·2027-03-31 17:00 마감·보완 04-15 17:00·31개 전공 항목·학비 24,000(18개)·26,000(11개)·30,000위안(예술학원 2개)/년·신청비 800위안 불환·한어 전공 HSK 4급 180·인문사회 HSK 6급 180·이공 HSK 5급 210·전원 CSCA(시험 언어 중국어·2년 유효·29개 항목 문과 중국어+수학·응용심리학 이과 중국어+수학·한어 HSK 4급이면 중국어 면제)·서류 14종(개인 진술서 중국어 1,000자·추천서 1통·담보서·보증인 예금 3만 위안·체검표 6개월·무범죄)·기숙 온라인 예약·来华留学生保险 의무·장학금 중국정부 A·B류(기관코드 10002)·베이징시 정부·985·211·쌍일류)",
         zh="中国人民大学 2027 年国际学生本科（2027 年 9 月入学·4 年·中文授课·2027-03-31 17:00 截止·补交材料 04-15 17:00·31 个专业项目·学费 24,000（18 个）·26,000（11 个）·30,000 元（艺术学院 2 个）/年·报名费 800 元不退·汉语专业 HSK 4 级 180·人文社科 HSK 6 级 180·理工 HSK 5 级 210·全体 CSCA（考试语言中文·2 年有效·29 个项目文科中文+数学·应用心理学理科中文+数学·汉语专业 HSK 4 级免中文）·材料 14 项（中文个人陈述 1,000 字·推荐信 1 封·担保书·担保人存款 3 万元以上·体检表 6 个月·无犯罪记录）·校内宿舍在线预约·来华留学生保险强制·奖学金中国政府 A·B 类（机构代码 10002）·北京市政府奖学金·985·211·双一流）",
         en="Renmin University of China 2027 international undergraduate (September 2027 entry · four years · taught in Chinese · closes 31 March 2027 at 17:00 · supplementary documents by 15 April 17:00 · 31 major items · tuition 24,000 (18 items) · 26,000 (11 items) · 30,000 RMB (two School of Arts items) a year · 800 RMB non-refundable application fee · HSK Level 4 at 180 for the Chinese language major · HSK Level 6 at 180 for humanities and social sciences · HSK Level 5 at 210 for science and engineering · CSCA for all (test language Chinese · valid two years · 29 items Chinese humanities plus mathematics · applied psychology Chinese science plus mathematics · Chinese language major exempt from the Chinese paper with HSK 4) · 14 documents (Chinese personal statement of 1,000+ characters · one recommendation letter · guarantee letter · guarantor's bank deposit of 30,000 RMB or more · medical form valid six months · police record) · on-campus rooms booked online · International Student Insurance mandatory · scholarships: Chinese Government Type A and B (agency code 10002) · Beijing Municipal Scholarship · 985 · 211 · Double First-Class)",
         ko_note="<b>2027-03-31 17:00 마감</b>·2027-09 입학 · <b>31개 전공 항목</b>·4년·중문 수업 · <b>학비 24,000(18개)·26,000(11개)·30,000위안(예술 2개)/년</b>·신청비 800위안 불환 · <b>한어 HSK 4급 180 · 인문사회 HSK 6급 180 · 이공 HSK 5급 210</b> · <b>전원 CSCA</b>(중국어·2년 유효) · 서류 14종 · <b>중국정부 B류 기관코드 10002</b> · 985·211·쌍일류",
         zh_note="<b>2027-03-31 17:00 截止</b>·2027-09 入学 · <b>31 个专业项目</b>·4 年·中文授课 · <b>学费 24,000（18 个）·26,000（11 个）·30,000 元（艺术 2 个）/年</b>·报名费 800 元不退 · <b>汉语 HSK 4 级 180 · 人文社科 HSK 6 级 180 · 理工 HSK 5 级 210</b> · <b>全体 CSCA</b>（中文·2 年有效） · 材料 14 项 · <b>中国政府 B 类机构代码 10002</b> · 985·211·双一流",
         en_note="<b>Closes 31 March 2027 at 17:00</b> · entry September 2027 · <b>31 major items</b>, four years, taught in Chinese · <b>tuition 24,000 (18) · 26,000 (11) · 30,000 RMB (2 arts items) a year</b>, 800 RMB non-refundable fee · <b>HSK Level 4 at 180 (Chinese language) · Level 6 at 180 (humanities) · Level 5 at 210 (science)</b> · <b>CSCA for all</b> (Chinese, valid two years) · 14 documents · <b>Chinese Government Type B agency code 10002</b> · 985 · 211 · Double First-Class"),
]

SHORT = {
    'ruc-undergrad-2027': ('인민대 2027 학부', '中国人民大学 2027 本科', "Renmin University 2027 bachelor's"),
}

# 재발행분 3편 — 첫 화면 카페 직링크만 최신 글로 교체
REPLACE = [
    ('https://cafe.daum.net/nihaoabroad/7jVm/164', 'https://cafe.daum.net/nihaoabroad/V6Iw/297'),
    ('https://cafe.daum.net/nihaoabroad/Oul3/1011', 'https://cafe.daum.net/nihaoabroad/V6Iw/298'),
    ('https://cafe.daum.net/nihaoabroad/Oul2/857', 'https://cafe.daum.net/nihaoabroad/V6Iw/299'),
    ('https://cafe.daum.net/nihaoabroad/Oul2/830', 'https://cafe.daum.net/nihaoabroad/V6Iw/300'),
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
        d['version'] = '2026-12-31e'
        d['updated'] = '2026-12-31 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
