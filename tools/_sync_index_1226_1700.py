# -*- coding: utf-8 -*-
"""2026-12-26 17:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/140~144) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="sdsmu-clinical-2027-spring", cafe=140, date="2027-01-15",
      ko_rot="산둥제2의과대 2027 봄 임상의학 학부", zh_rot="山东第二医科大学 2027 春季临床医学本科", en_rot="Shandong Second Medical University 2027 Spring Clinical Medicine",
      ko_date="2027년 1월 15일", zh_date="2027年1月15日", en_date="15 January 2027",
      ko="산둥제2의과대 2027 봄학기 국제학생 임상의학 학부(2027-01-15 마감·정원 차면 조기 마감·학점제 6년·35명·중국어 수업·2027년 3월 입학·18~28세·고졸 이상·HSK 3급 이상 우선·학비 연 24,000위안·전공 등록비 7,000위안·학점당 400위안·2인실 기숙사 연 5,000위안·자기소개서 800자 이상·원격 면접·JW202·X1 비자)",
      zh="山东第二医科大学 2027 年春季国际学生临床医学本科（2027-01-15 截止·额满提前·学分制 6 年·计划 35 人·中文授课·2027 年 3 月入学·18~28 周岁·高中毕业及以上·HSK 3 级及以上优先·学费约 24,000 元/年·专业注册费 7,000 元/年·学分学费 400 元/学分·双人间 5,000 元/年·个人陈述 800 字以上·远程视频面试·JW202·X1 签证）",
      en="Shandong Second Medical University 2027 Spring International Undergraduate Programme in Clinical Medicine (deadline 15 January 2027 · may close early when full · credit system, 6 years · 35 places · Chinese-taught · entry March 2027 · age 18-28 · high school or above · HSK Level 3 or above preferred · tuition about 24,000 RMB a year · professional registration fee 7,000 RMB a year · credit tuition 400 RMB a credit · twin room 5,000 RMB a year · personal statement 800+ characters · remote video interview · JW202 · X1 visa)",
      ko_note="본과 <b>2027-01-15 截止</b> (额满提前) · 임상의학 <b>6년제·35명</b>·중국어 수업·<b>2027년 3월 입학</b> · 18~28세·고졸 이상·<b>HSK 3급 이상 우선</b> · 학비 <b>연 24,000위안</b>·등록비 7,000위안·학점 400위안·<b>2인실 5,000위안</b> · 자기소개서 800자 이상·원격 면접·7일 내 7,000위안 납부·JW202·X1",
      zh_note="本科 <b>2027-01-15 截止</b>（额满提前）· 临床医学 <b>6 年制·35 人</b>·中文授课·<b>2027 年 3 月入学</b> · 18~28 周岁·高中毕业及以上·<b>HSK 3 级及以上优先</b> · 学费 <b>约 24,000 元/年</b>·专业注册费 7,000 元/年·学分 400 元·<b>双人间 5,000 元/年</b> · 个人陈述 800 字以上·远程面试·7 日内缴 7,000 元·JW202·X1",
      en_note="Undergraduate <b>deadline 15 January 2027</b> (may close early when full) · Clinical Medicine <b>6 years, 35 places</b> · Chinese-taught · <b>entry March 2027</b> · age 18-28, high school or above, <b>HSK Level 3 or above preferred</b> · tuition <b>about 24,000 RMB a year</b>, registration fee 7,000 RMB, 400 RMB a credit, <b>twin room 5,000 RMB a year</b> · personal statement 800+ characters, remote interview, 7,000 RMB within 7 days, JW202, X1"),
 dict(slug="bisu-csc-2027", cafe=141, date="2027-03-01",
      ko_rot="북경제2외대 2027 CSC 고수평", zh_rot="北京第二外国语学院 2027 CSC 高水平", en_rot="Beijing International Studies University 2027 CSC High-Level",
      ko_date="2027년 3월 1일", zh_date="2027年3月1日", en_date="1 March 2027",
      ko="북경제2외국어대 2027 중국정부장학금 고수평(2027-03-01 마감·기관 10031·B류·학교 시스템 + CSC 시스템·석사만·2년제 18개·3년제 28개 전공·중문 중심 일부 영문·면제: 학비·지정 아파트·생활비 월 3,000위안·종합의료보험·35세 이하·학사·중문 HSK 4급·추천서 2통·학습계획 1,000자 이상·체검 6개월·무범죄 6개월)",
      zh="北京第二外国语学院 2027 学年中国政府奖学金「高水平研究生」项目（2027-03-01 截止·机构编号 10031·B 类·学校系统 + CSC 系统·仅招硕士·2 年制 18 个专业·3 年制 28 个专业·中文为主部分英文·免学费·指定公寓免费住宿·生活费 3,000 元/月·综合医疗保险·不超过 35 周岁·学士学位·中文授课 HSK 4 级·推荐信 2 封·学习计划 1,000 字以上·体检 6 个月·无犯罪记录 6 个月）",
      en="Beijing International Studies University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 March 2027 · agency number 10031 · Type B · BISU system + CSC system · master's only · 18 two-year and 28 three-year majors · mainly Chinese-taught, some English · tuition waiver, free designated apartment, stipend 3,000 RMB a month, comprehensive medical insurance · no more than 35 · bachelor's degree · HSK Level 4 for Chinese-taught majors · two recommendation letters · study plan 1,000+ characters · medical check 6 months · non-criminal record 6 months)",
      ko_note="CSC 고수평(B) <b>2027-03-01 截止</b> · 기관 <b>10031</b> · <b>학교 시스템 + CSC 시스템</b> · 석사만·2년제 18개·3년제 28개 전공·중문 중심(일부 영문) · <b>≤35세·학사·중문 HSK 4급</b> · 학비·<b>지정 아파트</b>·<b>생활비 월 3,000위안</b>·종합의료보험 · 추천서 2통·학습계획 1,000자 이상·체검 6개월·무범죄 6개월",
      zh_note="CSC 高水平（B 类）<b>2027-03-01 截止</b> · 机构 <b>10031</b> · <b>学校系统 + CSC 系统</b> · 仅招硕士·2 年制 18 个专业·3 年制 28 个专业·中文为主（部分英文） · <b>≤35 周岁·学士·中文 HSK 4 级</b> · 免学费·<b>指定公寓</b>·<b>生活费 3,000 元/月</b>·综合医疗保险 · 推荐信 2 封·学习计划 1,000 字以上·体检 6 个月·无犯罪记录 6 个月",
      en_note="CSC High-Level (Type B) <b>deadline 1 March 2027</b> · agency <b>10031</b> · <b>BISU system + CSC system</b> · master's only, 18 two-year and 28 three-year majors, mainly Chinese-taught (some English) · <b>≤35, bachelor's degree, HSK Level 4</b> for Chinese-taught majors · tuition waiver, <b>designated apartment</b>, <b>stipend 3,000 RMB a month</b>, comprehensive medical insurance · two recommendation letters, study plan 1,000+ characters, medical check 6 months, non-criminal record 6 months"),
 dict(slug="bsu-intl-2027", cafe=142, date="2027-06-01",
      ko_rot="북경체육대 2027 국제학생 학부·석·박사", zh_rot="北京体育大学 2027 国际学生本科·硕士·博士", en_rot="Beijing Sport University 2027 International Bachelor's, Master's and PhD",
      ko_date="2027년 6월 1일", zh_date="2027年6月1日", en_date="1 June 2027",
      ko="북경체육대 2027 국제학생 학부·석·박사(2027-06-01 마감·가을 9월 입학·학부 20·석사 12·박사 7 전공·중국어 수업·학부 4년·석사 3년(국제중문교육 2년)·박사 4년·학부 18~30세·고졸 이상·HSK 4급 + CSCA·석·박 HSK 5급·학비 학부 25,000~28,000·석 30,000~34,000·박 40,000~45,000위안·기숙사 2인실 1인 1일 70위안·온라인 화상 면접·6월 말~7월 초 발표·JW201·JW202)",
      zh="北京体育大学 2027 年国际学生本科·硕士·博士（2027-06-01 截止·秋季 9 月入学·本科 20 个专业·硕士 12 个·博士 7 个·中文授课·本科 4 年·硕士 3 年（国际中文教育 2 年）·博士 4 年·本科 18~30 周岁·高中毕业以上·HSK 4 级 + CSCA·硕士·博士 HSK 5 级·学费本科 25,000~28,000·硕士 30,000~34,000·博士 40,000~45,000 元/年·双人间 70 元/人/天·在线视频面试·6 月底至 7 月初公布·JW201·JW202）",
      en="Beijing Sport University 2027 International Bachelor's, Master's and PhD Programmes (deadline 1 June 2027 · September entry · 20 undergraduate, 12 master's and 7 PhD majors · Chinese-taught · bachelor's 4 years, master's 3 years (International Chinese Language Education 2), PhD 4 years · bachelor's age 18-30, high school or above · HSK Level 4 + CSCA · master's and PhD HSK Level 5 · tuition bachelor's 25,000-28,000, master's 30,000-34,000, PhD 40,000-45,000 RMB a year · twin room 70 RMB a person a day · online video interview · results end June to early July · JW201, JW202)",
      ko_note="학부·석·박 <b>2027-06-01 截止</b>·가을 9월 입학 · <b>학부 20·석사 12·박사 7 전공</b>·중국어 수업 · 학부 <b>18~30세</b>·고졸 이상·<b>HSK 4급 + CSCA</b> / 석·박 <b>HSK 5급</b> · 학비 학부 <b>25,000~28,000</b>·석 30,000~34,000·박 40,000~45,000위안 · 기숙사 2인실 70위안/일·보험 800위안 · 온라인 화상 면접·6월 말~7월 초 발표",
      zh_note="本科·硕士·博士 <b>2027-06-01 截止</b>·秋季 9 月入学 · <b>本科 20·硕士 12·博士 7 个专业</b>·中文授课 · 本科 <b>18~30 周岁</b>·高中毕业以上·<b>HSK 4 级 + CSCA</b> / 硕士·博士 <b>HSK 5 级</b> · 学费本科 <b>25,000~28,000</b>·硕士 30,000~34,000·博士 40,000~45,000 元/年 · 双人间 70 元/人/天·保险约 800 元 · 在线视频面试·6 月底至 7 月初公布",
      en_note="Bachelor's, master's and PhD <b>deadline 1 June 2027</b> · September entry · <b>20 undergraduate, 12 master's and 7 PhD majors</b> · Chinese-taught · bachelor's <b>age 18-30</b>, high school or above, <b>HSK Level 4 + CSCA</b> / master's and PhD <b>HSK Level 5</b> · tuition bachelor's <b>25,000-28,000</b>, master's 30,000-34,000, PhD 40,000-45,000 RMB a year · twin room 70 RMB a day, insurance about 800 RMB · online video interview, results end June to early July"),
 dict(slug="seu-grad-2027", cafe=143, date="2027-02-28",
      ko_rot="동남대 2027 국제학생 연구생 석·박사", zh_rot="东南大学 2027 国际学生研究生 硕士·博士", en_rot="Southeast University 2027 International Graduate Master's and PhD",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="동남대 2027 국제학생 연구생(석·박사)(자비 2026-11~2027-05·CSC 고수평 B류 2026-11~2027-02·CSC 실크로드 2027-03~05·학교 장학금 1·2차·한 사람 한 프로젝트·석 2~3년·박 4년·중문·영문 수업·2027년 9월 입학·석 35·박 40세 이하·중문 HSK 4급 200점 이상(의학·인문·경영 HSK 5급)·영문 TOEFL 80·IELTS 6.0·Duolingo 100·학비 석 문과 18,000·이공 23,000·의과 30,000위안·박 28,000위안부터·신청비 800위안·숙박 9,000위안·지도교수 수락서·연구계획 800자)",
      zh="东南大学 2027 年国际学生研究生（硕士·博士）（自费 2026-11~2027-05·CSC 高水平 B 类 2026-11~2027-02·CSC 丝绸之路 2027-03~05·学校奖学金 2 批·一人只能选一个项目·硕士 2~3 年·博士 4 年·中文·英文授课·2027 年 9 月入学·硕士 ≤35·博士 ≤40 周岁·中文 HSK 4 级 200 分以上（医学·人文·经管 HSK 5 级）·英文 TOEFL 80·IELTS 6.0·Duolingo 100·学费硕士文科 18,000·理工 23,000·医科 30,000 元/年·博士 28,000 元/年起·报名费 800 元·住宿 9,000 元·导师接收函·研究计划 800 字）",
      en="Southeast University 2027 International Graduate Programmes (master's and PhD) (self-funded November 2026 to May 2027 · CSC High-Level Type B November 2026 to February 2027 · CSC Silk Road March to May 2027 · university scholarship in two rounds · one project per applicant · master's 2-3 years, PhD 4 years · Chinese or English-taught · entry September 2027 · master's ≤35, PhD ≤40 · Chinese HSK Level 4 at 200+ (HSK Level 5 for medicine, humanities, economics and management) · English TOEFL 80, IELTS 6.0, Duolingo 100 · master's tuition humanities 18,000, science and engineering 23,000, medicine 30,000 RMB a year · PhD from 28,000 · application fee 800 RMB · accommodation 9,000 RMB · supervisor acceptance letter · research plan 800 characters)",
      ko_note="국제학생 연구생 <b>CSC 고수평(B) 2027-02-28 마감</b>·자비 <b>2027-05까지</b> · 석 2~3년·박 4년·중문·영문 수업 · <b>석 35·박 40세 이하</b> · HSK 4급 200(의학·인문·경영 HSK 5급)·TOEFL 80·IELTS 6.0·Duolingo 100 · 학비 석 <b>18,000위안부터</b>·박 28,000위안부터·신청비 800위안·숙박 9,000위안 · 추천서 2통·연구계획 800자·지도교수 수락서·체검 6개월·무범죄 6개월",
      zh_note="国际学生研究生 <b>CSC 高水平（B 类）2027-02-28 截止</b>·自费 <b>2027-05 截止</b> · 硕士 2~3 年·博士 4 年·中文·英文授课 · <b>硕士 35·博士 40 周岁</b> · HSK 4 级 200（医学·人文·经济管理 HSK 5 级）·TOEFL 80·IELTS 6.0·Duolingo 100 · 学费硕士 <b>18,000 元/年起</b>·博士 28,000 元/年起·报名费 800 元·住宿 9,000 元 · 推荐信 2 封·研究计划 800 字·导师接收函·体检 6 个月·无犯罪记录 6 个月",
      en_note="International graduate <b>CSC High-Level (Type B) deadline 28 February 2027</b> · self-funded <b>to May 2027</b> · master's 2-3 years, PhD 4 years, Chinese or English-taught · <b>master's ≤35, PhD ≤40</b> · HSK Level 4 at 200 (HSK Level 5 for medicine, humanities, economics and management) · TOEFL 80, IELTS 6.0, Duolingo 100 · tuition master's <b>from 18,000 RMB</b>, PhD from 28,000, application fee 800 RMB, accommodation 9,000 RMB · two recommendation letters, research plan 800 characters, supervisor acceptance letter, medical check 6 months, non-criminal record 6 months"),
 dict(slug="cafa-undergrad-2027", cafe=144, date="2027-04-30",
      ko_rot="중앙미술학원 2027 외국인 학부", zh_rot="中央美术学院 2027 外国留学生本科", en_rot="Central Academy of Fine Arts 2027 International Undergraduate",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="중앙미술학원 2027 외국인 학부(2027-04-01~04-30 신청·2027-06-05 실기 시험(잠정)·6월 중순 발표·9개 원계 중 하나·4년제(조각·건축 5년)·학비 연 52,000위안·기숙사 없음·신 HSK 5급 이상·CSCA 수학·문과중문·2027-09-01 전 만 18세·중국정부장학금 A류만)",
      zh="中央美术学院 2027 年外国留学生本科（2027-04-01~04-30 申请·2027-06-05 专业考试（暂定）·6 月中旬公布·9 个院系选一·4 年制（雕塑·建筑 5 年）·学费 52,000 元/年·无留学生宿舍·新 HSK 5 级以上·CSCA 数学·文科中文·2027-09-01 前满 18 周岁·仅中国政府奖学金 A 类）",
      en="Central Academy of Fine Arts 2027 International Undergraduate Programme (apply 1-30 April 2027 · professional exam 5 June 2027 (tentative) · results mid-June · choose one of 9 schools · 4 years (sculpture and architecture 5) · tuition 52,000 RMB a year · no international dormitory · new HSK Level 5 or above · CSCA Mathematics and Humanities Chinese · age 18 by 1 September 2027 · Chinese Government Scholarship Type A only)",
      ko_note="외국인 학부 <b>2027-04-01~04-30 신청</b>·<b>2027-06-05 실기(잠정)</b>·6월 중순 발표 · <b>9개 원계 중 1개</b>·4년제(조각·건축 5년) · <b>학비 연 52,000위안</b>·기숙사 없음·중국정부장학금 A류만 · <b>신 HSK 5급 이상</b>·<b>CSCA 수학·문과중문</b> · 2027-09-01 전 만 18세",
      zh_note="外国留学生本科 <b>2027-04-01~04-30 申请</b>·<b>2027-06-05 专业考试（暂定）</b>·6 月中旬公布 · <b>9 个院系选一</b>·4 年制（雕塑·建筑 5 年） · <b>学费 52,000 元/年</b>·无留学生宿舍·仅中国政府奖学金 A 类 · <b>新 HSK 5 级以上</b>·<b>CSCA 数学·文科中文</b> · 2027-09-01 前满 18 周岁",
      en_note="International undergraduate <b>apply 1-30 April 2027</b> · <b>professional exam 5 June 2027 (tentative)</b> · results mid-June · <b>choose one of 9 schools</b>, 4 years (sculpture and architecture 5) · <b>tuition 52,000 RMB a year</b>, no international dormitory, Chinese Government Scholarship Type A only · <b>new HSK Level 5 or above</b> · <b>CSCA Mathematics and Humanities Chinese</b> · age 18 by 1 September 2027"),
]


def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def esc_text(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def insert_after_last_anchor(lines, needle, block):
    idx = None
    for i, ln in enumerate(lines):
        if needle in ln:
            idx = i
    if idx is None:
        raise SystemExit('anchor not found: ' + needle)
    j = idx + 1
    while j < len(lines) and lines[j].strip() != '</a>':
        j += 1
    if j >= len(lines):
        raise SystemExit('anchor close not found: ' + needle)
    lines[j+1:j+1] = block


def insert_after_last_line_with(lines, needle, block):
    idx = None
    for i, ln in enumerate(lines):
        if needle in ln:
            idx = i
    if idx is None:
        raise SystemExit('anchor not found: ' + needle)
    lines[idx+1:idx+1] = block


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    have = {s['slug'] for s in S if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) in '\n'.join(lines)}
    todo = [s for s in S if s['slug'] not in have]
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
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
                '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
                '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- zh ----------
    path = os.path.join(ROOT, 'zh', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in '\n'.join(lines)]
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
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
                '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
                '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- en ----------
    path = os.path.join(ROOT, 'en', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in '\n'.join(lines)]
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
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
                '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
                '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    slugs = {it.get('slug') for it in d['items']}
    short = {
        'sdsmu-clinical-2027-spring': ('산둥제2의과대 임상의학', '山东第二医科大学 临床医学', 'Shandong Second Medical University Clinical Medicine'),
        'bisu-csc-2027': ('북경제2외대 CSC 고수평', '北京第二外国语学院 CSC 高水平', 'Beijing International Studies University CSC High-Level'),
        'bsu-intl-2027': ('북경체육대 국제학생', '北京体育大学 国际学生', 'Beijing Sport University International Students'),
        'seu-grad-2027': ('동남대 국제학생 연구생', '东南大学 国际学生研究生', 'Southeast University International Graduate'),
        'cafa-undergrad-2027': ('중앙미술학원 학부', '中央美术学院 本科', 'Central Academy of Fine Arts Undergraduate'),
    }
    add = []
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = short[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-26c'
        d['updated'] = '2026-12-26 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
