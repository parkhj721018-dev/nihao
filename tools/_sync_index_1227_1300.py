# -*- coding: utf-8 -*-
"""2026-12-27 13:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/167~171) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
V6Iw/167(호남사범대)은 카페 글에 마감일이 없어 rot·마감 배너에서는 빼고
표 행은 ‘마감일 미정’으로 넣는다.

추가: 09:00 회차(_sync_index_1227_0900.py)의 마감 표 행 삽입이 게이트 조건 때문에
빠진 17곳(V6Iw/150~166)도 이번에 함께 표에 넣는다(반영은 이미 된 항목).
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text
import _sync_index_1227_0900 as prev

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="ntu-undergrad-2027", cafe=168, date="2027-06-30",
      ko_rot="남통대 2027 학부", zh_rot="南通大学 2027 本科", en_rot="Nantong University 2027 Bachelor's",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="남통대 2027 국제학생 학부(2026-11-01~2027-06-30·26개 전공: 중문 9·중영 13·영문 4·4년(건축학·구강의학 5년·임상의학 6년)·25세 이하·고졸 이상·평균 80점·HSK 4급 180/IELTS 5.5·TOEFL 80·Duolingo 100·전원 CSCA·학비 문·이·공 16,000·예술 20,000·임상·구강 26,000위안/년·신청비 600위안 불환·보험 800위안·기숙사 4인실 3,000위안·남통대 장학금·중국정부장학금)",
      zh="南通大学 2027 年国际学生本科（2026-11-01~2027-06-30·26 个专业：中文 9·中英 13·英文 4·4 年（建筑学·口腔医学 5 年·临床医学 6 年）·25 周岁以下·高中以上·平均 80 分·HSK 4 级 180/IELTS 5.5·TOEFL 80·Duolingo 100·全员 CSCA·学费 文·理·工 16,000·艺术 20,000·临床·口腔 26,000 元/年·申请费 600 元不退·保险 800 元·宿舍 4 人间 3,000 元·南通大学奖学金·中国政府奖学金）",
      en="Nantong University 2027 international bachelor's (1 November 2026–30 June 2027 · 26 majors: 9 Chinese, 13 Chinese-English, 4 English · 4 years (Architecture and Stomatology 5, Clinical Medicine 6) · aged 25 or under · senior high school or above · average 80 · HSK Level 4 180 / IELTS 5.5, TOEFL 80, Duolingo 100 · CSCA for all · tuition liberal arts, science, engineering 16,000, arts 20,000, Clinical Medicine and Stomatology 26,000 RMB a year · application fee 600 RMB non-refundable · insurance 800 RMB · quadruple room 3,000 RMB · Nantong University Scholarship · Chinese Government Scholarship)",
      ko_note="<b>2026-11-01~2027-06-30</b>·<b>26개 전공(중문 9·중영 13·영문 4)</b>·4년(건축 5·구강 5·임상 6년) · 25세 이하·고졸 이상·<b>HSK 4급 180·IELTS 5.5·TOEFL 80·Duolingo 100·전원 CSCA</b> · 학비 <b>문·이·공 16,000·예술 20,000·임상·구강 26,000위안</b>·신청비 600위안 불환·보험 800위안 · 남통대 장학금(1등 학비 면제)·중국정부장학금",
      zh_note="<b>2026-11-01~2027-06-30</b>·<b>26 个专业（中文 9·中英 13·英文 4）</b>·4 年（建筑 5·口腔 5·临床 6 年） · 25 周岁以下·高中以上·<b>HSK 4 级 180·IELTS 5.5·TOEFL 80·Duolingo 100·全员 CSCA</b> · 学费 <b>文·理·工 16,000·艺术 20,000·临床·口腔 26,000 元</b>·申请费 600 元不退·保险 800 元 · 南通大学奖学金（一等学费全免）·中国政府奖学金",
      en_note="<b>1 November 2026–30 June 2027</b> · <b>26 majors (9 Chinese, 13 Chinese-English, 4 English)</b> · 4 years (Architecture 5, Stomatology 5, Clinical Medicine 6) · aged 25 or under, senior high school or above · <b>HSK Level 4 180, IELTS 5.5, TOEFL 80, Duolingo 100, CSCA for all</b> · tuition <b>liberal arts, science, engineering 16,000, arts 20,000, Clinical Medicine and Stomatology 26,000 RMB</b> · application fee 600 RMB non-refundable · insurance 800 RMB · Nantong University Scholarship (first prize full tuition waiver) · Chinese Government Scholarship"),
 dict(slug="hljucm-undergrad-2027", cafe=169, date="2027-07-01",
      ko_rot="흑룡강중의약대 2027 학부", zh_rot="黑龙江中医药大学 2027 本科", en_rot="Heilongjiang University of Chinese Medicine 2027 Bachelor's",
      ko_date="2027년 7월 1일", zh_date="2027年7月1日", en_date="1 July 2027",
      ko="흑룡강중의약대 2027 국제학생 학부(매년 3월 1일~7월 1일 접수·24개 전공: 5년제 5(중의학·중서의임상의학·침구추나학·중의재활학·중의골상과학)·4년제 19·전공 전부 중국어 수업·HSK 4급·CSCA 이과중문·수학·화학 3과목·학비 21,000위안/년·등록비 800위안·기숙사 1인실 12,000위안/년·보험 800·1,000·1,200위안·하얼빈·1954년 설립·중약학 A+)",
      zh="黑龙江中医药大学 2027 年国际学生本科（每年 3 月 1 日~7 月 1 日受理·24 个专业：5 年制 5（中医学·中西医临床医学·针灸推拿学·中医康复学·中医骨伤科学）·4 年制 19·全部中文授课·HSK 4 级·CSCA 理科中文·数学·化学 3 科·学费 21,000 元/年·注册费 800 元·宿舍 1 人间 12,000 元/年·保险 800·1,000·1,200 元·哈尔滨·1954 年建校·中药学 A+）",
      en="Heilongjiang University of Chinese Medicine 2027 international bachelor's (applications 1 March–1 July each year · 24 majors: 5 five-year (Chinese Medicine, Integrated Chinese and Western Clinical Medicine, Acupuncture and Tuina, TCM Rehabilitation, TCM Orthopaedics and Traumatology), 19 four-year · all taught in Chinese · HSK Level 4 · CSCA science Chinese, mathematics and chemistry · tuition 21,000 RMB a year · registration fee 800 RMB · single dormitory room 12,000 RMB a year · insurance 800, 1,000 or 1,200 RMB · Harbin · founded 1954 · Chinese Materia Medica A+)",
      ko_note="<b>매년 3월 1일~7월 1일 접수</b>·<b>24개 전공(5년제 5·4년제 19)</b>·전공 전부 중국어 수업 · HSK 4급·<b>CSCA 이과중문·수학·화학 3과목</b> · 학비 <b>21,000위안/년</b>·등록비 800위안·1인실 12,000위안/년·보험 800·1,000·1,200위안 · 1954년 설립·중약학 A+·장학금은 별도 简章",
      zh_note="<b>每年 3 月 1 日~7 月 1 日受理</b>·<b>24 个专业（5 年制 5·4 年制 19）</b>·全部中文授课 · HSK 4 级·<b>CSCA 理科中文·数学·化学 3 科</b> · 学费 <b>21,000 元/年</b>·注册费 800 元·1 人间 12,000 元/年·保险 800·1,000·1,200 元 · 1954 年建校·中药学 A+·奖学金另见当年简章",
      en_note="<b>Applications 1 March–1 July each year</b> · <b>24 majors (5 five-year, 19 four-year)</b>, all taught in Chinese · HSK Level 4 · <b>CSCA science Chinese, mathematics and chemistry (3 subjects)</b> · tuition <b>21,000 RMB a year</b>, registration fee 800 RMB, single room 12,000 RMB a year, insurance 800/1,000/1,200 RMB · founded 1954, Chinese Materia Medica A+ · scholarships in a separate guide"),
 dict(slug="bistu-undergrad-2027", cafe=170, date="2027-06-30",
      ko_rot="북경정보과기대 2027 학부", zh_rot="北京信息科技大学 2027 本科", en_rot="Beijing Information Science and Technology University 2027 Bachelor's",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="북경정보과기대 2027 국제학생 학부(2026-11-01~2027-06-30·39개 전공: 중문 35·영문 4(국제경제무역·공상관리·네트워크와 뉴미디어·인공지능)·25세 이하·고졸·고교 평균 80점 이상 또는 GPA 3.0 이상·중문 HSK 4급·영문 TOEFL·IELTS·학비 20,000위안/년(중·영문 동일)·지원비 500위안·보험 800위안·기숙사 2인실 학기 6,000위안·1인실 9,000위안·베이징시 정부장학금·BISTU International Student Scholarship(전액·반액))",
      zh="北京信息科技大学 2027 年国际学生本科（2026-11-01~2027-06-30·39 个专业：中文 35·英文 4（国际经济与贸易·工商管理·网络与新媒体·人工智能）·25 周岁以下·高中毕业·高中平均 80 分以上或 GPA 3.0 以上·中文 HSK 4 级·英文 TOEFL·IELTS·学费 20,000 元/年（中·英文同价）·申请费 500 元·保险 800 元·宿舍 2 人间 6,000 元/学期·1 人间 9,000 元/学期·北京市政府奖学金·BISTU International Student Scholarship（全额·半额））",
      en="Beijing Information Science and Technology University 2027 international bachelor's (1 November 2026–30 June 2027 · 39 majors: 35 Chinese, 4 English (International Economics and Trade, Business Administration, Network and New Media, Artificial Intelligence) · aged 25 or under · senior high school · average 80+ or GPA 3.0+ · Chinese HSK Level 4 · English TOEFL·IELTS · tuition 20,000 RMB a year (same for Chinese and English) · application fee 500 RMB · insurance 800 RMB · double room 6,000 RMB a semester, single room 9,000 RMB a semester · Beijing Government Scholarship · BISTU International Student Scholarship (full and half))",
      ko_note="<b>2026-11-01~2027-06-30</b>·<b>39개 전공(중문 35·영문 4)</b>·25세 이하·고졸·<b>평균 80점 이상·HSK 4급·TOEFL·IELTS</b> · 학비 <b>20,000위안/년</b>(중·영문 동일)·지원비 500위안·보험 800위안·2인실 학기 6,000위안 · 베이징시 정부장학금(전액)·BISTU 장학금(전액·반액)",
      zh_note="<b>2026-11-01~2027-06-30</b>·<b>39 个专业（中文 35·英文 4）</b>·25 周岁以下·高中毕业·<b>平均 80 分以上·HSK 4 级·TOEFL·IELTS</b> · 学费 <b>20,000 元/年</b>（中·英文同价）·申请费 500 元·保险 800 元·2 人间 6,000 元/学期 · 北京市政府奖学金（全额）·BISTU 奖学金（全额·半额）",
      en_note="<b>1 November 2026–30 June 2027</b> · <b>39 majors (35 Chinese, 4 English)</b> · aged 25 or under, senior high school · <b>average 80+, HSK Level 4, TOEFL, IELTS</b> · tuition <b>20,000 RMB a year</b> (same for Chinese and English), application fee 500 RMB, insurance 800 RMB, double room 6,000 RMB a semester · Beijing Government Scholarship (full), BISTU scholarship (full and half)"),
 dict(slug="sxtcm-undergrad-2027", cafe=171, date="2027-07-31",
      ko_rot="산서중의약대 2027 국제학생", zh_rot="山西中医药大学 2027 国际学生", en_rot="Shanxi University of Chinese Medicine 2027 International Students",
      ko_date="2027년 7월 31일", zh_date="2027年7月31日", en_date="31 July 2027",
      ko="산서중의약대 2027 국제학생(2026-10-20~2027-07-31·학부 19개 전공: 5년제 6·4년제 13·전공 전부 중국어 수업·18~25세·고졸·HSK 4급(2년 내)·CSCA 성적표 필수·학비 21,000위안/년·기숙사 2인실 3,000위안/년·보험 800위안·체검 500위안·석사 3년 22,000·박사 4년 25,000위안·진중·1989년 설립·산시성 정부 장학금)",
      zh="山西中医药大学 2027 年国际学生（2026-10-20~2027-07-31·本科 19 个专业：5 年制 6·4 年制 13·全部中文授课·18~25 周岁·高中毕业·HSK 4 级（2 年内）·须 CSCA 成绩表·学费 21,000 元/年·宿舍 2 人间 3,000 元/年·保险 800 元·体检 500 元·硕士 3 年 22,000·博士 4 年 25,000 元·晋中·1989 年建校·山西省政府奖学金）",
      en="Shanxi University of Chinese Medicine 2027 international students (20 October 2026–31 July 2027 · 19 bachelor's majors: 6 five-year, 13 four-year · all taught in Chinese · aged 18–25 · senior high school · HSK Level 4 (within 2 years) · CSCA score report required · tuition 21,000 RMB a year · double room 3,000 RMB a year · insurance 800 RMB · medical check 500 RMB · master's 3 years 22,000, PhD 4 years 25,000 RMB · Jinzhong · founded 1989 · Shanxi provincial government scholarship)",
      ko_note="<b>2026-10-20~2027-07-31</b>·<b>학부 19개 전공(5년제 6·4년제 13)</b>·전공 전부 중국어 수업 · 18~25세·고졸·<b>HSK 4급(2년 내)·CSCA 성적표 필수</b> · 학비 <b>21,000위안/년</b>·기숙사 2인실 3,000위안/년·보험 800위안·체검 500위안 · 석사 22,000·박사 25,000위안 · 산시성 정부 장학금",
      zh_note="<b>2026-10-20~2027-07-31</b>·<b>本科 19 个专业（5 年制 6·4 年制 13）</b>·全部中文授课 · 18~25 周岁·高中毕业·<b>HSK 4 级（2 年内）·须 CSCA 成绩表</b> · 学费 <b>21,000 元/年</b>·宿舍 2 人间 3,000 元/年·保险 800 元·体检 500 元 · 硕士 22,000·博士 25,000 元 · 山西省政府奖学金",
      en_note="<b>20 October 2026–31 July 2027</b> · <b>19 bachelor's majors (6 five-year, 13 four-year)</b>, all taught in Chinese · aged 18–25, senior high school · <b>HSK Level 4 (within 2 years), CSCA score report required</b> · tuition <b>21,000 RMB a year</b>, double room 3,000 RMB a year, insurance 800 RMB, medical check 500 RMB · master's 22,000, PhD 25,000 RMB · Shanxi provincial government scholarship"),
]

U = [
 dict(slug="hnnu-undergrad-2027", cafe=167,
      ko_rot="호남사범대 2027 국제학생", zh_rot="湖南师范大学 2027 国际学生", en_rot="Hunan Normal University 2027 International Students",
      ko="호남사범대 2027 국제학생(마감일 미정·학부 4~5년 21개 학원 71개 전공·석·박 2~4년·언어연수 1학기~1년·학위과정 가을학기만·18세 이상(학부 25·석 35·박 40·연수 50세 이하)·중문 학부 HSK 4급·석·박 HSK 5급·영문 IELTS 6.0/TOEFL 85·학부 CSCA(전공중문·수학, 이공계 물리·화학 1과목)·학비 학부 중문 18,000~26,000·영문 20,000~34,000위안/년·석 22,000~32,000·박 24,000~35,000·연수 8,500위안/학기·보험 400위안/학기·기숙사 2인실 20·4인실 10위안/일·중국정부장학금 10542·국제중문교사·후난성·일류학과 장학금·창사 악록산)",
      zh="湖南师范大学 2027 年国际学生（截止日期未列·本科 4~5 年 21 个学院 71 个专业·硕士·博士 2~4 年·语言进修 1 学期~1 学年·学位课程仅秋季入学·18 周岁以上（本科 25·硕士 35·博士 40·进修 50 周岁以下）·中文授课本科 HSK 4 级·硕博 HSK 5 级·英文授课 IELTS 6.0/TOEFL 85·本科须 CSCA（专业中文·数学，理工农医加选物理·化学 1 门）·学费本科中文 18,000~26,000·英文 20,000~34,000 元/年·硕士 22,000~32,000·博士 24,000~35,000·语言进修 8,500 元/学期·保险 400 元/学期·宿舍 2 人间 20·4 人间 10 元/日·中国政府奖学金 10542·国际中文教师·湖南省·一流学科奖学金·长沙岳麓山下）",
      en="Hunan Normal University 2027 international students (no deadline stated · bachelor's 4–5 years, 71 majors in 21 schools · master's and PhD 2–4 years · language study 1 semester–1 year · degree programmes autumn semester only · aged 18+ (bachelor's 25, master's 35, PhD 40, language 50 or under) · Chinese-taught bachelor's HSK Level 4, master's and PhD Level 5 · English-taught IELTS 6.0 / TOEFL 85 · CSCA for bachelor's (Major Chinese and mathematics; science, engineering, agriculture and medicine add physics or chemistry) · tuition bachelor's Chinese-taught 18,000–26,000, English-taught 20,000–34,000 RMB a year · master's 22,000–32,000, PhD 24,000–35,000 · language study 8,500 RMB a semester · insurance 400 RMB a semester · dormitory double 20, quadruple 10 RMB a day · CGS 10542 · International Chinese Language Teacher, Hunan provincial and First-Class Discipline scholarships · Changsha, at the foot of Yuelu Mountain)",
      ko_note="<b>마감일 미정</b>(모집요강에 없음)·2026-11-10 공개 · <b>학부 4~5년 21개 학원 71개 전공</b>·석·박 2~4년·언어연수 1학기~1년 · 18세 이상·학부 25·석 35·박 40·연수 50세 이하 · <b>학부 HSK 4급·석·박 HSK 5급·IELTS 6.0·TOEFL 85·학부 CSCA</b> · 학비 <b>학부 중문 18,000~26,000·영문 20,000~34,000위안/년</b>·석 22,000~32,000·박 24,000~35,000 · 보험 400위안/학기·기숙사 20·10위안/일 · 중국정부장학금 10542·일류학과 장학금",
      zh_note="<b>截止日期未列</b>（简章未列）·2026-11-10 公布 · <b>本科 4~5 年 21 个学院 71 个专业</b>·硕士·博士 2~4 年·语言进修 1 学期~1 学年 · 18 周岁以上·本科 25·硕士 35·博士 40·进修 50 周岁以下 · <b>本科 HSK 4 级·硕博 HSK 5 级·IELTS 6.0·TOEFL 85·本科须 CSCA</b> · 学费 <b>本科中文 18,000~26,000·英文 20,000~34,000 元/年</b>·硕士 22,000~32,000·博士 24,000~35,000 · 保险 400 元/学期·宿舍 20·10 元/日 · 中国政府奖学金 10542·一流学科奖学金",
      en_note="<b>Deadline not stated</b> (not in the guide) · published 10 November 2026 · <b>71 bachelor's majors in 21 schools, 4–5 years</b>, master's and PhD 2–4 years, language study 1 semester–1 year · aged 18+, bachelor's 25, master's 35, PhD 40, language 50 or under · <b>bachelor's HSK Level 4, master's and PhD Level 5, IELTS 6.0, TOEFL 85, CSCA for bachelor's</b> · tuition <b>bachelor's Chinese-taught 18,000–26,000, English-taught 20,000–34,000 RMB a year</b>, master's 22,000–32,000, PhD 24,000–35,000 · insurance 400 RMB a semester, dormitory 20/10 RMB a day · CGS 10542, First-Class Discipline scholarship"),
]

SHORT = {
    'ntu-undergrad-2027': ('남통대 학부', '南通大学 本科', "Nantong University Bachelor's"),
    'hljucm-undergrad-2027': ('흑룡강중의약대 학부', '黑龙江中医药大学 本科', "Heilongjiang University of Chinese Medicine Bachelor's"),
    'bistu-undergrad-2027': ('북경정보과기대 학부', '北京信息科技大学 本科', "Beijing Information Science and Technology University Bachelor's"),
    'sxtcm-undergrad-2027': ('산서중의약대 학부', '山西中医药大学 本科', "Shanxi University of Chinese Medicine Bachelor's"),
}


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in S if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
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
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    todo_u = [u for u in U if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % u['cafe']) not in txt]
    print('ko eyebrow todo', len(todo), len(todo_u))
    if todo or todo_u:
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    todo_u = [u for u in U if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % u['cafe']) not in txt]
    print('ko cc todo', len(todo), len(todo_u))
    if todo or todo_u:
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    # table rows: 09:00 회차에서 빠진 150~166 + 이번 167~171
    allS = list(prev.S) + list(S)
    allU = list(prev.U) + list(U)
    rows = []
    add_n = 0
    for s in allS:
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
    for u in allU:
        marker = 'uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % u['cafe']
        if marker in txt:
            continue
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (u['cafe'], esc_attr(u['ko_rot']), esc_text(u['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>마감일 미정</b></td>',
            '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
            '            <td class="note" data-label="비고">%s</td>' % u['ko_note'],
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
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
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
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [u for u in U if ('<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html"' % u['slug']) not in txt]
    if todo or todo_u:
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [u for u in U if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % u['slug']) not in txt]
    if todo or todo_u:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    rows = []
    add_n = 0
    for s in allS:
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
    for u in allU:
        marker = 'uni-link" href="guide/%s.html"' % u['slug']
        if marker in txt:
            continue
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (u['slug'], esc_text(u['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>截止日期未公布</b></td>',
            '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
            '            <td class="note" data-label="备注">%s</td>' % u['zh_note'],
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
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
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
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [u for u in U if ('<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html"' % u['slug']) not in txt]
    if todo or todo_u:
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [u for u in U if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % u['slug']) not in txt]
    if todo or todo_u:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    rows = []
    add_n = 0
    for s in allS:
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
    for u in allU:
        marker = 'uni-link" href="guide/%s.html"' % u['slug']
        if marker in txt:
            continue
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (u['slug'], esc_text(u['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>Deadline not stated</b></td>',
            '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
            '            <td class="note" data-label="Notes">%s</td>' % u['en_note'],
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
    slugs = {it.get('slug') for it in d['items']}
    add = []
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = SHORT[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-27b'
        d['updated'] = '2026-12-27 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
