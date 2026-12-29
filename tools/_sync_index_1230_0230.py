# -*- coding: utf-8 -*-
"""2026-12-30 02:30 야간 동기화 — 3개 언어 첫 화면에 신규 3곳(카페 V6Iw/241~243) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 3건을 더해 version 을 2026-12-30a 로 올린다.

V6Iw/244(절강공업대 학부)는 홈페이지 기존 zjut-undergrad-2027 페이지와 같은 2027 요강이라
중복 페이지를 만들지 않고 기존 페이지의 카페 링크만 교체했다(uni_z37.py).
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="sdu-weihai-language-2027", cafe=242, order=242, date="2026-12-31",
         ko_rot="산동대(웨이하이) 한어 연수", zh_rot="山东大学（威海）汉语进修", en_rot="Shandong University Weihai Chinese",
         ko_date="2026년 12월 31일", zh_date="2026年12月31日", en_date="31 December 2026",
         ko="산동대(웨이하이) 2027 한어 연수(비학위·한 학기 또는 1년·주 20학시 필수+선택(전통 중국화·서예)·학기 초 수준 테스트 분반·수료증·봄학기 2027년 2~7월 신청 마감 2026-12-31·가을학기 2027년 9월~2028년 1월 신청 마감 2027-06-30·고졸 이상·비중국 국적·유효 외국 여권·무범죄·연령 기준 없음·서류(증명사진 200KB 이하·여권 정보면·고졸 이상 졸업증명서·전 학년 성적표 학교 직인·개인 이력서·《외국인 체격검사표》 6개월·무범죄 기록 증명·경제보증 보증인 신분증+예금 3만 위안 이상·중국 내 다른 대학 재학생 소속 학교 추천서·만 18세 미만 보호자 보증서·위임 공증)·등록비 400위안(불환)·학비 학기 7,000·년 14,000위안·보험 400~600위안/학기·800~1,200위안/년·기숙 2인실 33위안/일/침대·학교 장학금 없음·1984년 웨이하이 캠퍼스·교육부 직속·985·211·쌍일류·1교 3지·지난·웨이하이·칭다오·24개국 130여 대학 협력)",
         zh="山东大学（威海）2027 年汉语进修（非学历·一学期或一学年·每周 20 学时必修+选修（传统中国画·书法等）·开学水平测试分班·结业证书·春季 2027 年 2~7 月申请截止 2026-12-31·秋季 2027 年 9 月~2028 年 1 月申请截止 2027-06-30·高中毕业以上·非中国国籍·有效外国护照·无犯罪记录·未另列年龄标准·材料（证件照 200KB 以下·护照信息页·高中毕业以上毕业证书·历年成绩单学校盖章·个人简历·《外国人体格检查记录》6 个月·无犯罪记录证明·经济担保 担保人身份证+存款 3 万元以上·中国其他高校在读生所属学校推荐信·未满 18 周岁监护人保证书·委托公证）·注册费 400 元（不退）·学费 一学期 7,000·一年 14,000 元·保险 400~600 元/学期·800~1,200 元/年·宿舍 2 人间 33 元/天/床位·无学校奖学金·1984 年威海校区·教育部直属·985·211·双一流·一校三地·济南·威海·青岛·24 国 130 余所高校合作)",
         en="Shandong University (Weihai) 2027 Chinese Language Programme (non-degree · one semester or one year · 20 compulsory class hours a week + electives (traditional Chinese painting, calligraphy and more) · level test at semester start · certificate on completion · spring February–July 2027 closes 31 December 2026 · autumn September 2027 – January 2028 closes 30 June 2027 · senior high school graduate or above · non-Chinese nationality · valid foreign passport · no criminal record · no separate age limit · documents (photo under 200KB · passport information page · senior high school diploma or above · transcripts with school seal · personal CV · Foreigner Physical Examination Record 6 months · non-criminal record · financial guarantee sponsor ID + deposit of 30,000 RMB or more · students at another Chinese university recommendation letter · under 18 guardian guarantee, notarised authorisation) · registration fee 400 RMB (non-refundable) · tuition 7,000 RMB a semester, 14,000 RMB a year · insurance 400–600 RMB a semester, 800–1,200 RMB a year · dormitory double room 33 RMB a day per bed · no university scholarship · Weihai campus founded 1984 · directly under the MOE · 985 · 211 · Double First-Class · one university, three campuses (Jinan, Weihai, Qingdao) · 130+ partner universities in 24 countries)",
         ko_note="<b>봄학기 2026-12-31 마감</b>·가을학기 2027-06-30 마감·2027년 2~7월/9월~2028년 1월 · 한 학기 또는 1년·주 20학시+선택(전통 중국화·서예) · <b>고졸 이상</b>·비중국 국적·무범죄·연령 기준 없음 · 서류 10종(여권·졸업증명·성적표·이력서·체격검사 6개월·무범죄·경제보증 3만 위안) · <b>학비 학기 7,000·년 14,000위안</b>·등록비 400위안(불환)·기숙 2인실 33위안/일/침대·보험 400~600위안/학기 · <b>자비 과정·학교 장학금 없음</b>",
         zh_note="<b>春季学期 2026-12-31 截止</b>·秋季 2027-06-30 截止·2027 年 2~7 月/9 月~2028 年 1 月 · 一学期或一学年·每周 20 学时+选修（传统中国画·书法） · <b>高中毕业以上</b>·非中国国籍·无犯罪记录·未另列年龄标准 · 材料 10 项（护照·毕业证·成绩单·简历·体检记录 6 个月·无犯罪·经济担保 3 万元） · <b>学费 一学期 7,000·一年 14,000 元</b>·注册费 400 元（不退）·宿舍 2 人间 33 元/天/床位·保险 400~600 元/学期 · <b>自费课程·无学校奖学金</b>",
         en_note="<b>Spring closes 31 December 2026</b> · autumn closes 30 June 2027 · February–July 2027 / September 2027 – January 2028 · one semester or one year, 20 class hours a week + electives (traditional Chinese painting, calligraphy) · <b>senior high school graduate or above</b> · non-Chinese nationality · no criminal record · no separate age limit · 10 documents (passport · diploma · transcripts · CV · medical record 6 months · non-criminal record · financial guarantee 30,000 RMB) · <b>tuition 7,000 RMB a semester, 14,000 RMB a year</b> · registration fee 400 RMB (non-refundable) · dormitory double room 33 RMB a day per bed · insurance 400–600 RMB a semester · <b>self-funded, no university scholarship</b>"),
    dict(slug="hainanu-language-2027", cafe=241, order=241, date="2027-07-10",
         ko_rot="하이난대 중국어·중국문화 연수", zh_rot="海南大学 中国语言文化进修", en_rot="Hainan University Chinese language",
         ko_date="2027년 7월 10일", zh_date="2027年7月10日", en_date="10 July 2027",
         ko="하이난대 2027-2028 중국어·중국문화 연수(비학위·6개 등급·2027년 9월 입학 가을학기 2027-07-10 마감·2028년 3월 입학 봄학기 2027-12-31 마감·만 18~60세·비중국 국적·HSK 불요·입학 후 시험 분반·교실 수업+언어·문화 체험 활동·수료증·서류(여권 사본 1년 이상·최종 학력 졸업증명서와 성적표·《외국인 체격검사표》 6개월·무범죄 기록 증명 6개월·자금 증명 학기 3만·년 5만 위안·중국 내 다른 대학 재학생 학습종료·전학 증명·재직자 재직 증명)·스캐너 컬러 스캔만·신청비 400위안(불환)·학비 학기 8,050·년 16,100위안·기숙 15호동 1인실 3,200·16호동 2인실 1,600위안/학기·보험 400위안/학기·800위안/년·체격검사 약 500·식비 약 1,500위안/월·1983년 설립·2007년 합병·211·쌍일류·부성합건·작물학 일류학과·2026 소프랑 87위·장학금 중국정부(국별)·국제중문교사·하이난성 화문교육)",
         zh="海南大学 2027-2028 学年中国语言文化进修（非学历·6 个等级·2027 年 9 月入学秋季 2027-07-10 截止·2028 年 3 月入学春季 2027-12-31 截止·18~60 周岁·非中国国籍·不设 HSK 要求·入学后考试分班·教室授课+语言·文化体验活动·结业证书·材料（护照复印件 1 年以上·最高学历毕业证书与成绩单·《外国人体格检查记录》6 个月·无犯罪记录证明 6 个月·资金证明 一学期 3 万·一年 5 万元以上·中国其他高校在读生学习结束·转学证明·在职者在职证明）·仅扫描仪彩色扫描·申请费 400 元（不退）·学费 一学期 8,050·一年 16,100 元·宿舍 15 号楼 1 人间 3,200·16 号楼 2 人间 1,600 元/学期·保险 400 元/学期·800 元/年·体检约 500·餐费约 1,500 元/月·1983 年建校·2007 年合并·211·双一流·部省合建·作物学世界一流学科·2026 软科第 87 位·奖学金 中国政府（国别）·国际中文教师·海南省华文教育)",
         en="Hainan University 2027–2028 Chinese Language and Culture Programme (non-degree · six levels · September 2027 autumn entry closes 10 July 2027 · February–March 2028 spring entry closes 31 December 2027 · aged 18–60 · non-Chinese nationality · no HSK requirement · placement test on arrival · classroom teaching + language and culture activities · certificate on completion · documents (passport copy valid one year · highest diploma and transcripts · Foreigner Physical Examination Record 6 months · non-criminal record 6 months · financial proof 30,000 RMB a semester, 50,000 RMB a year · students at another Chinese university study-completion or transfer certificate · employed applicants employment certificate) · scanner colour scans only · application fee 400 RMB (non-refundable) · tuition 8,050 RMB a semester, 16,100 RMB a year · dormitory Building 15 single 3,200, Building 16 double 1,600 RMB a semester · insurance 400 RMB a semester, 800 RMB a year · medical check about 500 · meals about 1,500 RMB a month · founded 1983 · merged 2007 · 211 · Double First-Class · co-built by the MOE and Hainan · Crop Science world-class discipline · 87th in the 2026 Shanghai Ranking · scholarships Chinese Government (country programme), International Chinese Language Teachers, Hainan Huawen Education)",
         ko_note="<b>2027-07-10 마감</b>(2027년 9월 입학)·봄학기 2028년 3월 입학 2027-12-31 마감 · 비학위·6개 등급·입학 후 시험 분반 · <b>HSK 불요</b>·만 18~60세·비중국 국적 · 서류(여권·졸업증명서·성적표·체격검사 6개월·무범죄 6개월·자금 한 학기 3만·1년 5만 위안) · <b>학비 학기 8,050·년 16,100위안</b>·신청비 400위안(불환)·기숙 1인 3,200·2인 1,600위안/학기·보험 400위안/학기 · 1983년·211·쌍일류·부성합건·장학금 중국정부(국별)·국제중문교사·하이난성 화문교육",
         zh_note="<b>2027-07-10 截止</b>（2027 年 9 月入学）·春季 2028 年 3 月入学 2027-12-31 截止 · 非学历·6 个等级·入学后考试分班 · <b>不设 HSK 要求</b>·18~60 周岁·非中国国籍 · 材料（护照·毕业证·成绩单·体检记录 6 个月·无犯罪 6 个月·资金 一学期 3 万·一年 5 万元） · <b>学费 一学期 8,050·一年 16,100 元</b>·申请费 400 元（不退）·宿舍 1 人间 3,200·2 人间 1,600 元/学期·保险 400 元/学期 · 1983 年·211·双一流·部省合建·奖学金 中国政府（国别）·国际中文教师·海南省华文教育",
         en_note="<b>Closes 10 July 2027</b> (September 2027 entry) · spring March 2028 entry closes 31 December 2027 · non-degree, six levels, placement test on arrival · <b>no HSK requirement</b> · aged 18–60 · non-Chinese nationality · documents (passport · diploma · transcripts · medical record 6 months · non-criminal record 6 months · financial proof 30,000 RMB a semester, 50,000 RMB a year) · <b>tuition 8,050 RMB a semester, 16,100 RMB a year</b> · application fee 400 RMB (non-refundable) · dormitory single 3,200, double 1,600 RMB a semester · insurance 400 RMB a semester · founded 1983 · 211 · Double First-Class · co-built by the MOE and Hainan · scholarships Chinese Government (country programme), International Chinese Language Teachers, Hainan Huawen Education"),
    dict(slug="tongren-intl-2027", cafe=243, order=243, date="2027-07-30",
         ko_rot="퉁런대 국제학생", zh_rot="铜仁学院 国际学生", en_rot="Tongren University international",
         ko_date="2027년 7월 30일", zh_date="2027年7月30日", en_date="30 July 2027",
         ko="퉁런대 2027 국제학생 모집요강(구이저우성 퉁런·공립 종합대학·1920년 명덕학교·2006년 학부 대학·2020년 석사학위 수여 대학·중국어 연수(비학위) 380명·학부 100명(4년)·석사 10명(3년)·2027-07-30 마감·연령 기준일 2027-07-15: 연수 만 40·학부 만 30·석사 만 35세 이하·어학연수 HSK 불요·학부 HSK 4급·석사 HSK 5급 180·비중국 국적·무범죄·건강·서류 13종(입학신청서·장학금신청서·개인 이력서·여권·최고 학력 증명서·성적표·어학 증명·석사 추천서 2통·《외국인 체격검사표》 2027-07-30까지 유효·무범죄 기록 증명·1촌 사진·경제보증서)·총장장학금: 연수 학비 70~100%·학부 학비 100%·석사 학비+기숙사 100%+생활비 월 1,000위안(연 10개월)·학부 9개 전공·석사 8개 전공·학비 연수 14,000위안/년·기숙 국제학원 6인실 800·우장학원 4인실 1,200위안/년·보험 1,000위안/년·학부·석사 학비 요강 표 미기재)",
         zh="铜仁学院 2027 年国际学生招生简章（贵州省铜仁市·公立综合性大学·1920 年明德学校·2006 年本科院校·2020 年硕士学位授予单位·中国语言进修（非学历）380 名·本科 100 名（4 年）·硕士 10 名（3 年）·2027-07-30 截止·年龄以 2027-07-15 为基准：进修 40 周岁·本科 30 周岁·硕士 35 周岁以下·语言进修不设 HSK·本科 HSK 4 级·硕士 HSK 5 级 180·非中国国籍·无犯罪记录·身心健康·材料 13 项（入学申请表·奖学金申请表·个人简历·护照·最高学历证明·成绩单·语言证明·硕士推荐信 2 封·《外国人体格检查记录》2027-07-30 前有效·无犯罪记录证明·1 寸照片·经济担保书）·校长奖学金：语言进修 学费 70~100%·本科 学费 100%·硕士 学费+宿舍 100%+生活费 1,000 元/月（年 10 个月）·本科 9 个专业·硕士 8 个专业·学费 语言进修 14,000 元/年·宿舍 国际学院 6 人间 800·乌江学院 4 人间 1,200 元/年·保险 1,000 元/年·本科·硕士学费简章表未列金额）",
         en="Tongren University 2027 International Student Admissions (Tongren, Guizhou · public comprehensive university · Mingde School 1920 · degree college 2006 · master's degree-awarding institution 2020 · Chinese language (non-degree) 380 places · bachelor's 100 (4 years) · master's 10 (3 years) · closes 30 July 2027 · age as of 15 July 2027: language under 40, bachelor's under 30, master's under 35 · no HSK for language · bachelor's HSK 4 · master's HSK 5 at 180 · non-Chinese nationality · no criminal record · healthy · 13 documents (admission form, scholarship form, CV · passport · highest diploma · transcripts · language proof · 2 master's recommendation letters · Foreigner Physical Examination Record valid to 30 July 2027 · non-criminal record · 1-inch photo · financial guarantee) · Presidential Scholarship: language 70–100% of tuition · bachelor's 100% of tuition · master's 100% tuition and dormitory + 1,000 RMB a month for 10 months · 9 bachelor's majors · 8 master's majors · tuition language 14,000 RMB a year · dormitory International College 6-person 800, Wujiang College 4-person 1,200 RMB a year · insurance 1,000 RMB a year · bachelor's and master's tuition not listed in the guide's table)",
         ko_note="<b>2027-07-30 마감</b>·연령 기준일 2027-07-15 · 중국어 연수 380명(비학위)·학부 100명·석사 10명 · <b>연수 HSK 불요·학부 HSK 4급·석사 HSK 5급 180</b>·만 40/30/35세 이하 · 서류 13종(신청서 3종·여권·학력·성적·어학·추천서 2통·체격검사·무범죄·경제보증) · <b>총장장학금 연수 70~100%·학부 100%·석사 학비+기숙사 100%+생활비 월 1,000위안(10개월)</b> · 학비 연수 14,000위안/년·기숙 800·1,200위안/년·보험 1,000위안/년·학부·석사 학비 미기재",
         zh_note="<b>2027-07-30 截止</b>·年龄基准日 2027-07-15 · 中国语言进修 380 名（非学历）·本科 100 名·硕士 10 名 · <b>语言进修不设 HSK·本科 HSK 4 级·硕士 HSK 5 级 180</b>·40/30/35 周岁以下 · 材料 13 项（申请表 3 种·护照·学历·成绩·语言·推荐信 2 封·体检记录·无犯罪·经济担保） · <b>校长奖学金 语言进修 70~100%·本科 100%·硕士 学费+宿舍 100%+生活费 1,000 元/月（10 个月）</b> · 学费 语言进修 14,000 元/年·宿舍 800·1,200 元/年·保险 1,000 元/年·本科·硕士学费未列",
         en_note="<b>Closes 30 July 2027</b> · age as of 15 July 2027 · language 380 places (non-degree) · bachelor's 100 · master's 10 · <b>no HSK for language, HSK 4 for bachelor's, HSK 5 at 180 for master's</b> · under 40 / 30 / 35 · 13 documents (3 forms · passport · diploma · transcripts · language proof · 2 recommendation letters · medical record · non-criminal record · financial guarantee) · <b>Presidential Scholarship language 70–100%, bachelor's 100%, master's 100% tuition and dormitory + 1,000 RMB a month (10 months)</b> · tuition language 14,000 RMB a year · dormitory 800 or 1,200 RMB a year · insurance 1,000 RMB a year · bachelor's and master's tuition not listed"),
]

U = []

SHORT = {
    'sdu-weihai-language-2027': ('산동대(웨이하이) 한어 연수', '山东大学（威海）汉语进修', 'Shandong University Weihai Chinese'),
    'hainanu-language-2027': ('하이난대 중국어·중국문화 연수', '海南大学 中国语言文化进修', 'Hainan University Chinese language'),
    'tongren-intl-2027': ('퉁런대 국제학생', '铜仁学院 国际学生', 'Tongren University international'),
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
        d['version'] = '2026-12-30a'
        d['updated'] = '2026-12-30 02:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
