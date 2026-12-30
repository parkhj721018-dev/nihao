# -*- coding: utf-8 -*-
"""2026-12-30 09:00 동기화 — 3개 언어 첫 화면에 신규 1곳(카페 V6Iw/253) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 1건을 더해 version 을 2026-12-30d 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="ruc-ccs-2027", cafe=253, order=253, date="2027-04-30",
         ko_rot="인민대 실크로드학원 当代中国研究 석사", zh_rot="中国人民大学 当代中国研究硕士", en_rot="Renmin University Contemporary China Studies",
         ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
         ko="인민대 실크로드학원 2027 '当代中国研究' 석사(전일제 2년·전 과목 영어 수업·베이징 중관춘 캠퍼스·2027-04-30 마감·2027년 9월 입학·학사 학위 이상·IELTS 6.0·TOEFL 90·Cambridge C1 180·영어 수업 학위는 학교 증명으로 대체·영어 모국어 면제·원 중국 본토·홍콩·마카오·대만 주민은 외국 여권·국적 증명 4년 이상·서류 12종(학위 증명+CSCSE·헤이그 아포스티유, 성적표, 여권 2028-03-31 이후, 추천서 2통, 영문 개인 진술·학습계획, 《외국인 체격검사 기록》 6개월, 영어 성적, 재정 능력 3만 위안, 보장서, 무범죄 기록, 국적 증명, 보조)·지원비 800위안 불환·학비 연 80,000위안(2년 160,000위안)·4개 방향(정치·경제·법률·문화)·1937년 산베이공학 기원·1950년 개교·985·211·쌍일류·9개 학과 A+·14개 쌍일류 학과·장학금은 입학 후 국가·지방·학교·학원 별도)",
         zh="中国人民大学丝绸之路学院 2027 年「当代中国研究」硕士（全日制 2 年·全英文授课·北京中关村校区·2027-04-30 截止·2027 年 9 月入学·学士学位以上·IELTS 6.0·TOEFL 90·Cambridge C1 180·英语授课学位可凭学校证明代替·英语母语者免交·原中国内地·香港·澳门·台湾居民须持有外国护照·国籍证明 4 年以上·材料 12 项（最高学位证明及 CSCSE 认证·海牙认证，成绩单，护照 2028-03-31 后有效，推荐信 2 封，英文个人陈述与学习计划，《外国人体格检查记录》6 个月，英语成绩，经济能力证明 3 万元以上，担保书，无犯罪记录证明，国籍证明材料，辅助材料）·申请费 800 元不退·学费 80,000 元/年（2 年 160,000 元）·4 个方向（中国政治·中国经济·中国法律·中国文化）·1937 年陕北公学起源·1950 年开学·985·211·双一流·9 个学科 A+·14 个双一流建设学科·奖学金入学后可申请国家·地方·学校·学院多种奖学金）",
         en="Renmin University of China Silk Road School 2027 Master's in Contemporary China Studies (full-time 2 years · taught entirely in English · Zhongguancun campus, Beijing · closes 30 April 2027 · entry September 2027 · bachelor's degree or above · IELTS 6.0 · TOEFL 90 · Cambridge C1 180 · an English-taught degree may use the university's certificate; native English speakers exempt · former mainland China, Hong Kong, Macao or Taiwan residents must hold a foreign passport or nationality certificate for 4+ years · 12 documents (highest degree with CSCSE verification or Apostille, transcript, passport valid beyond 31 March 2028, two recommendation letters, personal statement and study plan in English, Foreigner Physical Examination Record 6 months, English score, proof of financial capacity 30,000 RMB or more, statement of guarantee, non-criminal record certificate, nationality documents, supporting documents) · application fee 800 RMB non-refundable · tuition 80,000 RMB a year (160,000 RMB for two years) · four directions (Chinese politics · Chinese economy · Chinese law · Chinese culture) · roots in Shaanbei Public School in 1937 · opened 1950 · 985 · 211 · Double First-Class · 9 A+ disciplines · 14 Double First-Class disciplines · scholarships from the state, local governments, university and school available after enrolment)",
         ko_note="<b>2027-04-30 마감</b>·2027년 9월 입학·베이징 중관춘 캠퍼스·<b>전일제 2년·전 과목 영어 수업</b> · 학사 학위 이상·<b>IELTS 6.0·TOEFL 90·Cambridge C1 180</b>·영어 수업 학위는 학교 증명으로 대체·영어 모국어 면제 · 4개 방향(중국 정치·경제·법률·문화) · 학비 <b>연 80,000위안(2년 160,000위안)</b>·지원비 800위안(불환) · 서류 12종(추천서 2통·영문 개인 진술·학습계획·체격검사 6개월)",
         zh_note="<b>2027-04-30 截止</b>·2027 年 9 月入学·北京中关村校区·<b>全日制 2 年·全英文授课</b> · 学士学位以上·<b>IELTS 6.0·TOEFL 90·Cambridge C1 180</b>·英语授课学位凭学校证明代替·英语母语者免交 · 4 个方向（中国政治·中国经济·中国法律·中国文化） · 学费 <b>80,000 元/年（2 年 160,000 元）</b>·申请费 800 元（不退） · 材料 12 项（推荐信 2 封·英文个人陈述与学习计划·体格检查 6 个月）",
         en_note="<b>Closes 30 April 2027</b> · entry September 2027 · Zhongguancun campus, Beijing · <b>full-time 2 years · taught entirely in English</b> · bachelor's degree or above · <b>IELTS 6.0 · TOEFL 90 · Cambridge C1 180</b> · English-taught degree certificate accepted · native English speakers exempt · four directions (Chinese politics · Chinese economy · Chinese law · Chinese culture) · tuition <b>80,000 RMB a year (160,000 RMB for two years)</b> · application fee 800 RMB (non-refundable) · 12 documents (two recommendation letters · personal statement and study plan in English · medical check 6 months)"),
]

U = []

SHORT = {
    'ruc-ccs-2027': ('인민대 当代中国研究 석사', '中国人民大学 当代中国研究硕士', 'RUC Contemporary China Studies'),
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
        d['version'] = '2026-12-30d'
        d['updated'] = '2026-12-30 09:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
