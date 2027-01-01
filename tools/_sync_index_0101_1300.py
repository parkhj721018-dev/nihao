# -*- coding: utf-8 -*-
"""2027-01-01 13:00 동기화 — 3개 언어 첫 화면에 신규 3곳(카페 V6Iw/308~310) 반영.

· 308 广州中医药大学 2027 国际学生本科 → gzucm-undergrad-2027 (undergrad, 2027-06-01)
· 309 广州中医药大学 2027 「丝绸之路」中国政府奖学金本科 → gzucm-silkroad-2027 (scholarship, 2027-05-21)
· 310 北京航空航天大学 2027 国际学生本科 → buaa-undergrad-2027 (undergrad, 2027-05-30)

deadline_banner.json 에 신규 3건을 더해 version 을 2027-01-01b 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)


S = [
    dict(slug="gzucm-undergrad-2027", cafe=308, order=184, date="2027-06-01",
         ko_rot="광주중의약대 2027 학부", zh_rot="广州中医药大学 2027 本科", en_rot="Guangzhou University of Chinese Medicine 2027 bachelor's",
         ko_date="2027년 6월 1일", zh_date="2027年6月1日", en_date="1 June 2027",
         ko="광주중의약대학교 2027 국제학생 학부(2027-09 입학·중의학 5년제 1개 전공·의학 학사·중문 수업·2027-06-01 마감·재외모집 온라인 신청→서류 심사·면접→우수자 우선 선발·학비 연 25,000위안·등록비 800위안(개학 등록 당일)·대학성 캠퍼스 기숙 1인실 16,000·2인실 9,600위안/년·보험 800위안/학년 의무·HSK 5급 180(면제 조건 있음)·CSCA 필수(전문중국어+수학, 물리·화학 1과목 권장)·원칙 18~30세·서류 15종(개인 진술 800자·경제 증명 3만 위안·출생증명·미성년 후견인 공증서)·장학금 중국정부 A류·B류 실크로드(기관코드 10572)·광둥성 来粤 신입 10,000위안·국가 쌍일류(중의학)·1924 광둥중의약전문학교·재학생 25,552명)",
         zh="广州中医药大学 2027 年国际学生本科（2027 年 9 月入学·中医学 5 年制 1 个专业·医学学士·中文授课·2027-06-01 截止·境外招生报名系统网上报名→材料审核·面试→择优录取·学费 25,000 元/年·报名费 800 元（开学注册当日）·大学城校区宿舍 1 人间 16,000·2 人间 9,600 元/年·保险 800 元/学年 强制·HSK 5 级 180（可申请免考）·CSCA 必考（专业中文+数学，物理·化学建议 1 科）·原则上 18~30 周岁·材料 15 项（个人陈述 800 字·经济证明 3 万元·出生证明·未成年监护人公证书）·奖学金 中国政府 A 类·B 类丝绸之路（机构代码 10572）·广东省来粤新生 10,000 元·国家双一流（中医学）·1924 年广东中医药专门学校·在校生 25,552 人）",
         en="Guangzhou University of Chinese Medicine 2027 international bachelor's (September 2027 entry · one five-year major, Chinese medicine · Bachelor of Medicine · Chinese-taught · closes 1 June 2027 · apply online in the overseas admissions system → document review and interview → best applicants admitted · tuition 25,000 RMB a year · 800 RMB registration fee on registration day · University Town campus dormitory single 16,000, twin 9,600 RMB a year · insurance 800 RMB an academic year, mandatory · HSK Level 5 at 180 (exemption possible) · CSCA required (major Chinese + mathematics, physics or chemistry recommended) · normally aged 18–30 · 15 documents (personal statement 800 characters · financial proof 30,000 RMB · birth certificate · guardian notarisation for minors) · scholarships: Chinese Government Type A and Type B Silk Road (agency code 10572) · Guangdong provincial scholarship 10,000 RMB · national Double First-Class (Chinese medicine) · Guangdong Specialist School of Chinese Medicine 1924 · 25,552 students)",
         ko_note="<b>2027-06-01 마감</b>·2027-09 입학 · <b>중의학 5년제 1개 전공</b>·의학 학사·중문 수업 · <b>학비 25,000위안/년</b>·등록비 800위안·기숙 1인 16,000·2인 9,600위안/년·보험 800위안/학년 · <b>HSK 5급 180</b> · <b>CSCA 필수(전문중국어+수학)</b> · 18~30세 · 서류 15종 · <b>중국정부 A·B류 실크로드 기관코드 10572</b> · 쌍일류(중의학)",
         zh_note="<b>2027-06-01 截止</b>·2027-09 入学 · <b>中医学 5 年制 1 个专业</b>·医学学士·中文授课 · <b>学费 25,000 元/年</b>·报名费 800 元·宿舍 1 人间 16,000·2 人间 9,600 元/年·保险 800 元/学年 · <b>HSK 5 级 180</b> · <b>CSCA 必考（专业中文+数学）</b> · 18~30 周岁 · 材料 15 项 · <b>中国政府 A·B 类丝绸之路机构代码 10572</b> · 双一流（中医学）",
         en_note="<b>Closes 1 June 2027</b> · entry September 2027 · <b>one five-year major, Chinese medicine</b>, Bachelor of Medicine, Chinese-taught · <b>tuition 25,000 RMB a year</b>, 800 RMB registration fee, dormitory single 16,000, twin 9,600 RMB a year, insurance 800 RMB a year · <b>HSK Level 5 at 180</b> · <b>CSCA required (major Chinese + mathematics)</b> · aged 18–30 · 15 documents · <b>Chinese Government Type A and Type B Silk Road, agency code 10572</b> · Double First-Class (Chinese medicine)"),
    dict(slug="gzucm-silkroad-2027", cafe=309, order=191, date="2027-05-21",
         ko_rot="광주중의약대 2027 실크로드 장학금", zh_rot="广州中医药大学 2027 丝绸之路奖学金", en_rot="Guangzhou University of Chinese Medicine 2027 Silk Road Scholarship",
         ko_date="2027년 5월 21일", zh_date="2027年5月21日", en_date="21 May 2027",
         ko="광주중의약대학교 2027 '실크로드' 중국정부장학금 학부(B류·기관코드 10572·2027-05-21 마감·2027-09 입학·중의학 5년제 1개 전공·중문 수업·모집 대상 10개국(한국 포함: 싱가포르·말레이시아·베트남·인도네시아·태국·한국·뉴질랜드·일본·칠레·러시아)·학비·교내 기숙사비·종합보험료 면제+생활비 월별 지급·HSK 5급 180·CSCA 필수(전문중국어+수학)·만 25세 이하(2002-09-01 이후 출생)·서류 14종(추천서 2통·개인 진술 800자 이상)·자격 심사→면접→예비 합격→CSC 전문가 심사 최종 합격·매년 연도 심사·국가 쌍일류(중의학))",
         zh="广州中医药大学 2027 『丝绸之路』中国政府奖学金本科（B 类·机构代码 10572·2027-05-21 截止·2027-09 入学·中医学 5 年制 1 个专业·中文授课·招生对象 10 个国家（含韩国：新加坡·马来西亚·越南·印度尼西亚·泰国·韩国·新西兰·日本·智利·俄罗斯）·学费·校内宿舍费·综合保险费免除 + 生活费按月发放 · HSK 5 级 180 · CSCA 必考（专业中文+数学）· 25 周岁以下（2002-09-01 以后出生）· 材料 14 项（推荐信 2 封·个人陈述 800 字以上）· 资格审核→面试→预录取→CSC 专家评审最终录取 · 每年年度审核 · 国家双一流（中医学））",
         en="Guangzhou University of Chinese Medicine 2027 Silk Road Chinese Government Scholarship, bachelor's (Type B · agency code 10572 · closes 21 May 2027 · September 2027 entry · one five-year major, Chinese medicine · Chinese-taught · open to 10 countries including Korea: Singapore, Malaysia, Vietnam, Indonesia, Thailand, Korea, New Zealand, Japan, Chile, Russia · tuition, campus dormitory and comprehensive insurance waived plus a monthly stipend · HSK Level 5 at 180 · CSCA required (major Chinese + mathematics) · under 25 (born after 1 September 2002) · 14 documents (two recommendation letters · personal statement 800 characters) · eligibility review → interview → pre-admission → CSC expert review for final admission · annual review · national Double First-Class (Chinese medicine))",
         ko_note="중국정부장학금 <b>B류 실크로드(기관코드 10572)</b>·<b>2027-05-21 마감</b>·2027-09 입학 · <b>중의학 5년제 1개 전공</b>·중문 수업 · <b>모집 대상 한국 등 10개국</b> · <b>학비·교내 기숙사비·종합보험료 면제 + 생활비 월별 지급</b> · <b>HSK 5급 180</b> · <b>CSCA 필수</b> · <b>만 25세 이하</b> · 서류 14종(추천서 2통·개인 진술 800자) · CSC 전문가 심사 최종 합격 · 쌍일류(중의학)",
         zh_note="中国政府奖学金 <b>B 类丝绸之路（机构代码 10572）</b>·<b>2027-05-21 截止</b>·2027-09 入学 · <b>中医学 5 年制 1 个专业</b>·中文授课 · <b>招生对象 韩国等 10 个国家</b> · <b>学费·校内宿舍费·综合保险费免除 + 生活费按月发放</b> · <b>HSK 5 级 180</b> · <b>CSCA 必考</b> · <b>25 周岁以下</b> · 材料 14 项（推荐信 2 封·个人陈述 800 字） · CSC 专家评审最终录取 · 双一流（中医学）",
         en_note="Chinese Government Scholarship <b>Type B Silk Road (agency code 10572)</b> · <b>closes 21 May 2027</b> · entry September 2027 · <b>one five-year major, Chinese medicine</b>, Chinese-taught · <b>open to 10 countries including Korea</b> · <b>tuition, campus dormitory and comprehensive insurance waived plus a monthly stipend</b> · <b>HSK Level 5 at 180</b> · <b>CSCA required</b> · <b>under 25</b> · 14 documents (two recommendation letters · personal statement 800 characters) · final admission by CSC expert review · Double First-Class (Chinese medicine)"),
    dict(slug="buaa-undergrad-2027", cafe=310, order=185, date="2027-05-30",
         ko_rot="북경항공항천대 2027 학부", zh_rot="北京航空航天大学 2027 本科", en_rot="Beihang University 2027 bachelor's",
         ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
         ko="북경항공항천대학교 2027 국제학생 학부(2027-09 입학·4년·2027-05-30 마감·중문 수업 21개 학원 49개 전공·영문 11개 학원 17개 전공·프랑스어 3개 학원 13개 전공·학비 중문 25,000위안/년(생물·의학공정학원·예술 30,000)·영문 30,000위안(中西智能学院 80,000)·등록비 400위안 불환·보험료 4년 3,200위안 일괄·기숙 베이징 학원로 2인실 30위안/베드/일·항저우 2인실 2,000위안/베드/학년·HSK 5급 180(중문)/IELTS 6.0·TOEFL 90(영문)·전원 CSCA 필수·원칙 18~22세·서류 14종(경제 증명 4년 학비 총액 이상·미성년 후견인 공증서)·장학금 중국정부 A류·优才计划·专项合作·베이징시 정부·북항 신입(除 A류 모두 2027-04-30 마감)·985·211·쌍일류·1952 북경항공학원·재학생 45,639명)",
         zh="北京航空航天大学 2027 年国际学生本科（2027 年 9 月入学·4 年·2027-05-30 截止·中文授课 21 个学院 49 个专业·英文 11 个学院 17 个专业·法文 3 个学院 13 个专业·学费 中文 25,000 元/年（生物与医学工程学院·艺术类 30,000）·英文 30,000 元/年（中西智能学院 80,000）·报名费 400 元不退·保险费 4 年 3,200 元一次交清·宿舍 北京学院路 2 人间 30 元/床/天·杭州 2 人间 2,000 元/床/学年·HSK 5 级 180（中文）/ IELTS 6.0·TOEFL 90（英文）·全体 CSCA 必考·原则上 18~22 周岁·材料 14 项（经济证明 4 年学费总额以上·未成年监护人公证书）·奖学金 中国政府 A 类·优才计划·专项合作·北京市政府·北航新生（除 A 类外均 2027-04-30 截止）·985·211·双一流·1952 年北京航空学院·在校生 45,639 人）",
         en="Beihang University 2027 international bachelor's (September 2027 entry · four years · closes 30 May 2027 · 49 Chinese-taught majors in 21 schools · 17 English-taught in 11 schools · 13 French-taught in 3 schools · tuition Chinese-taught 25,000 RMB a year (Biological Science and Medical Engineering and arts 30,000) · English-taught 30,000 RMB a year (Sino-Spanish Intelligence College 80,000) · 400 RMB non-refundable fee · insurance 3,200 RMB for four years paid in one go · dormitory Xueyuan Road twin 30 RMB per bed per day, Hangzhou twin 2,000 RMB per bed a year · HSK Level 5 at 180 (Chinese) / IELTS 6.0 or TOEFL 90 (English) · CSCA required of all · normally aged 18–22 · 14 documents (financial proof of four years' tuition or more · guardian notarisation for minors) · scholarships: Chinese Government Type A, Outstanding Talent Plan, Special Cooperation, Beijing municipal, Beihang new entrant (all but Type A close 30 April 2027) · 985 · 211 · Double First-Class · Beijing Aviation College 1952 · 45,639 students)",
         ko_note="<b>2027-05-30 마감</b>·2027-09 입학·4년 · <b>중문 49·영문 17·프랑스어 13개 전공</b> · <b>학비 중문 25,000·영문 30,000위안/년</b>(생물·의학공정·예술 30,000·中西智能 80,000)·등록비 400위안 불환·보험 4년 3,200위안 · <b>HSK 5급 180 / IELTS 6.0·TOEFL 90</b> · <b>전원 CSCA 필수</b> · 18~22세 · 서류 14종 · <b>장학금 4월 30일 마감</b> · 985·211·쌍일류",
         zh_note="<b>2027-05-30 截止</b>·2027-09 入学·4 年 · <b>中文 49·英文 17·法文 13 个专业</b> · <b>学费 中文 25,000·英文 30,000 元/年</b>（生物与医学工程·艺术 30,000·中西智能 80,000）·报名费 400 元不退·保险 4 年 3,200 元 · <b>HSK 5 级 180 / IELTS 6.0·TOEFL 90</b> · <b>全体 CSCA 必考</b> · 18~22 周岁 · 材料 14 项 · <b>奖学金 4 月 30 日截止</b> · 985·211·双一流",
         en_note="<b>Closes 30 May 2027</b> · entry September 2027 · four years · <b>49 Chinese-taught, 17 English-taught and 13 French-taught majors</b> · <b>tuition Chinese-taught 25,000 · English-taught 30,000 RMB a year</b> (Biological Science and Medical Engineering and arts 30,000 · Sino-Spanish Intelligence 80,000), 400 RMB non-refundable fee, insurance 3,200 RMB for four years · <b>HSK Level 5 at 180 / IELTS 6.0 · TOEFL 90</b> · <b>CSCA required of all</b> · aged 18–22 · 14 documents · <b>scholarships close 30 April</b> · 985 · 211 · Double First-Class"),
]

SHORT = {
    'gzucm-undergrad-2027': ('광주중의약대 2027 학부', '广州中医药大学 2027 本科', "GZUCM 2027 bachelor's"),
    'gzucm-silkroad-2027': ('광주중의약대 2027 실크로드 장학금', '广州中医药大学 2027 丝绸之路奖学金', 'GZUCM 2027 Silk Road Scholarship'),
    'buaa-undergrad-2027': ('북경항공항천대 2027 학부', '北京航空航天大学 2027 本科', "Beihang 2027 bachelor's"),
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
        d['version'] = '2027-01-01b'
        d['updated'] = '2027-01-01 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
