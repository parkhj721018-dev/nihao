# -*- coding: utf-8 -*-
"""2026-12-27 17:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/172~176) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
V6Iw/172(가목사대)는 카페 글에 마감일이 없어(수시 지원) rot·마감 배너에서는 빼고
표 행은 ‘마감일 미정’으로 넣는다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="honghe-yunnan-scholarship-2027", cafe=173, date="2027-01-10",
      ko_rot="홍허학원 2027 윈난성 정부장학금", zh_rot="红河学院 2027 云南省政府奖学金", en_rot="Honghe University 2027 Yunnan Provincial Government Scholarship",
      ko_date="2027년 1월 10일", zh_date="2027年1月10日", en_date="10 January 2027",
      ko="홍허학원 2027 윈난성 정부장학금(2027-01-10 마감·이메일 접수·2027년 9월 입학·학부 43개 전공(4년·연 35,000위안)·석사(3년·연 40,000위안)·학비·생활비·보험료 포함·학부 25세 이하·HSK 4급 180·석사 35세 이하·HSK 5급 180·학부 CSCA(문과중문·수학 / 이과중문·수학·물리·화학, 2027-02-15까지 보충)·서류 11종(PDF 스캔본)·서류 심사→면접→추천→최종 심사·멍쯔·1978년 설립·2003년 학부 승격·2024년 석사 수여 단위·윈난성 국문대학)",
      zh="红河学院 2027 年云南省政府奖学金（2027-01-10 截止·指定邮箱·2027 年 9 月入学·本科 43 个专业（4 年·每年 35,000 元）·硕士（3 年·每年 40,000 元）·含学费·生活费·保险费·本科 25 周岁以下·HSK 4 级 180·硕士 35 周岁以下·HSK 5 级 180·本科 CSCA（文科中文·数学 / 理科中文·数学·物理·化学，可 2027-02-15 前补交）·材料 11 项（PDF 扫描件）·材料审核→面试→推荐→最终审核·蒙自·1978 年建校·2003 年升格本科·2024 年硕士学位授予单位·云南省国门大学）",
      en="Honghe University 2027 Yunnan Provincial Government Scholarship (deadline 10 January 2027 · designated email · entry September 2027 · 43 bachelor's majors (4 years, 35,000 RMB a year) · master's (3 years, 40,000 RMB a year) · tuition, living allowance and insurance included · bachelor's aged 25 or under, HSK Level 4 180 · master's aged 35 or under, HSK Level 5 180 · CSCA for bachelor's (liberal arts Chinese and mathematics / science Chinese, mathematics, physics and chemistry, may be submitted by 15 February 2027) · 11 documents (PDF scans) · document review → interview → recommendation → final review · Mengzi · founded 1978 · degree-granting college 2003 · master's degree-granting unit 2024 · Yunnan gateway university)",
      ko_note="<b>2027-01-10 마감</b>·<b>학부 43개 전공(4년·연 35,000위안)·석사(3년·연 40,000위안)</b>·학비·생활비·보험료 포함 · 학부 25세 이하·<b>HSK 4급 180</b>·석사 35세 이하·<b>HSK 5급 180</b> · 학부 <b>CSCA</b>(문과중문·수학 / 이과중문·수학·물리·화학)·2027-02-15까지 보충 · 서류 11종(PDF 스캔본·사진 불가) · 2027년 9월 입학·서류 심사→면접→추천→최종 심사",
      zh_note="<b>2027-01-10 截止</b>·<b>本科 43 个专业（4 年·每年 35,000 元）·硕士（3 年·每年 40,000 元）</b>·含学费·生活费·保险费 · 本科 25 周岁以下·<b>HSK 4 级 180</b>·硕士 35 周岁以下·<b>HSK 5 级 180</b> · 本科 <b>CSCA</b>（文科中文·数学 / 理科中文·数学·物理·化学）·可 2027-02-15 前补交 · 材料 11 项（PDF 扫描件·不接受拍照）· 2027 年 9 月入学·材料审核→面试→推荐→最终审核",
      en_note="<b>Deadline 10 January 2027</b> · <b>43 bachelor's majors (4 years, 35,000 RMB a year), master's (3 years, 40,000 RMB a year)</b>, tuition, living allowance and insurance included · bachelor's aged 25 or under, <b>HSK Level 4 180</b>; master's aged 35 or under, <b>HSK Level 5 180</b> · <b>CSCA</b> for bachelor's (liberal arts Chinese and mathematics / science Chinese, mathematics, physics and chemistry), may be submitted by 15 February 2027 · 11 documents (PDF scans, no photos) · entry September 2027 · document review → interview → recommendation → final review"),
 dict(slug="sdut-undergrad-2027", cafe=174, date="2027-06-15",
      ko_rot="산동이공대 2027 학부", zh_rot="山东理工大学 2027 本科", en_rot="Shandong University of Technology 2027 Bachelor's",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="산동이공대 2027 국제학생 학부(2027-04-01~06-15·4년제 73개 전공(영문 8: 기계설계제조및자동화·에너지와 동력공정·전기공정 및 자동화·컴퓨터과학과 기술·토목공정·자원탐사공정·국제경제와 무역·영어)·18~25세·고졸 이상·중문 HSK 4급 180/영문 IELTS 5.5·TOEFL 70·전원 CSCA(영문 이공 수학·물리/영문 상과 수학/중문 이공 전문중문·수학·물리/중문 문과·상과·예체 전문중문·수학/한어언 HSK 4급 시 전문중문 면제)·학비 중문 문과·상과 18,000·중문 이공 20,000·영문 상과·이공 22,000·예술·체육 24,000위안/년·신청비 400위안·기숙사 4인실 3,700·2인실 7,500·1인실 10,000위안/년·보험 800위안·중국정부장학금 10433·산둥성 정부장학금(6/1 마감)·국제중문교사 장학금·쯔보·1956년)",
      zh="山东理工大学 2027 年国际学生本科（2027-04-01~06-15·4 年制 73 个专业（英文 8：机械设计制造及其自动化·能源与动力工程·电气工程及其自动化·计算机科学与技术·土木工程·资源勘查工程·国际经济与贸易·英语）·18~25 周岁·高中毕业以上·中文 HSK 4 级 180 / 英文 IELTS 5.5·TOEFL 70·全员 CSCA（英文理工 数学·物理 / 英文商科 数学 / 中文理工 专业中文·数学·物理 / 中文文科·商科·艺体 专业中文·数学 / 汉语言 HSK 4 级免专业中文）·学费 中文文科·商科 18,000·中文理工 20,000·英文商科·理工 22,000·艺术·体育 24,000 元/年·申请费 400 元·宿舍 4 人间 3,700·2 人间 7,500·1 人间 10,000 元/年·保险 800 元·中国政府奖学金 10433·山东省政府奖学金（6 月 1 日截止）·国际中文教师奖学金·淄博·1956 年）",
      en="Shandong University of Technology 2027 international bachelor's (1 April–15 June 2027 · 73 four-year majors (8 in English: Mechanical Design, Manufacturing and Automation; Energy and Power Engineering; Electrical Engineering and Automation; Computer Science and Technology; Civil Engineering; Resource Exploration Engineering; International Economics and Trade; English) · aged 18–25 · senior high school or above · Chinese HSK Level 4 180 / English IELTS 5.5, TOEFL 70 · CSCA for all (English science-engineering mathematics and physics / English business mathematics / Chinese science-engineering major Chinese, mathematics, physics / Chinese liberal arts, business, arts and sport major Chinese, mathematics / Chinese language HSK Level 4 exempts major Chinese) · tuition Chinese liberal arts and business 18,000, Chinese science-engineering 20,000, English business and science-engineering 22,000, arts and sport 24,000 RMB a year · application fee 400 RMB · dormitory quadruple 3,700, double 7,500, single 10,000 RMB a year · insurance 800 RMB · Chinese Government Scholarship 10433 · Shandong provincial government scholarship (deadline 1 June) · International Chinese Language Teacher Scholarship · Zibo · 1956)",
      ko_note="<b>2027-04-01~06-15</b>·<b>4년제 73개 전공(영문 8)</b>·18~25세·고졸 이상·<b>중문 HSK 4급 180 / 영문 IELTS 5.5·TOEFL 70·전원 CSCA</b> · 학비 <b>중문 문과·상과 18,000·중문 이공 20,000·영문 상과·이공 22,000·예술·체육 24,000위안</b>·신청비 400위안·4인실 3,700위안/년·보험 800위안 · 중국정부장학금 10433·산둥성 정부장학금(6/1)·국제중문교사·교내 장학금",
      zh_note="<b>2027-04-01~06-15</b>·<b>4 年制 73 个专业（英文 8）</b>·18~25 周岁·高中毕业以上·<b>中文 HSK 4 级 180 / 英文 IELTS 5.5·TOEFL 70·全员 CSCA</b> · 学费 <b>中文文科·商科 18,000·中文理工 20,000·英文商科·理工 22,000·艺术·体育 24,000 元</b>·申请费 400 元·4 人间 3,700 元/年·保险 800 元 · 中国政府奖学金 10433·山东省政府奖学金（6/1）·国际中文教师·校内奖学金",
      en_note="<b>1 April–15 June 2027</b> · <b>73 four-year majors (8 in English)</b> · aged 18–25, senior high school or above · <b>Chinese HSK Level 4 180 / English IELTS 5.5, TOEFL 70, CSCA for all</b> · tuition <b>Chinese liberal arts and business 18,000, Chinese science-engineering 20,000, English business and science-engineering 22,000, arts and sport 24,000 RMB</b> · application fee 400 RMB · quadruple room 3,700 RMB a year · insurance 800 RMB · Chinese Government Scholarship 10433 · Shandong provincial government scholarship (1 June) · International Chinese Language Teacher · university scholarship"),
 dict(slug="fjnu-undergrad-2027", cafe=175, date="2027-05-30",
      ko_rot="복건사범대 2027 학부", zh_rot="福建师范大学 2027 本科", en_rot="Fujian Normal University 2027 Bachelor's",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="복건사범대 2027 국제학생 학부(2027-03-01~05-30 이메일 접수·55개 전공 전부 중국어 수업·4년·18세 이상·일반 25세 이하·고졸 이상·HSK 5급 180(한어언 국제중문교육 4급 210+HSKK 중급 60·응용중문·중국언어문화 0기초 가능)·전원 CSCA(전문중문·수학, 이공계 물리·화학 중 1과목·한어언 HSK 4급 시 전문중문 면제)·학비 문·관·교·경·법·역·심 15,000·이공 16,000·체육·예술 19,000위안/년·등록비 400위안·기숙사 1,300위안/년·의료보험 600위안/년·체검·체류허가 약 2,000위안·자비 안내·푸저우 기산·창산 캠퍼스·2018년 성 일류대학)",
      zh="福建师范大学 2027 年国际学生本科（2027-03-01~05-30 电子邮件·55 个专业全部中文授课·4 年·18 周岁以上·一般 25 周岁以下·高中毕业以上·HSK 5 级 180（汉语言国际中文教育 4 级 210+HSKK 中级 60·应用中文·中国语言文化可零起点）·全员 CSCA（专业中文·数学，理工加物理·化学之一·汉语言 HSK 4 级免专业中文）·学费 文·管理·教育·经济·法·历史·心理 15,000·理工 16,000·体育·艺术 19,000 元/年·注册费 400 元·宿舍 1,300 元/年·医保 600 元/年·体检·居留许可约 2,000 元·自费指南·福州旗山·仓山校区·2018 年福建省一流大学）",
      en="Fujian Normal University 2027 international bachelor's (1 March–30 May 2027 by email · 55 majors all taught in Chinese · 4 years · aged 18 or over, generally 25 or under · senior high school or above · HSK Level 5 180 (Chinese Language International Chinese Education Level 4 210 + HSKK Intermediate 60; Applied Chinese and Chinese Language and Culture accept beginners) · CSCA for all (Major Chinese and mathematics; science-engineering adds physics or chemistry; HSK Level 4 exempts Major Chinese for Chinese language) · tuition liberal arts, management, education, economics, law, history, psychology 15,000, science-engineering 16,000, sport and arts 19,000 RMB a year · registration fee 400 RMB · dormitory 1,300 RMB a year · medical insurance 600 RMB a year · medical check and residence permit about 2,000 RMB · self-funded guide · Fuzhou Qishan and Cangshan campuses · 2018 Fujian first-class university)",
      ko_note="<b>2027-03-01~05-30 이메일</b>·<b>55개 전공 전원 중국어 수업</b>·18세 이상·일반 25세 이하·고졸 이상·<b>HSK 5급 180(한어언 국제중문교육 4급 210+HSKK 중급 60·응용중문·중국언어문화 0기초)·전원 CSCA</b> · 학비 <b>문·관·교·경·법·역·심 15,000·이공 16,000·체육·예술 19,000위안</b>·등록비 400위안·기숙사 1,300위안/년·의료보험 600위안/년·체검·체류허가 약 2,000위안 · 자비 안내(장학금은 별도 공고)",
      zh_note="<b>2027-03-01~05-30 电子邮件</b>·<b>55 个专业全部中文授课</b>·18 周岁以上·一般 25 周岁以下·高中毕业以上·<b>HSK 5 级 180（汉语言国际中文教育 4 级 210+HSKK 中级 60·应用中文·中国语言文化可零起点）·全员 CSCA</b> · 学费 <b>文·管理·教育·经济·法·历史·心理 15,000·理工 16,000·体育·艺术 19,000 元</b>·注册费 400 元·宿舍 1,300 元/年·医保 600 元/年·体检·居留许可约 2,000 元 · 自费指南（奖学金另按各项目公告）",
      en_note="<b>1 March–30 May 2027 by email</b> · <b>55 majors all taught in Chinese</b> · aged 18 or over, generally 25 or under, senior high school or above · <b>HSK Level 5 180 (Chinese Language International Chinese Education Level 4 210 + HSKK Intermediate 60; Applied Chinese and Chinese Language and Culture accept beginners), CSCA for all</b> · tuition <b>liberal arts, management, education, economics, law, history, psychology 15,000, science-engineering 16,000, sport and arts 19,000 RMB</b> · registration fee 400 RMB · dormitory 1,300 RMB a year · medical insurance 600 RMB a year · medical check and residence permit about 2,000 RMB · self-funded guide (scholarships by separate announcement)"),
 dict(slug="hohai-grad-2027", cafe=176, date="2027-04-10",
      ko_rot="하해대 2027-2028 대학원", zh_rot="河海大学 2027-2028 研究生", en_rot="Hohai University 2027–2028 Graduate",
      ko_date="2027년 4월 10일", zh_date="2027年4月10日", en_date="10 April 2027",
      ko="하해대 2027-2028 외국인 유학생 대학원(2027-04-10 마감·석사 표준 3년(최단 2~최장 5년)·박사 표준 4년(최단 3~최장 6년)·영문 석사 25개 전공(20개 학원)·박사 20개 전공(17개 학원)·석사 35세 이하·박사 40세 이하·중문 HSK 5급 200·영문 IELTS 5.5·TOEFL 80(신규 4.0)·Duolingo 100·학비 석사 중문 24,000·영문 32,000·박사 중문 32,000·영문 44,000위안/년·신청비 400위안·기숙사 西康路 1인실 12,000~18,000·江寧 1인실 12,000·常州 2인실 침상당 7,200위안/년·서류 14종(학습계획 석 1,000·박 1,500자)·중국정부장학금 A·B류(10294)·유학강소·하해대 장학금·난징·창저우 3캠퍼스·1915년·교육부 직속·쌍일류·211·985)",
      zh="河海大学 2027-2028 学年外国留学生研究生（2027-04-10 截止·硕士 标准 3 年（最快 2~最长 5 年）·博士 标准 4 年（最快 3~最长 6 年）·英文授课 硕士 25 个专业（20 个学院）·博士 20 个专业（17 个学院）·硕士 35 周岁以下·博士 40 周岁以下·中文 HSK 5 级 200·英文 IELTS 5.5·TOEFL 80（新规 4.0）·Duolingo 100·学费 硕士 中文 24,000·英文 32,000·博士 中文 32,000·英文 44,000 元/年·申请费 400 元·宿舍 西康路 1 人间 12,000~18,000·江宁 1 人间 12,000·常州 2 人间每床 7,200 元/年·材料 14 项（学习计划 硕 1,000·博 1,500 字）·中国政府奖学金 A·B 类（10294）·留学江苏·河海大学奖学金·南京·常州 3 校区·1915 年·教育部直属·双一流·211·985）",
      en="Hohai University 2027–2028 graduate programmes for international students (deadline 10 April 2027 · master's standard 3 years (minimum 2, maximum 5) · PhD standard 4 years (minimum 3, maximum 6) · English-taught master's 25 majors (20 schools), PhD 20 majors (17 schools) · master's aged 35 or under, PhD 40 or under · Chinese HSK Level 5 200, English IELTS 5.5, TOEFL 80 (new scale 4.0), Duolingo 100 · tuition master's Chinese 24,000, English 32,000, PhD Chinese 32,000, English 44,000 RMB a year · application fee 400 RMB · dormitory Xikanglu single 12,000–18,000, Jiangning single 12,000, Changzhou double 7,200 RMB a year per bed · 14 documents (study plan master's 1,000, PhD 1,500 characters) · Chinese Government Scholarship types A and B (10294) · Study in Jiangsu · Hohai University scholarship · Nanjing and Changzhou, 3 campuses · 1915 · directly under the Ministry of Education · Double First-Class, 211, 985)",
      ko_note="<b>2027-04-10 마감</b>·<b>석사 표준 3년·박사 표준 4년</b>·<b>영문 석사 25개 전공(20개 학원)·박사 20개 전공(17개 학원)</b> · 석사 35세 이하·박사 40세 이하·<b>중문 HSK 5급 200 / 영문 IELTS 5.5·TOEFL 80·Duolingo 100</b> · 학비 <b>석사 중문 24,000·영문 32,000·박사 중문 32,000·영문 44,000위안/년</b>·신청비 400위안·기숙사 12,000위안/년~ · 서류 14종(학습계획 석 1,000·박 1,500자) · 중국정부장학금 B류 10294·유학강소·하해대 장학금",
      zh_note="<b>2027-04-10 截止</b>·<b>硕士 标准 3 年·博士 标准 4 年</b>·<b>英文授课 硕士 25 个专业（20 个学院）·博士 20 个专业（17 个学院）</b> · 硕士 35 周岁以下·博士 40 周岁以下·<b>中文 HSK 5 级 200 / 英文 IELTS 5.5·TOEFL 80·Duolingo 100</b> · 学费 <b>硕士 中文 24,000·英文 32,000·博士 中文 32,000·英文 44,000 元/年</b>·申请费 400 元·宿舍 12,000 元/年起 · 材料 14 项（学习计划 硕 1,000·博 1,500 字） · 中国政府奖学金 B 类 10294·留学江苏·河海大学奖学金",
      en_note="<b>Deadline 10 April 2027</b> · <b>master's standard 3 years, PhD standard 4 years</b> · <b>English-taught master's 25 majors (20 schools), PhD 20 majors (17 schools)</b> · master's aged 35 or under, PhD 40 or under · <b>Chinese HSK Level 5 200 / English IELTS 5.5, TOEFL 80, Duolingo 100</b> · tuition <b>master's Chinese 24,000, English 32,000, PhD Chinese 32,000, English 44,000 RMB a year</b> · application fee 400 RMB · dormitory from 12,000 RMB a year · 14 documents (study plan master's 1,000, PhD 1,500 characters) · Chinese Government Scholarship type B 10294 · Study in Jiangsu · Hohai University scholarship"),
]

U = [
 dict(slug="jmsu-intl-2027", cafe=172,
      ko_rot="가목사대 2027-2028 국제학생", zh_rot="佳木斯大学 2027-2028 国际学生", en_rot="Jiamusi University 2027–2028 International Students",
      ko="가목사대 2027-2028 국제학생(수시 지원·학부·석사·박사·일반연수·단기연수·학부 14,000~20,000·석사 18,000~26,000·박사 25,000~32,000위안/년·등록비 400위안·학부 25세 이하·석사 35·박사 45세 이하·중국어 수업·HSK 증명서 있으면 제출·학부 CSCA 성적표 필수·서류 8종·기숙사 12,000위안/호·보험 800위안/년·중국정부장학금 10222·흑룡강성 장학금·가목사·1947년·흑룡강성 유일 의학 계열 종합대학)",
      zh="佳木斯大学 2027-2028 学年国际学生（随时申请·本科·硕士·博士·一般进修·短期进修·本科 14,000~20,000·硕士 18,000~26,000·博士 25,000~32,000 元/年·注册费 400 元·本科 25 周岁以下·硕士 35·博士 45 周岁以下·中文授课·HSK 证书（如有）·本科须 CSCA 成绩表·材料 8 项·宿舍 12,000 元/户·保险 800 元/年·中国政府奖学金 10222·黑龙江省奖学金·佳木斯·1947 年·黑龙江省唯一设有医学学科的综合性大学）",
      en="Jiamusi University 2027–2028 international students (apply at any time · bachelor's, master's, PhD, general and short-term language study · bachelor's 14,000–20,000, master's 18,000–26,000, PhD 25,000–32,000 RMB a year · registration fee 400 RMB · bachelor's aged 25 or under, master's 35, PhD 45 · taught in Chinese · HSK certificate if any · CSCA score report required for bachelor's · 8 documents · dormitory 12,000 RMB per unit · insurance 800 RMB a year · Chinese Government Scholarship 10222 · Heilongjiang provincial scholarship · Jiamusi · 1947 · the only comprehensive university in Heilongjiang with a medical discipline)",
      ko_note="<b>수시 지원</b>(마감일 없음)·2027-2028 · <b>학부·석사·박사·일반연수·단기연수</b> · 학부 25세 이하·석사 35·박사 45세 이하 · 중국어 수업·<b>HSK 증명서 있으면 제출·학부 CSCA 성적표 필수</b> · 학비 <b>학부 14,000~20,000·석사 18,000~26,000·박사 25,000~32,000위안/년</b>·등록비 400위안·기숙사 12,000위안/호·보험 800위안/년 · 중국정부장학금 10222·흑룡강성 장학금",
      zh_note="<b>随时申请</b>（无截止日期）·2027-2028 · <b>本科·硕士·博士·一般进修·短期进修</b> · 本科 25 周岁以下·硕士 35·博士 45 周岁以下 · 中文授课·<b>HSK 证书（如有）·本科须 CSCA 成绩表</b> · 学费 <b>本科 14,000~20,000·硕士 18,000~26,000·博士 25,000~32,000 元/年</b>·注册费 400 元·宿舍 12,000 元/户·保险 800 元/年 · 中国政府奖学金 10222·黑龙江省奖学金",
      en_note="<b>Apply at any time</b> (no deadline) · 2027–2028 · <b>bachelor's, master's, PhD, general and short-term language study</b> · bachelor's aged 25 or under, master's 35, PhD 45 · taught in Chinese · <b>HSK certificate if any, CSCA score report required for bachelor's</b> · tuition <b>bachelor's 14,000–20,000, master's 18,000–26,000, PhD 25,000–32,000 RMB a year</b>, registration fee 400 RMB, dormitory 12,000 RMB per unit, insurance 800 RMB a year · Chinese Government Scholarship 10222 · Heilongjiang provincial scholarship"),
]

SHORT = {
    'honghe-yunnan-scholarship-2027': ('홍허학원 윈난성 장학금', '红河学院 云南省政府奖学金', 'Honghe University Yunnan Provincial Government Scholarship'),
    'sdut-undergrad-2027': ('산동이공대 학부', '山东理工大学 本科', "Shandong University of Technology Bachelor's"),
    'fjnu-undergrad-2027': ('복건사범대 학부', '福建师范大学 本科', "Fujian Normal University Bachelor's"),
    'hohai-grad-2027': ('하해대 대학원', '河海大学 研究生', 'Hohai University Graduate'),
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

    # table rows: U(172) 먼저, 이어서 S(173~176)
    rows = []
    add_n = 0
    for u in U:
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
    for s in S:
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
    for u in U:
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
    for s in S:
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
    for u in U:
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
    for s in S:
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
        d['version'] = '2026-12-27c'
        d['updated'] = '2026-12-27 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
