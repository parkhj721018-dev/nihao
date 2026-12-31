# -*- coding: utf-8 -*-
"""2026-12-31 21:00 동기화 — 3개 언어 첫 화면에 신규 4곳(카페 V6Iw/302~305) 반영.

· 302 暨南大学 2027 硕士·博士 → jinan-univ-grad-2027 (grad, 2027-05-09)
· 303 中山大学 2027 本科 → sysu-undergrad-2027 (undergrad, 2027-02-28)
· 304 中山大学 2027 硕士·博士 → sysu-grad-2027 (grad, 2027-02-22)
· 305 广州中医药大学 2027 硕士·博士 → gzucm-grad-2027 (grad, 2027-05-15)

deadline_banner.json 에 신규 4건을 더해 version 을 2026-12-31f 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)


S = [
    dict(slug="jinan-univ-grad-2027", cafe=302, order=247, date="2027-05-09",
         ko_rot="지난대 2027 석·박사", zh_rot="暨南大学 2027 硕士·博士", en_rot="Jinan University 2027 master's and PhD",
         ko_date="2027년 5월 9일", zh_date="2027年5月9日", en_date="9 May 2027",
         ko="지난대학교 2027 국제학생 석·박사(2027-09 입학·全日制·2027-05-09 마감·자료 심사 05-14 전·공시 5월 하순·신청·심사제·정원 제한 없음·신청비 500위안 불환·석사 30,000~39,000위안·박사 34,000~40,000위안/년·인문사회 HSK 5급 180·자연과학 HSK 4급 195·영어 IELTS 6.5/TOEFL 90·전영어 6개 전공(MBA(SIMBA)·중국학·생물의약·전자정보·국제비즈니스·응용통계)·서류 11종(추천서 2통·개인 진술서 석사 800·박사 1,500자)·전일제 연구생 교내 기숙사·211·쌍일류·중앙통전부 직속·화교 최고 학부·3개 도시 5개 캠퍼스·全日制 5만여 명)",
         zh="暨南大学 2027 年国际学生硕士·博士（2027 年 9 月入学·全日制·2027-05-09 截止·材料审核 05-14 前·公示 5 月下旬·申请·审核制·名额不限·报名费 500 元不退·硕士 30,000~39,000 元/年·博士 34,000~40,000 元/年·中文授课 人文社科 HSK 5 级 180·自然科学 HSK 4 级 195·英文 IELTS 6.5 / TOEFL 90·全英文 6 个专业（MBA（SIMBA）·中国学·生物与医药·电子信息·国际商务·应用统计）·材料 11 项（推荐信 2 封·个人陈述 硕士 800 字·博士 1,500 字）·全日制研究生校内宿舍·211·双一流·中央统战部直属·华侨最高学府·3 个城市 5 个校区·全日制学生 5 万余人）",
         en="Jinan University 2027 international master's and PhD (September 2027 entry · full-time · closes 9 May 2027 · document review by 14 May · announcement late May · application and review system, no quota limit · 500 RMB non-refundable fee · tuition 30,000–39,000 RMB a year for master's, 34,000–40,000 for PhD · Chinese-taught: HSK Level 5 at 180 for humanities and social sciences, Level 4 at 195 for natural sciences · English: IELTS 6.5 / TOEFL 90 · six all-English programmes (MBA (SIMBA), Chinese studies, biology and medicine, electronic information, international business, applied statistics) · 11 documents (two recommendation letters · personal statement 800 characters master's, 1,500 PhD) · on-campus housing for full-time graduate students · 211 · Double First-Class · directly under the Central United Front Work Department · finest seat of learning for overseas Chinese · five campuses in three cities · 50,000+ full-time students)",
         ko_note="<b>2027-05-09 마감</b>·2027-09 입학 · <b>申请·심사제·정원 제한 없음</b> · <b>学费 硕士 30,000~39,000·博士 34,000~40,000위안/년</b>·신청비 500위안 불환 · <b>인문사회 HSK 5급 180 · 자연과학 HSK 4급 195</b> · 全英文 6개(MBA(SIMBA)·중국학·생물의약·전자정보·국제비즈니스·응용통계) · IELTS 6.5 / TOEFL 90 · 서류 11종 · <b>211·쌍일류·중앙통전부 직속</b>",
         zh_note="<b>2027-05-09 截止</b>·2027-09 入学 · <b>申请·审核制·名额不限</b> · <b>学费 硕士 30,000~39,000·博士 34,000~40,000 元/年</b>·报名费 500 元不退 · <b>人文社科 HSK 5 级 180 · 自然科学 HSK 4 级 195</b> · 全英文 6 个（MBA（SIMBA）·中国学·生物与医药·电子信息·国际商务·应用统计） · IELTS 6.5 / TOEFL 90 · 材料 11 项 · <b>211·双一流·中央统战部直属</b>",
         en_note="<b>Closes 9 May 2027</b> · entry September 2027 · <b>application and review system, no quota limit</b> · <b>tuition master's 30,000–39,000 · PhD 34,000–40,000 RMB a year</b>, 500 RMB non-refundable fee · <b>HSK Level 5 at 180 (humanities) · Level 4 at 195 (natural sciences)</b> · six all-English programmes (MBA (SIMBA), Chinese studies, biology and medicine, electronic information, international business, applied statistics) · IELTS 6.5 / TOEFL 90 · 11 documents · <b>211 · Double First-Class · Central United Front Work Department</b>"),
    dict(slug="sysu-undergrad-2027", cafe=303, order=183, date="2027-02-28",
         ko_rot="중산대 2027 학부", zh_rot="中山大学 2027 本科", en_rot="Sun Yat-sen University 2027 bachelor's",
         ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
         ko="중산대학교 2027 국제학생 학부(2027-08 말~09 초 입학·4년·의학 5년·1차 2027-02-28·2차 2027-04-30 마감·69개 전공(중문 64·영문 5, 주하이 캠퍼스)·학비 문과 26,000·이공농 33,800·의학 48,000위안/년·신청비 400위안 불환·중문 수업 HSK 5급 180(2025-01-01 이후)·한어언 HSK 4급 180·영문 IELTS Academic 6.0(단과 5.5)/TOEFL iBT 80(단과 15)·전원 CSCA(문과 문과중문+수학·이공 이과중문+수학+물리·의학 이과중문+수학+화학)·서류 11종(여권 2027-12-01 이후·체검표 6개월·무범죄 6개월·미성년 후견인 공증)·장학금 중국정부 A·실크로드 B(기관코드 10558)·광둥성 来粤 10,000위안·985·211·쌍일류·3개 도시 5개 캠퍼스·원사 21명)",
         zh="中山大学 2027 年国际学生本科（2027 年 8 月底~9 月初入学·4 年·医学 5 年·第一批 2027-02-28 截止·第二批 2027-04-30 截止·69 个专业（中文 64·英文 5，均在珠海校区）·学费 文科 26,000·理工农 33,800·医学 48,000 元/年·报名费 400 元不退·中文授课 HSK 5 级 180（2025-01-01 之后）·汉语言专业 HSK 4 级 180·英文 IELTS Academic 6.0（单项 5.5）/ TOEFL iBT 80（单项 15）·全体 CSCA（文科 文科中文+数学·理工 理科中文+数学+物理·医学 理科中文+数学+化学）·材料 11 项（护照 2027-12-01 之后·体检表 6 个月·无犯罪记录 6 个月·未成年监护人公证）·奖学金 中国政府 A·丝绸之路 B（机构代码 10558）·广东省来粤 10,000 元·985·211·双一流·三校区五校园·院士 21 名）",
         zh_note="<b>第一批 2027-02-28 · 第二批 2027-04-30 截止</b>·2027-08 底~09 初入学 · <b>69 个专业（中文 64·英文 5）</b>·4 年·医学 5 年 · <b>学费 文科 26,000·理工农 33,800·医学 48,000 元/年</b>·报名费 400 元不退 · <b>HSK 5 级 180 · 英文 IELTS 6.0 / TOEFL 80</b> · <b>全体 CSCA</b> · 材料 11 项 · <b>中国政府 B 类机构代码 10558</b> · 985·211·双一流",
         zh_note_hint="",
         ko_note="<b>1차 2027-02-28 · 2차 2027-04-30 마감</b>·2027-08 말~09 초 입학 · <b>69개 전공(중문 64·영문 5)</b>·4년·의학 5년 · <b>학비 문과 26,000·이공농 33,800·의학 48,000위안/년</b>·신청비 400위안 불환 · <b>HSK 5급 180 · 영문 IELTS 6.0 / TOEFL 80</b> · <b>전원 CSCA</b> · 서류 11종 · <b>중국정부 B류 기관코드 10558</b> · 985·211·쌍일류",
         en_note="<b>Round 1 closes 28 February 2027 · round 2 on 30 April 2027</b> · entry late August to early September 2027 · <b>69 majors (64 in Chinese, 5 in English)</b>, four years, five for medicine · <b>tuition humanities 26,000 · science, engineering and agriculture 33,800 · medicine 48,000 RMB a year</b>, 400 RMB non-refundable fee · <b>HSK Level 5 at 180 · English IELTS 6.0 / TOEFL 80</b> · <b>CSCA for all</b> · 11 documents · <b>Chinese Government Type B agency code 10558</b> · 985 · 211 · Double First-Class"),
    dict(slug="sysu-grad-2027", cafe=304, order=248, date="2027-02-22",
         ko_rot="중산대 2027 석·박사", zh_rot="中山大学 2027 硕士·博士", en_rot="Sun Yat-sen University 2027 master's and PhD",
         ko_date="2027년 2월 22일", zh_date="2027年2月22日", en_date="22 February 2027",
         ko="중산대학교 2027 국제학생 석·박사(2027-08 말~09 초 입학·1차 2027-02-22·2차 2027-04-30 마감·석사 138개 전공(240 항목)·박사 120개 전공(198 항목)·영문 석사 10·박사 6·학비 석사 문과 30,000·이공농 39,000·의학 55,000(IMBA 109,000·IMTA 80,000)·박사 34,000·44,200·65,000위안/년·신청비 400위안 불환·HSK 5급 180(2025-01-01 이후)·중국어국제교육 석사 HSK 5급 210+HSKK 중급 60·영문 IELTS 6.0/TOEFL iBT 80·서류 9종(추천서 2통·연구계획 석사 1,500·박사 3,000자)·장학금 TYPE A·중국정부卓越 1563·TYPE B 10558·광둥성 来粤 석 20,000·박 30,000위안·985·211·쌍일류)",
         zh="中山大学 2027 年国际学生硕士·博士（2027 年 8 月底~9 月初入学·第一批 2027-02-22 截止·第二批 2027-04-30 截止·硕士 138 个专业（240 个招生单位）·博士 120 个专业（198 个招生单位）·英文授课 硕士 10·博士 6·学费 硕士 文科 30,000·理工农 39,000·医学 55,000（IMBA 109,000·IMTA 80,000）·博士 34,000·44,200·65,000 元/年·报名费 400 元不退·HSK 5 级 180（2025-01-01 之后）·汉语国际教育硕士 HSK 5 级 210 + HSKK 中级 60·英文 IELTS 6.0 / TOEFL iBT 80·材料 9 项（推荐信 2 封·研究计划 硕士 1,500·博士 3,000 字）·奖学金 TYPE A·中国政府卓越 1563·TYPE B 10558·广东省来粤 硕士 20,000·博士 30,000 元·985·211·双一流）",
         zh_note="<b>第一批 2027-02-22 · 第二批 2027-04-30 截止</b>·2027-08 底~09 初入学 · <b>硕士 138 专业·博士 120 专业</b> · <b>学费 硕士 30,000/39,000/55,000 元/年·博士 34,000/44,200/65,000</b>·报名费 400 元不退 · <b>HSK 5 级 180 · 英文 IELTS 6.0 / TOEFL 80</b> · 材料 9 项 · <b>中国政府 B 类机构代码 10558</b> · 985·211·双一流",
         zh_note_hint="",
         ko_note="<b>1차 2027-02-22 · 2차 2027-04-30 마감</b>·2027-08 말~09 초 입학 · <b>석사 138개 전공·박사 120개 전공</b> · <b>학비 석사 30,000/39,000/55,000위안/년·박사 34,000/44,200/65,000</b>·신청비 400위안 불환 · <b>HSK 5급 180 · 영문 IELTS 6.0 / TOEFL 80</b> · 서류 9종 · <b>중국정부 B류 기관코드 10558</b> · 985·211·쌍일류",
         en_note="<b>Round 1 closes 22 February 2027 · round 2 on 30 April 2027</b> · entry late August to early September 2027 · <b>master's 138 majors · PhD 120 majors</b> · <b>tuition master's 30,000 / 39,000 / 55,000 RMB a year · PhD 34,000 / 44,200 / 65,000</b>, 400 RMB non-refundable fee · <b>HSK Level 5 at 180 · English IELTS 6.0 / TOEFL 80</b> · 9 documents · <b>Chinese Government Type B agency code 10558</b> · 985 · 211 · Double First-Class"),
    dict(slug="gzucm-grad-2027", cafe=305, order=249, date="2027-05-15",
         ko_rot="광주중의약대 2027 석·박사", zh_rot="广州中医药大学 2027 硕士·博士", en_rot="Guangzhou University of Chinese Medicine 2027 master's and PhD",
         ko_date="2027년 5월 15일", zh_date="2027年5月15日", en_date="15 May 2027",
         ko="광주중의약대학교 2027 국제학생 석·박사(2027-09 입학·전일제·비전일제(겸독제)·2027-05-15 마감·석사 52개 전공(27개 학원·병원)·박사 25개 전공(8개 학원)·학비 석사 32,000·박사 38,000위안/년·등록비 800위안·기숙(삼원리) 7,500~16,000위안/년·보험 800위안/년 의무·HSK 5급 180·모국어 중국어/중문 수업 증명 시 면제·서류 13종(추천서 2통·연구계획 1,000자 이상·체검표 6개월·무범죄 6개월·경제증명 3만 위안)·장학금 중국정부 A류(국별)·광둥성 来粤 신입(박 30,000·석 20,000위안)·쌍일류(중의학)·1924 광동중의약전문학교·재학생 21,214명)",
         zh="广州中医药大学 2027 年国际学生硕士·博士（2027 年 9 月入学·全日制·非全日制（兼读制）·2027-05-15 截止·硕士 52 个专业（27 个学院·医院）·博士 25 个专业（8 个学院）·学费 硕士 32,000·博士 38,000 元/年·报名费 800 元·宿舍（三元里）7,500~16,000 元/年·保险 800 元/年 强制·HSK 5 级 180·母语中文或中文授课证明可免·材料 13 项（推荐信 2 封·研究计划 1,000 字以上·体检表 6 个月·无犯罪记录 6 个月·经济证明 3 万元）·奖学金 中国政府 A 类（国别）·广东省来粤新生（博士 30,000·硕士 20,000 元）·双一流（中医学）·1924 年广东中医药专门学校·在校生 21,214 人）",
         zh_note="<b>2027-05-15 截止</b>·2027-09 入学 · <b>硕士 52 个专业·博士 25 个专业</b>·全日制·非全日制 · <b>学费 硕士 32,000·博士 38,000 元/年</b>·报名费 800 元·宿舍 7,500~16,000 元/年·保险 800 元/年 · <b>HSK 5 级 180</b> · 材料 13 项 · 广东省来粤 博士 30,000·硕士 20,000 元 · <b>国家双一流（中医学）</b>",
         zh_note_hint="",
         ko_note="<b>2027-05-15 마감</b>·2027-09 입학 · <b>석사 52개 전공·박사 25개 전공</b>·전일제·비전일제 · <b>학비 석사 32,000·박사 38,000위안/년</b>·등록비 800위안·기숙 7,500~16,000위안/년·보험 800위안/년 · <b>HSK 5급 180</b> · 서류 13종 · 광둥성 来粤 박 30,000·석 20,000위안 · <b>국가 쌍일류(중의학)</b>",
         en_note="<b>Closes 15 May 2027</b> · entry September 2027 · <b>master's 52 majors · PhD 25 majors</b>, full-time and part-time · <b>tuition master's 32,000 · PhD 38,000 RMB a year</b>, 800 RMB registration fee, dormitory 7,500–16,000 RMB a year, insurance 800 RMB a year · <b>HSK Level 5 at 180</b> · 13 documents · Guangdong provincial scholarship 30,000 RMB PhD, 20,000 master's · <b>national Double First-Class (Chinese medicine)</b>"),
]

SHORT = {
    'jinan-univ-grad-2027': ('지난대 2027 석·박사', '暨南大学 2027 硕士·博士', "Jinan University 2027 master's and PhD"),
    'sysu-undergrad-2027': ('중산대 2027 학부', '中山大学 2027 本科', "Sun Yat-sen University 2027 bachelor's"),
    'sysu-grad-2027': ('중산대 2027 석·박사', '中山大学 2027 硕士·博士', "Sun Yat-sen University 2027 master's and PhD"),
    'gzucm-grad-2027': ('광주중의약대 2027 석·박사', '广州中医药大学 2027 硕士·博士', 'Guangzhou University of Chinese Medicine 2027 master\'s and PhD'),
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
        d['version'] = '2026-12-31f'
        d['updated'] = '2026-12-31 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
