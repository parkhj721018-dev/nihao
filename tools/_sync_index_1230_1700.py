# -*- coding: utf-8 -*-
"""2026-12-30 17:00 동기화 — 3개 언어 첫 화면에 신규 4곳(카페 V6Iw/258~261, 하얼빈이공대 학부·CSC 고수평·중국어 연수·단기 연수) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 4건을 더해 version 을 2026-12-30g 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="hrbust-undergrad-2027", cafe=258, order=258, date="2027-06-15",
         ko_rot="하얼빈이공대 2027 국제학생 학부", zh_rot="哈尔滨理工大学 2027 国际学生本科", en_rot="Harbin University of Science and Technology 2027 undergraduate",
         ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
         ko="하얼빈이공대학교 2027 국제학생 학부(4년·중문 수업·2027-06-15 마감(3-01 접수 시작)·2027년 8월 말 입학·두 갈래: 한어국제교육 국제학생 독립반(중국어 기초 없이 지원·HSK 불요·문학 학사)·일반 학부 전공(HSK 4급·2년 유효·중국 학생 반 편성)·10개 학원 44개 전공·만 25세 이하·고졸 상당·학비 15,000위안/학년·기숙 1인 30·3인 2실 1인 25·2인 20위안/일·보험 1,000위안/년·CSCA: 한어국제교육은 수학(중·영문 선택), 경제·관리계는 이과 중국어+수학, 이공계는 +물리/화학 택1(일반 학부 시험 언어 중국어 필수)·서류 10종+·국제협력교류처→학원→교무처 3단계 심사·7월 중순 입학통지서·JW202·8월 말 외국어학원 등록·지정일 무료 공항 픽업·중국어 부족 시 외국어학원 1년 연수 후 일반 학부 진학)",
         zh="哈尔滨理工大学 2027 年国际学生本科（4 年·中文授课·2027-06-15 截止（3-01 起接收）·2027 年 8 月底入学·两条路径：汉语国际教育国际学生独立班（中文零基础可报·不设 HSK·文学学士）·普通本科专业（HSK 4 级·2 年内有效·编入中国学生班级）·10 个学院 44 个专业·25 周岁以下·高中毕业相当·学费 15,000 元/学年·宿舍 1 人室 30·3 人 2 室中 1 人室 25·2 人室 20 元/天·保险 1,000 元/年·CSCA：汉语国际教育 数学（中·英文任选），经济·管理类 理科中文+数学，理工类 再加物理/化学（择 1）（普通本科考试语言须选中文）·材料 10 项以上·国际交流合作处→学院→教务处三级审核·7 月中旬录取通知书·JW202·8 月底外国语学院报到·指定日免费接机·中文不足者外国语学院学 1 年中文后进入普通本科）",
         en="Harbin University of Science and Technology 2027 undergraduate for international students (4 years · Chinese-taught · closes 15 June 2027, documents from 1 March · entry late August 2027 · two routes: Chinese Language International Education separate international class (no prior Chinese, no HSK, Bachelor of Arts) · general majors (HSK Level 4, valid 2 years, join Chinese students) · 44 majors in 10 schools · aged under 25 · senior high school equivalent · tuition 15,000 RMB a year · dormitory single 30, single room in a three-person two-room flat 25, twin 20 RMB a day · insurance 1,000 RMB a year · CSCA: Chinese Language International Education Mathematics (Chinese or English), economics and management Science Chinese + Mathematics, science and engineering adds Physics or Chemistry (general majors must sit in Chinese) · 10+ documents · three-stage review · admission letter and JW202 in mid-July · register at the School of Foreign Languages in late August · free airport pickup on the designated day · one year of Chinese first if needed)",
         ko_note="<b>2027-06-15 마감</b>·4년·2027년 8월 말 입학 · <b>한어국제교육(독립반, HSK 불요)·일반 학부(HSK 4급)</b> · 10개 학원 44개 전공 · 만 25세 이하 · 학비 <b>15,000위안/년</b>·기숙 20~30위안/일·보험 1,000위안/년 · <b>CSCA</b> 일반 학부 필수(한어국제교육은 수학만)",
         zh_note="<b>2027-06-15 截止</b>·4 年·2027 年 8 月底入学 · <b>汉语国际教育（独立班，不设 HSK）·普通本科（HSK 4 级）</b> · 10 个学院 44 个专业 · 25 周岁以下 · 学费 <b>15,000 元/年</b>·宿舍 20~30 元/天·保险 1,000 元/年 · <b>CSCA</b> 普通本科必交（汉语国际教育只交数学）",
         en_note="<b>Closes 15 June 2027</b> · 4 years · entry late August 2027 · <b>Chinese Language International Education (separate class, no HSK) · general majors (HSK Level 4)</b> · 44 majors in 10 schools · aged under 25 · tuition <b>15,000 RMB a year</b> · dormitory 20–30 RMB a day · insurance 1,000 RMB a year · <b>CSCA</b> required for general majors (Mathematics only for Chinese Language International Education)"),
    dict(slug="hrbust-csc-2027", cafe=260, order=260, date="2027-03-15",
         ko_rot="하얼빈이공대 2027 CSC 고수평", zh_rot="哈尔滨理工大学 2027 中国政府奖学金高水平", en_rot="Harbin Univ. of Science and Technology CSC High-Level 2027",
         ko_date="2027년 3월 15일", zh_date="2027年3月15日", en_date="15 March 2027",
         ko="하얼빈이공대학교 2027 중국정부장학금 고수평 연구생(학교 직접 지원·B류·기관코드 10214·2027-03-15 마감·2027년 9월 입학·석·박 3년·중문 또는 영문 수업·영문 석사 7개(전기·계기·정보통신·수학·컴퓨터·재료·화학)·영문 박사 5개(전기·계기·수학·컴퓨터·재료)·석 35세·박 40세 이하·중문 HSK 4급·영문 TOEFL·IELTS·전액: 학비·기숙 무료·생활비 석 월 3,000·박 3,500위안·보험·항공료 본인·신청비 없음·서류 13종(1~10 필수: CSC 신청서·여권(2027-09 이후)·공증 최고 학력·성적표·언어 증명·학습·연구 계획 1,000자(박사 지도교수 서명)·추천서 2통·체격검사 6개월·무범죄 6개월·지도교수 수락 확인서)·3월 초 온라인 평가·국가유학기금위 전문가 평가·예비 입학허가서)",
         zh="哈尔滨理工大学 2027 年中国政府奖学金「高水平研究生」（学校直接申请·B 类·机构代码 10214·2027-03-15 截止·2027 年 9 月入学·硕博 3 年·中文或英文授课·英文授课硕士 7 个（电气·仪器·信息通信·数学·计算机·材料·化学）·英文授课博士 5 个（电气·仪器·数学·计算机·材料）·硕士 35 周岁·博士 40 周岁以下·中文 HSK 4 级·英文 TOEFL·IELTS·全额：学费·宿舍免费·生活费硕士 3,000·博士 3,500 元/月·保险·机票自理·无申请费·材料 13 项（1~10 必交：CSC 申请表·护照（2027-09 后）·公证最高学历·成绩单·语言证明·学习研究计划 1,000 字（博士导师签名）·推荐信 2 封·体格检查 6 个月·无犯罪 6 个月·导师接收确认表）·3 月初线上考核·国家留学基金委专家评审·预录取通知书）",
         en="Harbin University of Science and Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (apply directly · Type B · agency code 10214 · closes 15 March 2027 · entry September 2027 · master's and PhD 3 years · Chinese or English · seven English-taught master's (electrical · instrumentation · information and communication · mathematics · computing · materials · chemistry) · five English-taught PhD (electrical · instrumentation · mathematics · computing · materials) · master's under 35, PhD under 40 · Chinese HSK Level 4 · English TOEFL or IELTS · full: tuition and dormitory waived, stipend master's 3,000, PhD 3,500 RMB a month · insurance · airfare self-funded · no application fee · 13 documents (1–10 required: CSC form · passport beyond Sept 2027 · notarised highest diploma · transcripts · language proof · study and research plan 1,000 characters (supervisor signature for PhD) · two recommendation letters · medical form 6 months · non-criminal record 6 months · supervisor acceptance confirmation) · online assessment early March · CSC expert review · pre-admission letter)",
         ko_note="<b>2027-03-15 마감</b>·2027년 9월 입학 · <b>B류·기관코드 10214</b>·석·박 3년·중·영문 수업 · 석 35·박 40세 이하 · 중문 HSK 4급·영문 TOEFL·IELTS · <b>학비·기숙 무료·생활비 석 3,000·박 3,500위안/월</b>·신청비 없음 · 서류 13종(학습계획 1,000자·추천서 2통·지도교수 수락 확인서) · 3월 초 온라인 평가",
         zh_note="<b>2027-03-15 截止</b>·2027 年 9 月入学 · <b>B 类·机构代码 10214</b>·硕博 3 年·中英文授课 · 硕士 35·博士 40 周岁以下 · 中文 HSK 4 级·英文 TOEFL·IELTS · <b>学费·宿舍免费·生活费硕士 3,000·博士 3,500 元/月</b>·无申请费 · 材料 13 项（学习计划 1,000 字·推荐信 2 封·导师接收确认表） · 3 月初线上考核",
         en_note="<b>Closes 15 March 2027</b> · entry September 2027 · <b>Type B, agency code 10214</b> · master's and PhD 3 years, Chinese or English · master's under 35, PhD under 40 · Chinese HSK Level 4, English TOEFL or IELTS · <b>tuition and dormitory waived, stipend master's 3,000, PhD 3,500 RMB a month</b> · no application fee · 13 documents (study plan 1,000 characters, two recommendation letters, supervisor acceptance confirmation) · online assessment early March"),
    dict(slug="hrbust-language-2027", cafe=259, order=259, date="2026-12-30",
         ko_rot="하얼빈이공대 2027 중국어 연수", zh_rot="哈尔滨理工大学 2027 汉语进修", en_rot="Harbin Univ. of Science and Technology Chinese Language 2027",
         ko_date="2026년 12월 30일", zh_date="2026年12月30日", en_date="30 December 2026",
         ko="하얼빈이공대학교 2027 중국어 연수(외국어학원·비학위·0.5~2년·입문·초급·중급·고급 4개 등급·주 20학시 필수+문화 체험 선택·소반·영기점 반·봄학기 2월 말 개강 12-30 마감·가을학기 8월 말 개강 6-30 마감·만 18세 이상·고졸 상당·무범죄·HSK 불요·학비 6개월 6,500위안·1년 12,000위안·기숙 1인 30·3인 2실 1인 25·2인 20위안/일·보험 1년 1,000·6개월 500위안·서류 6종(입학신청서 Word+서명 PDF·최고 학력·여권·체격검사 6개월·무범죄·2인치 사진)·국제교류처→외국어학원 심사·7월 중순 입학통지서·JW202 또는 DQ표·1년 X1은 30일 내 체류허가·6개월 이내 X2는 면제·수료증·만근상 200위안)",
         zh="哈尔滨理工大学 2027 年汉语进修（外国语学院·非学历·0.5~2 年·入门·初级·中级·高级 4 个等级·每周 20 学时必修+文化体验选修·小班·零起点班·春季 2 月底开学 12-30 截止·秋季 8 月底开学 6-30 截止·18 周岁以上·高中毕业相当·无犯罪·不设 HSK·学费 6 个月 6,500 元·1 年 12,000 元·宿舍 1 人室 30·3 人 2 室中 1 人室 25·2 人室 20 元/天·保险 1 年 1,000·6 个月 500 元·材料 6 项（入学申请表 Word+签名 PDF·最高学历·护照·体检 6 个月·无犯罪·2 寸照片）·国际交流合作处→外国语学院审核·7 月中旬录取通知书·JW202 或 DQ 表·1 年 X1 入境 30 日内居留许可·6 个月以内 X2 免办·结业证书·全勤奖 200 元）",
         en="Harbin University of Science and Technology 2027 Chinese Language Programme (School of Foreign Languages · non-degree · 0.5–2 years · four levels beginner to advanced · 20 class hours a week plus culture electives · small classes · absolute beginner class · spring starts late February, closes 30 December · autumn starts late August, closes 30 June · aged 18+ · senior high school equivalent · no criminal record · no HSK · tuition 6,500 RMB for six months, 12,000 a year · dormitory single 30, single room in a three-person two-room flat 25, twin 20 RMB a day · insurance 1,000 a year, 500 for six months · six documents (application form Word and signed PDF · highest diploma · passport · medical form 6 months · non-criminal record · 2-inch photo) · International Cooperation and Exchange Office → School of Foreign Languages review · admission letter and JW202 or DQ form in mid-July · X1 for one year: residence permit within 30 days · X2 up to six months: no residence permit · certificate of completion · full-attendance award 200 RMB)",
         ko_note="<b>봄학기 2026-12-30 마감</b>·가을학기 2027-06-30 마감 · 비학위·0.5~2년·4개 등급·소반·영기점 반 · <b>주 20학시+문화 체험 선택</b>·18세 이상·HSK 불요 · 학비 <b>6개월 6,500·1년 12,000위안</b>·기숙 20~30위안/일·보험 1,000/500위안 · 서류 6종·수료증·만근상 200위안",
         zh_note="<b>春季学期 2026-12-30 截止</b>·秋季 2027-06-30 截止 · 非学历·0.5~2 年·4 个等级·小班·零起点班 · <b>每周 20 学时+文化体验选修</b>·18 周岁以上·不设 HSK · 学费 <b>6 个月 6,500·1 年 12,000 元</b>·宿舍 20~30 元/天·保险 1,000/500 元 · 材料 6 项·结业证书·全勤奖 200 元",
         en_note="<b>Spring closes 30 December 2026</b> · autumn closes 30 June 2027 · non-degree, 0.5–2 years, four levels, small classes, absolute beginner class · <b>20 class hours a week plus culture electives</b> · aged 18+, no HSK · tuition <b>6,500 RMB for six months, 12,000 a year</b> · dormitory 20–30 RMB a day · insurance 1,000 / 500 RMB · six documents · certificate of completion · full-attendance award 200 RMB"),
    dict(slug="hrbust-short-2027", cafe=261, order=261, date="2026-12-30",
         ko_rot="하얼빈이공대 2027 중국어 단기 연수", zh_rot="哈尔滨理工大学 2027 汉语进修短期项目", en_rot="Harbin Univ. of Science and Technology short-term Chinese 2027",
         ko_date="2026년 12월 30일", zh_date="2026年12月30日", en_date="30 December 2026",
         ko="하얼빈이공대학교 2027 중국어 단기 연수(외국어학원·비학위·2~4주·입문·초급·중급·고급 4개 등급·소반·영기점 반·주 30학시(실천 포함)·여름 7월 중순~8월 중순 6-30 마감·겨울 1월 중순~2월 중순 12-30 마감·10명 이상 개반·단체 협의·18세 이상·고졸 상당·무범죄·학비 10일 1,700위안·1개월 3,200위안·기숙 30·25·20위안/일·서류 5종(입학신청서 Word+친필 서명 PDF·최고 학력·여권·체격검사 6개월·무범죄)·국제교류처 심사·입학통지서+DQ표·지정일 무료 공항 픽업·수료증)",
         zh="哈尔滨理工大学 2027 年汉语进修短期项目（外国语学院·非学历·2~4 周·入门·初级·中级·高级 4 个等级·小班·零起点班·每周 30 学时（含实践活动）·夏季 7 月中旬~8 月中旬 6-30 截止·冬季 1 月中旬~2 月中旬 12-30 截止·10 人以上开班·团体协商·18 周岁以上·高中毕业相当·无犯罪·学费 10 天 1,700 元·1 个月 3,200 元·宿舍 30·25·20 元/天·材料 5 项（入学申请表 Word+亲笔签名 PDF·最高学历·护照·体检 6 个月·无犯罪）·国际交流合作处审核·录取通知书+DQ 表·指定日免费机场接机·结业证）",
         en="Harbin University of Science and Technology 2027 Short-term Chinese Language Programme (School of Foreign Languages · non-degree · 2–4 weeks · four levels · small classes · absolute beginner class · 30 class hours a week including practice · summer mid-July to mid-August, closes 30 June · winter mid-January to mid-February, closes 30 December · class opens with 10 or more, groups by arrangement · aged 18+ · senior high school equivalent · no criminal record · tuition 1,700 RMB for 10 days, 3,200 for a month · dormitory 30, 25, 20 RMB a day · five documents (application form Word and handwritten-signature PDF · highest diploma · passport · medical form 6 months · non-criminal record) · International Cooperation and Exchange Office review · admission letter and DQ form · free airport pickup on the designated day · certificate of completion)",
         ko_note="<b>겨울 2026-12-30 마감</b>·여름 2027-06-30 마감 · 비학위·<b>2~4주</b>·4개 등급·소반·영기점 반 · 주 30학시(실천 포함)·10명 이상 개반 · 18세 이상·고졸 상당 · 학비 <b>10일 1,700·1개월 3,200위안</b>·기숙 20~30위안/일 · 서류 5종·수료증",
         zh_note="<b>冬季 2026-12-30 截止</b>·夏季 2027-06-30 截止 · 非学历·<b>2~4 周</b>·4 个等级·小班·零起点班 · 每周 30 学时（含实践活动）·10 人以上开班 · 18 周岁以上·高中毕业相当 · 学费 <b>10 天 1,700·1 个月 3,200 元</b>·宿舍 20~30 元/天 · 材料 5 项·结业证",
         en_note="<b>Winter closes 30 December 2026</b> · summer closes 30 June 2027 · non-degree, <b>2–4 weeks</b>, four levels, small classes, absolute beginner class · 30 class hours a week including practice · class opens with 10 or more · aged 18+, senior high school equivalent · tuition <b>1,700 RMB for 10 days, 3,200 for a month</b> · dormitory 20–30 RMB a day · five documents · certificate of completion"),
]

U = []

SHORT = {
    'hrbust-undergrad-2027': ('하얼빈이공대 학부', '哈尔滨理工大学 本科', 'Harbin Univ. of Science and Technology undergraduate'),
    'hrbust-csc-2027': ('하얼빈이공대 CSC 고수평', '哈尔滨理工大学 CSC 高水平', 'Harbin Univ. of Science and Technology CSC High-Level'),
    'hrbust-language-2027': ('하얼빈이공대 중국어 연수', '哈尔滨理工大学 汉语进修', 'Harbin Univ. of Science and Technology Chinese Language'),
    'hrbust-short-2027': ('하얼빈이공대 중국어 단기 연수', '哈尔滨理工大学 汉语短期', 'Harbin Univ. of Science and Technology short-term Chinese'),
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
        d['version'] = '2026-12-30g'
        d['updated'] = '2026-12-30 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
