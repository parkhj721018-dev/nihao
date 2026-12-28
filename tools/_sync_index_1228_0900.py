# -*- coding: utf-8 -*-
"""2026-12-28 09:00 동기화 — 3개 언어 첫 화면에 신규 14곳(카페 V6Iw/182~195) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="fzu-grad-2027", cafe=182, date="2027-04-30",
      ko_rot="푸저우대 2027 대학원", zh_rot="福州大学 2027 研究生", en_rot="Fuzhou University 2027 Graduate",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="푸저우대 2027 국제학생 석·박사(2026-11-18 공고·공고일~2027-04-30·CSC 2027-01-30·2027년 9월 입학·석 3년·박 4년·석 중국어 75개(21개 학원·연구원)·영어 1개(토목공학)·박 중국어 32개·영어 5개 학원·지원비 없음·학비 석 20,000(예술 30,000)·박 25,000위안/년·기숙 2인실 3,500·보험 800·검진·거류허가 약 2,000·2027-09-01 기준 석 30세·박 35세 이하·중어 HSK 5급 180·영어 TOEFL iBT 80·IELTS 6.0·서류 13종(A4 2부 우편)·추천서 2통·연구계획 1,000자·체검 6개월·무범죄 6개월·CSC B 10386·푸젠성·푸저우대 장학금·1958년·쌍일류·211·푸저우)",
      zh="福州大学 2027 年国际学生硕士·博士（2026-11-18 公告·公告日起~2027-04-30·CSC 2027-01-30·2027 年 9 月入学·硕士 3 年·博士 4 年·硕士 中文 75 个专业（21 个学院·研究院）+英文 1 个（土木工程）·博士 中文 32 个专业·英文 5 个学院·无申请费·学费 硕士 20,000（艺术 30,000）·博士 25,000 元/年·宿舍 2 人间 3,500 元·保险 800 元·体检与居留许可约 2,000 元·2027-09-01 基准 硕士 30·博士 35 周岁以下·中文 HSK 5 级 180·英文 TOEFL iBT 80·IELTS 6.0·材料 13 项（A4 2 份邮寄）·推荐信 2 封·学习研究计划 1,000 字·体检 6 个月·无犯罪记录 6 个月·CSC B 类 10386·福建省政府·福州大学奖学金·1958 年·双一流·211·福州）",
      en="Fuzhou University 2027 international master's and PhD (announced 18 November 2026 · announcement to 30 April 2027 · CSC 30 January 2027 · entry September 2027 · master's 3 years, PhD 4 years · master's 75 Chinese-taught majors (21 schools and institutes) + 1 English-taught (Civil Engineering) · PhD 32 Chinese-taught majors and 5 English-taught schools · no application fee · tuition master's 20,000 (art 30,000), PhD 25,000 RMB a year · dormitory double 3,500 RMB · insurance 800 RMB · medical check and residence permit about 2,000 RMB · as of 1 September 2027 master's 30, PhD 35 or under · Chinese HSK Level 5 180 · English TOEFL iBT 80, IELTS 6.0 · 13 documents (A4, two copies by post) · 2 recommendation letters · study and research plan 1,000 characters · medical record 6 months · non-criminal record 6 months · CSC Type B 10386 · Fujian provincial and Fuzhou University scholarships · 1958 · Double First-Class · 211 · Fuzhou)",
      ko_note="<b>2027-04-30 마감</b>(CSC 01-30)·<b>석사 중국어 75·영어 1(토목공학)·박사 중국어 32·영어 5개 학원</b>·석 3년·박 4년·2027년 9월 입학 · 석 30세·박 35세 이하(2027-09-01 기준)·<b>HSK 5급 180 / TOEFL iBT 80·IELTS 6.0</b> · 서류 13종(A4 2부 우편)·추천서 2통·연구계획 1,000자·체검·무범죄 6개월 · 학비 <b>석 20,000(예술 30,000)·박 25,000위안/년</b>·지원비 없음·기숙 2인실 3,500위안·보험 800위안 · CSC B(10386)·푸젠성·푸저우대 장학금",
      zh_note="<b>2027-04-30 截止</b>（CSC 01-30）·<b>硕士 中文 75·英文 1（土木工程）·博士 中文 32·英文 5 个学院</b>·硕 3 年·博 4 年·2027 年 9 月入学 · 硕士 30·博士 35 周岁以下（2027-09-01 基准）·<b>HSK 5 级 180 / TOEFL iBT 80·IELTS 6.0</b> · 材料 13 项（A4 2 份邮寄）·推荐信 2 封·研究计划 1,000 字·体检·无犯罪记录 6 个月 · 学费 <b>硕士 20,000（艺术 30,000）·博士 25,000 元/年</b>·无申请费·宿舍 2 人间 3,500 元·保险 800 元 · CSC B 类（10386）·福建省政府·福州大学奖学金",
      en_note="<b>Deadline 30 April 2027</b> (CSC 30 January) · <b>master's 75 Chinese-taught and 1 English-taught (Civil Engineering) majors · PhD 32 Chinese-taught majors and 5 English-taught schools</b> · master's 3 years, PhD 4 years · entry September 2027 · master's 30, PhD 35 or under (as of 1 September 2027) · <b>HSK Level 5 180 / TOEFL iBT 80, IELTS 6.0</b> · 13 documents (A4, two copies by post) · 2 recommendation letters · research plan 1,000 characters · medical and non-criminal records 6 months · tuition <b>master's 20,000 (art 30,000), PhD 25,000 RMB a year</b> · no application fee · dormitory double 3,500 RMB · insurance 800 RMB · CSC Type B (10386) · Fujian provincial and Fuzhou University scholarships"),
 dict(slug="xtu-grad-2027", cafe=183, date="2027-04-30",
      ko_rot="샹탄대 2027 대학원", zh_rot="湘潭大学 2027 研究生", en_rot="Xiangtan University 2027 Graduate",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="샹탄대 2027 국제학생 석·박사(자비 학위 2027-04-30·어학연수 05-31·2027년 9월 입학·석·박 3~4년·HSK 4급 이상·영어 IELTS 6.0·TOEFL 80·18세 이상·석 35세·박 40세 이하·중국어·영어 수업·서류 12종(추천서 2통·자기소개 영상 50MB 이내·학습계획·체검·무범죄 2026-10-01 이후·예금 1년분)·신청비 없음·학비 석 18,000·박 23,000위안/년(학부·어학연수 14,000)·보험 학기 400·년 800·기숙 1인실 월 900·2인실 600위안·CSC 10530·국제중문교사·후난성 일대일로·샹탄대 국제학생 장학금·1958년·쌍일류·수학 세계 일류·ESI 1% 7개·샹탄)",
      zh="湘潭大学 2027 年国际学生硕士·博士（自费学位 2027-04-30·语言进修 05-31·2027 年 9 月入学·硕·博 3~4 年·HSK 4 级以上·英文 IELTS 6.0·TOEFL 80·满 18 周岁·硕士 35·博士 40 周岁以下·中文·英文授课·材料 12 种（推荐信 2 封·自我介绍视频 50MB 以内·学习计划·体检·无犯罪记录 2026-10-01 以后·存款 1 年费用）·无申请费·学费 硕士 18,000·博士 23,000 元/年（本科·语言进修 14,000）·保险 学期 400·学年 800·宿舍 1 人间 900·2 人间 600 元/月·CSC 10530·国际中文教师·湖南省一带一路·湘潭大学国际学生奖学金·1958 年·双一流·数学世界一流·ESI 前 1% 7 个·湘潭）",
      en="Xiangtan University 2027 international master's and PhD (self-funded degree 30 April 2027 · language study 31 May · entry September 2027 · master's and PhD 3–4 years · HSK Level 4 or above · English IELTS 6.0, TOEFL 80 · aged 18 or over · master's 35, PhD 40 or under · Chinese and English taught · 12 documents (2 recommendation letters · self-introduction video within 50MB · study plan · medical and non-criminal records after 1 October 2026 · deposit for one year) · no application fee · tuition master's 18,000, PhD 23,000 RMB a year (bachelor's and language study 14,000) · insurance 400 a semester, 800 a year · dormitory single 900, double 600 RMB a month · CSC 10530 · International Chinese Language Teacher · Hunan Belt and Road · XTU International Student Scholarship · 1958 · Double First-Class · mathematics world-class · 7 ESI top 1% · Xiangtan)",
      ko_note="<b>자비 학위 2027-04-30 마감</b>(어학연수 05-31)·석·박 3~4년·2027년 9월 입학 · 18세 이상·석 35세·박 40세 이하·<b>HSK 4급 이상 / IELTS 6.0·TOEFL 80</b> · 서류 12종(추천서 2통·자기소개 영상 50MB·체검·무범죄 2026-10-01 이후·예금 1년분) · 학비 <b>석 18,000·박 23,000위안/년</b>·보험 400/800위안·기숙 1인실 900·2인실 600위안/월 · CSC(10530)·국제중문교사·후난성 일대일로·샹탄대 국제학생 장학금",
      zh_note="<b>自费学位 2027-04-30 截止</b>（语言进修 05-31）·硕·博 3~4 年·2027 年 9 月入学 · 满 18 周岁·硕士 35·博士 40 周岁以下·<b>HSK 4 级以上 / IELTS 6.0·TOEFL 80</b> · 材料 12 种（推荐信 2 封·自我介绍视频 50MB·体检·无犯罪记录 2026-10-01 以后·存款 1 年费用） · 学费 <b>硕士 18,000·博士 23,000 元/年</b>·保险 400/800 元·宿舍 1 人间 900·2 人间 600 元/月 · CSC（10530）·国际中文教师·湖南省一带一路·湘潭大学国际学生奖学金",
      en_note="<b>Self-funded degree deadline 30 April 2027</b> (language study 31 May) · master's and PhD 3–4 years · entry September 2027 · aged 18 or over · master's 35, PhD 40 or under · <b>HSK Level 4 or above / IELTS 6.0, TOEFL 80</b> · 12 documents (2 recommendation letters · self-introduction video 50MB · medical and non-criminal records after 1 October 2026 · deposit for one year) · tuition <b>master's 18,000, PhD 23,000 RMB a year</b> · insurance 400/800 RMB · dormitory single 900, double 600 RMB a month · CSC (10530) · International Chinese Language Teacher · Hunan Belt and Road · XTU International Student Scholarship"),
 dict(slug="njust-grad-2027", cafe=184, date="2027-06-15",
      ko_rot="남경이공대 2027 대학원", zh_rot="南京理工大学 2027 研究生", en_rot="NJUST 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="남경이공대 2027 국제학생 석·박사(2026-10-20~2027-06-15·2027년 9월 입학·석 3년·박 4년·중어 HSK 5급 이상·영어 IELTS 5.5·TOEFL 80·Duolingo 90·석 35세·박 40세 이하·서류 11종(지도교수 수락서 권장·연구계획 1,000단어·추천서 2통·체검·무범죄 6개월·재력 증명)·신청비 500위안 불환·학비 석 중 24,000·영 36,000·박 중 36,000·영 44,200위안/년·기숙 석 4,000(4인실)·박 9,000(2인실)·CSC·란산 장학금·1953년·공업정보화부 직속·21개 학원·ESI 1% 12개·난징)",
      zh="南京理工大学 2027 年国际学生硕士·博士（2026-10-20~2027-06-15·2027 年 9 月入学·硕 3 年·博 4 年·中文 HSK 5 级以上·英文 IELTS 5.5·TOEFL 80·Duolingo 90·硕士 35·博士 40 周岁以下·材料 11 项（导师接收函建议·研究计划 1,000 单词·推荐信 2 封·体检·无犯罪记录 6 个月·财力证明）·申请费 500 元不退·学费 硕士 中文 24,000·英文 36,000·博士 中文 36,000·英文 44,200 元/年·宿舍 硕士 4,000（4 人间）·博士 9,000（2 人间）·CSC·兰杉奖学金·1953 年·工业和信息化部直属·21 个学院·ESI 前 1% 12 个·南京）",
      en="Nanjing University of Science and Technology 2027 international master's and PhD (20 October 2026 – 15 June 2027 · entry September 2027 · master's 3 years, PhD 4 years · Chinese HSK Level 5 or above · English IELTS 5.5, TOEFL 80, Duolingo 90 · master's 35, PhD 40 or under · 11 documents (supervisor acceptance letter recommended · research plan 1,000 words · 2 recommendation letters · medical and non-criminal records 6 months · financial proof) · application fee 500 RMB non-refundable · tuition master's Chinese 24,000, English 36,000; PhD Chinese 36,000, English 44,200 RMB a year · dormitory master's 4,000 (quadruple), PhD 9,000 (double) · CSC · Lanshan Scholarship · 1953 · directly under MIIT · 21 schools · 12 ESI top 1% · Nanjing)",
      ko_note="<b>2027-06-15 마감</b>·석 3년·박 4년·2027년 9월 입학·1~6월 조건부 합격·7월 결과 · 석 35세·박 40세 이하·<b>HSK 5급 이상 / IELTS 5.5·TOEFL 80·Duolingo 90</b> · 서류 11종(지도교수 수락서 권장·연구계획 1,000단어·추천서 2통·체검·무범죄 6개월·재력) · 신청비 500위안(불환)·학비 <b>석 중 24,000·영 36,000·박 중 36,000·영 44,200위안/년</b>·기숙 석 4,000(4인실)·박 9,000(2인실) · CSC·란산 장학금",
      zh_note="<b>2027-06-15 截止</b>·硕 3 年·博 4 年·2027 年 9 月入学·1~6 月有条件录取·7 月结果 · 硕士 35·博士 40 周岁以下·<b>HSK 5 级以上 / IELTS 5.5·TOEFL 80·Duolingo 90</b> · 材料 11 项（导师接收函建议·研究计划 1,000 单词·推荐信 2 封·体检·无犯罪记录 6 个月·财力） · 申请费 500 元（不退）·学费 <b>硕士 中文 24,000·英文 36,000·博士 中文 36,000·英文 44,200 元/年</b>·宿舍 硕士 4,000（4 人间）·博士 9,000（2 人间） · CSC·兰杉奖学金",
      en_note="<b>Deadline 15 June 2027</b> · master's 3 years, PhD 4 years · entry September 2027 · conditional admission January–June · results July · master's 35, PhD 40 or under · <b>HSK Level 5 or above / IELTS 5.5, TOEFL 80, Duolingo 90</b> · 11 documents (supervisor acceptance letter recommended · research plan 1,000 words · 2 recommendation letters · medical and non-criminal records 6 months · financial proof) · application fee 500 RMB (non-refundable) · tuition <b>master's Chinese 24,000, English 36,000; PhD Chinese 36,000, English 44,200 RMB a year</b> · dormitory master's 4,000 (quadruple), PhD 9,000 (double) · CSC · Lanshan Scholarship"),
 dict(slug="zjnu-grad-2027", cafe=185, date="2027-06-30",
      ko_rot="절강사범대 2027 대학원", zh_rot="浙江师范大学 2027 研究生", en_rot="Zhejiang Normal University 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="절강사범대 2027 국제학생 석·박사(2027-02-01~06-30·온라인만·2027년 9월 입학·중국어 석 30·영어 석 13·중국어 박 9·영어 박 9개 전공·석 원칙 18~35세·박 18~40세·서류 15종(박 16종·예금 3만 위안 이상·추천서 2통·학습계획 1,000자·무마약 선언서·정신건강 설문지·체검·무범죄 6개월·박 지도교수 수락서)·신청비 400위안 불환·학비 석 중 22,000·영 24,000·MBA 26,000·박 중 25,000·영 27,000위안/년·기숙 2인실 월 450~600·4인실 300·보험 1,000위안/년·CSC A·B(10345)·국제중문교사·상무부·저장성·교내 장학금·1956년·진화·ESI 1% 10개·U.S. News 세계 384위)",
      zh="浙江师范大学 2027 年国际学生硕士·博士（2027-02-01~06-30·仅在线·2027 年 9 月入学·中文授课硕士 30·英文 13·中文博士 9·英文 9 个专业·硕士原则 18~35 岁·博士 18~40 岁·材料 15 种（博士 16 种·存款 3 万元以上·推荐信 2 封·学习计划 1,000 字·无吸毒声明·心理健康问卷·体检·无犯罪记录 6 个月·博士导师接收函）·申请费 400 元不退·学费 硕士 中文 22,000·英文 24,000·MBA 26,000·博士 中文 25,000·英文 27,000 元/年·宿舍 2 人间 450~600·4 人间 300 元/月·保险 1,000 元/年·CSC A·B（10345）·国际中文教师·商务部·浙江省·校内奖学金·1956 年·金华·ESI 前 1% 10 个·U.S. News 世界 384 位）",
      en="Zhejiang Normal University 2027 international master's and PhD (1 February – 30 June 2027 · online only · entry September 2027 · 30 Chinese-taught and 13 English-taught master's majors · 9 Chinese-taught and 9 English-taught PhD majors · master's normally 18–35, PhD 18–40 · 15 documents (PhD 16 · deposit 30,000 RMB+ · 2 recommendation letters · study plan 1,000 characters · no-drug declaration · mental health questionnaire · medical and non-criminal records 6 months · PhD supervisor acceptance letter) · application fee 400 RMB non-refundable · tuition master's Chinese 22,000, English 24,000, MBA 26,000; PhD Chinese 25,000, English 27,000 RMB a year · dormitory double 450–600, quadruple 300 RMB a month · insurance 1,000 RMB a year · CSC Type A/B (10345) · International Chinese Language Teacher · MOFCOM · Zhejiang provincial · campus scholarships · 1956 · Jinhua · 10 ESI top 1% · U.S. News world 384)",
      ko_note="<b>2027-02-01~06-30</b>(온라인만)·<b>중국어 석 30·영어 13·박 중 9·영 9개 전공</b>·2027년 9월 입학 · 석 18~35세·박 18~40세·언어 요구 전공별 · 서류 15종(박 16종·예금 3만 위안·추천서 2통·학습계획 1,000자·무마약 선언서·정신건강 설문지·박 지도교수 수락서) · 신청비 400위안(불환)·학비 <b>석 22,000~26,000·박 25,000~27,000위안/년</b>·기숙 2인실 450~600·4인실 300위안/월·보험 1,000위안/년 · CSC A·B(10345)·국제중문교사·상무부·저장성·교내 장학금",
      zh_note="<b>2027-02-01~06-30</b>（仅在线）·<b>中文硕士 30·英文 13·博士 中文 9·英文 9 个专业</b>·2027 年 9 月入学 · 硕士 18~35 岁·博士 18~40 岁·语言要求按专业 · 材料 15 种（博士 16 种·存款 3 万元·推荐信 2 封·学习计划 1,000 字·无吸毒声明·心理健康问卷·博士导师接收函） · 申请费 400 元（不退）·学费 <b>硕士 22,000~26,000·博士 25,000~27,000 元/年</b>·宿舍 2 人间 450~600·4 人间 300 元/月·保险 1,000 元/年 · CSC A·B（10345）·国际中文教师·商务部·浙江省·校内奖学金",
      en_note="<b>1 February – 30 June 2027</b> (online only) · <b>30 Chinese-taught and 13 English-taught master's majors · 9 Chinese-taught and 9 English-taught PhD majors</b> · entry September 2027 · master's 18–35, PhD 18–40 · language requirements per major · 15 documents (PhD 16 · deposit 30,000 RMB · 2 recommendation letters · study plan 1,000 characters · no-drug declaration · mental health questionnaire · PhD supervisor acceptance letter) · application fee 400 RMB (non-refundable) · tuition <b>master's 22,000–26,000, PhD 25,000–27,000 RMB a year</b> · dormitory double 450–600, quadruple 300 RMB a month · insurance 1,000 RMB a year · CSC Type A/B (10345) · International Chinese Language Teacher · MOFCOM · Zhejiang provincial · campus scholarships"),
 dict(slug="neu-grad-2027", cafe=186, date="2027-05-30",
      ko_rot="동북대 2027 대학원", zh_rot="东北大学 2027 研究生", en_rot="Northeastern University 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="동북대 2027 국제학생 석·박사(자비 2026-11-01~2027-05-30·2027년 9월 입학·석 2~3년·박 4년·석 영어 수업 4개 학원·신HSK 5급 180 이상·영어 TOEFL·IELTS·만 20세 이상·CSC 석 <35·박 ≤40(1987-09-01 이후)·서류 석 10종(박 지도교수 수락서 필수·학습계획 1,000자·추천서 2통·체검 2026-11-01 이후·무범죄)·자비 신청비 500위안(장학금 지원자 없음)·학비 석 22,000·26,000(IMBA 30,000·친황다오 민족학 20,000·광학·로봇 25,000)·박 28,000·33,000위안/년·기숙 32~60위안/일·보험 800위안/년부터·CSC 고수평·실크로드·랴오닝성 장학금(박사)·1923년·교육부 직속·211·985·쌍일류·선양)",
      zh="东北大学 2027 年国际学生硕士·博士（自费 2026-11-01~2027-05-30·2027 年 9 月入学·硕 2~3 年·博 4 年·硕士英文授课 4 个学院·新 HSK 5 级 180 以上·英文 TOEFL·IELTS·满 20 岁·CSC 硕士未满 35·博士 40 岁以下（1987-09-01 以后出生）·材料 硕士 10 项（博士导师接收函必交·学习计划 1,000 字·推荐信 2 封·体检 2026-11-01 以后·无犯罪记录）·自费申请费 500 元（奖学金申请者无）·学费 硕士 22,000·26,000（IMBA 30,000·秦皇岛民族学 20,000·光学·机器人 25,000）·博士 28,000·33,000 元/年·宿舍 32~60 元/日·保险 800 元/年起·CSC 高水平·丝绸之路·辽宁省政府奖学金（博士）·1923 年·教育部直属·211·985·双一流·沈阳）",
      en="Northeastern University (Shenyang) 2027 international master's and PhD (self-funded 1 November 2026 – 30 May 2027 · entry September 2027 · master's 2–3 years, PhD 4 years · four English-taught master's schools · new HSK Level 5 180 or above · English TOEFL, IELTS · aged 20 or over · CSC master's under 35, PhD 40 or under (born after 1 September 1987) · master's 10 documents (PhD supervisor acceptance letter required · study plan 1,000 characters · 2 recommendation letters · medical exam after 1 November 2026 · non-criminal record) · self-funded application fee 500 RMB (none for scholarship applicants) · tuition master's 22,000/26,000 (IMBA 30,000; Qinhuangdao ethnology 20,000; optical and robotics 25,000), PhD 28,000/33,000 RMB a year · dormitory 32–60 RMB a day · insurance from 800 RMB a year · CSC High-Level · Silk Road · Liaoning provincial scholarship (PhD) · 1923 · directly under the Ministry of Education · 211 · 985 · Double First-Class · Shenyang)",
      ko_note="<b>자비 2026-11-01~2027-05-30</b>(온라인만)·석 2~3년·박 4년·2027년 9월 입학 · 만 20세 이상·CSC 석 <35·박 ≤40·<b>신HSK 5급 180 / TOEFL·IELTS</b>·<b>박사 지도교수 수락서 필수</b> · 서류 석 10종(학습계획 1,000자·추천서 2통·체검 2026-11-01 이후·무범죄) · 자비 신청비 500위안(장학금 지원자 없음)·학비 <b>석 22,000·26,000(IMBA 30,000)·박 28,000·33,000위안/년</b>·기숙 32~60위안/일·보험 800위안/년부터 · CSC 고수평·실크로드·랴오닝성(박사)",
      zh_note="<b>自费 2026-11-01~2027-05-30</b>（仅在线）·硕 2~3 年·博 4 年·2027 年 9 月入学 · 满 20 岁·CSC 硕士未满 35·博士 40 岁以下·<b>新 HSK 5 级 180 / TOEFL·IELTS</b>·<b>博士导师接收函必交</b> · 材料 硕士 10 项（学习计划 1,000 字·推荐信 2 封·体检 2026-11-01 以后·无犯罪记录） · 自费申请费 500 元（奖学金申请者无）·学费 <b>硕士 22,000·26,000（IMBA 30,000）·博士 28,000·33,000 元/年</b>·宿舍 32~60 元/日·保险 800 元/年起 · CSC 高水平·丝绸之路·辽宁省政府（博士）",
      en_note="<b>Self-funded 1 November 2026 – 30 May 2027</b> (online only) · master's 2–3 years, PhD 4 years · entry September 2027 · aged 20 or over · CSC master's under 35, PhD 40 or under · <b>new HSK Level 5 180 / TOEFL, IELTS</b> · <b>PhD supervisor acceptance letter required</b> · master's 10 documents (study plan 1,000 characters · 2 recommendation letters · medical exam after 1 November 2026 · non-criminal record) · self-funded application fee 500 RMB (none for scholarship applicants) · tuition <b>master's 22,000/26,000 (IMBA 30,000), PhD 28,000/33,000 RMB a year</b> · dormitory 32–60 RMB a day · insurance from 800 RMB a year · CSC High-Level · Silk Road · Liaoning provincial (PhD)"),
 dict(slug="zstu-grad-2027", cafe=187, date="2027-04-30",
      ko_rot="절강이공대 2027 대학원", zh_rot="浙江理工大学 2027 研究生", en_rot="Zhejiang Sci-Tech University 2027 Graduate",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="절강이공대 2027 국제학생 석·박사(2026-11-12 공고·학원 대학원 안내 4월 30일까지·지원 일정은 홈페이지 공지·2027년 9월 가을학기·석 3년·박 4년(학부 4·건축 5년)·항저우 샤사·등록비 300위안·학비 석 25,000·박 30,000위안/년(학부 15,000~22,000·한어연수 학기 7,000·연 14,000)·기숙 2인실 월 450(학기 2,700·학년 5,400)·보험 800위안/년(반년 400)·학위 중국어 수업 新HSK 4급 180 이상·영어 IELTS 5.5·TOEFL 80·석 원칙 35세 이하·서류(추천서 2통+지도교수 수락서·체검 6개월·학부 CSCA)·중국정부·절강성·절강이공대 장학금·총장·신입생·재학생 장학금·120년 역사·ESI 2‰ 화학·재료·공학)",
      zh="浙江理工大学 2027 年国际学生硕士·博士（2026-11-12 公告·学院研究生说明 4 月 30 日前·申请日程按学院网站公告·2027 年 9 月秋季入学·硕 3 年·博 4 年（本科 4·建筑 5 年）·杭州下沙·注册费 300 元·学费 硕士 25,000·博士 30,000 元/年（本科 15,000~22,000·汉语进修 学期 7,000·年 14,000）·宿舍 2 人间 450 元/月（学期 2,700·学年 5,400）·保险 800 元/年（半年 400）·学位中文授课 新 HSK 4 级 180 以上·英文 IELTS 5.5·TOEFL 80·硕士原则 35 周岁以下·材料（推荐信 2 封+导师接收函·体检 6 个月·本科 CSCA）·中国政府·浙江省政府·浙江理工大学奖学金·校长·新生·在校生奖学金·120 余年·ESI 前 2‰ 化学·材料·工程学）",
      en="Zhejiang Sci-Tech University 2027 international master's and PhD (announced 12 November 2026 · graduate school guidance 30 April · schedule per School of International Education notices · entry September 2027 · master's 3 years, PhD 4 years (bachelor's 4, architecture 5) · Xiasha, Hangzhou · registration fee 300 RMB · tuition master's 25,000, PhD 30,000 RMB a year (bachelor's 15,000–22,000 · Chinese language 7,000 a semester, 14,000 a year) · dormitory double 450 RMB a month (2,700 a semester, 5,400 a year) · insurance 800 RMB a year (400 for half a year) · Chinese-taught degree programmes new HSK Level 4 180 or above · English IELTS 5.5, TOEFL 80 · master's normally 35 or under · documents (2 recommendation letters + supervisor acceptance letter · medical form 6 months · bachelor's CSCA) · Chinese Government, Zhejiang provincial, ZSTU scholarships · president, newcomer, current-student scholarships · 120+ years · chemistry, materials, engineering in ESI top 2‰)",
      ko_note="<b>4월 30일 참고 마감</b>(학원 대학원 안내·지원 일정은 홈페이지 공지)·석 3년·박 4년·2027년 9월 가을학기 · 석 원칙 35세 이하·<b>学位中文授课 新HSK 4급 180 / IELTS 5.5·TOEFL 80</b> · 서류(추천서 2통+지도교수 수락서·체검 6개월·학부 CSCA) · 등록비 300위안·학비 <b>석 25,000·박 30,000위안/년</b>·기숙 2인실 450위안/월·보험 800위안/년 · 중국정부·절강성·절강이공대·총장·신입생·재학생 장학금",
      zh_note="<b>4 月 30 日参考截止</b>（学院研究生说明·日程按学院网站公告）·硕 3 年·博 4 年·2027 年 9 月秋季入学 · 硕士原则 35 周岁以下·<b>学位中文授课 新 HSK 4 级 180 / IELTS 5.5·TOEFL 80</b> · 材料（推荐信 2 封+导师接收函·体检 6 个月·本科 CSCA） · 注册费 300 元·学费 <b>硕士 25,000·博士 30,000 元/年</b>·宿舍 2 人间 450 元/月·保险 800 元/年 · 中国政府·浙江省政府·浙江理工大学·校长·新生·在校生奖学金",
      en_note="<b>30 April reference deadline</b> (graduate school guidance · schedule per School of International Education notices) · master's 3 years, PhD 4 years · entry September 2027 · master's normally 35 or under · <b>Chinese-taught degree programmes new HSK Level 4 180 / IELTS 5.5, TOEFL 80</b> · documents (2 recommendation letters + supervisor acceptance letter · medical form 6 months · bachelor's CSCA) · registration fee 300 RMB · tuition <b>master's 25,000, PhD 30,000 RMB a year</b> · dormitory double 450 RMB a month · insurance 800 RMB a year · Chinese Government · Zhejiang provincial · ZSTU · president, newcomer, current-student scholarships"),
 dict(slug="fjnu-grad-2027", cafe=188, date="2027-05-30",
      ko_rot="복건사범대 2027 대학원", zh_rot="福建师范大学 2027 研究生", en_rot="Fujian Normal University 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="복건사범대 2027 국제학생 석·박사 자비(2027-03-01~05-30·지정 메일 제출·9월 입학·석 3년·박 4년·석 18세 이상·보통 35세 이하·박 18세 이상·보통 40세 이하·중어 HSK 5급 180·영어 IELTS·TOEFL·지도교수 예수락서 원칙(국제중문교육 석사 제외)·석·박 서류 12종(여권 2028-07 이후·사진 200KB 이하 295×413·추천서 2통·개인 진술서/박사 来华学习计划 1,000자·체검 6개월·무범죄 6개월·경제보증 5만 위안 권장·예술 작품)·등록비 400위안(입학 후)·학비 석 문 21,000·이 25,000·예술 27,000·박 문 25,000·이 31,000·예술 37,000위안/년·숙소 석 1,300·박 2,200위안/년·보험 600위안/년·CSC·교육부 장학금·푸저우 치산·창산·ESI 1% 10개)",
      zh="福建师范大学 2027 年国际学生硕士·博士（自费）（2027-03-01~05-30·指定邮箱提交·9 月入学·硕 3 年·博 4 年·硕士 18 周岁以上·一般 35 岁以下·博士 18 周岁以上·一般 40 岁以下·中文 HSK 5 级 180·英文 IELTS·TOEFL·导师预接收函为原则（国际中文教育硕士除外）·硕·博 材料各 12 种（护照 2028-07 以后·照片 200KB 以下 295×413·推荐信 2 封·个人陈述/博士来华学习计划 1,000 字·体检 6 个月·无犯罪记录 6 个月·经济保证 5 万元以上建议·艺术类作品）·注册费 400 元（入学后）·学费 硕士 文科 21,000·理科 25,000·术科 27,000·博士 文科 25,000·理科 31,000·术科 37,000 元/年·住宿 硕士 1,300·博士 2,200 元/年·医保 600 元/年·CSC·教育部奖学金·福州旗山·仓山·ESI 前 1% 10 个）",
      en="Fujian Normal University 2027 international master's and PhD (self-funded) (1–30 May 2027 · submit to the designated email · entry September · master's 3 years, PhD 4 years · master's aged 18+ normally under 35 · PhD aged 18+ normally under 40 · Chinese HSK Level 5 180 · English IELTS, TOEFL · supervisor pre-acceptance letter in principle (except TCSOL master's) · 12 documents each for master's and PhD (passport valid after July 2028 · photo under 200KB, 295×413 · 2 recommendation letters · personal statement / PhD study plan 1,000 characters · medical and non-criminal records 6 months · financial guarantee 50,000 RMB+ recommended · works for arts) · registration fee 400 RMB (after entry) · tuition master's humanities 21,000, science 25,000, arts 27,000; PhD humanities 25,000, science 31,000, arts 37,000 RMB a year · accommodation master's 1,300, PhD 2,200 RMB a year · insurance 600 RMB a year · CSC · Ministry of Education scholarship · Fuzhou Qishan and Cangshan · 10 ESI top 1%)",
      ko_note="<b>자비 2027-03-01~05-30</b>(지정 메일)·석 3년·박 4년·9월 입학 · 석 보통 35세·박 보통 40세 이하·<b>HSK 5급 180 / IELTS·TOEFL</b>·<b>지도교수 예수락서</b>(국제중문교육 석사 제외) · 서류 12종(여권 2028-07 이후·추천서 2통·박사 학습계획 1,000자·체검·무범죄 6개월·경제보증 5만 위안 권장) · 등록비 400위안·학비 <b>석 21,000~27,000·박 25,000~37,000위안/년</b>·숙소 1,300·2,200위안/년·보험 600위안/년 · CSC·교육부 장학금(별도 기간)",
      zh_note="<b>自费 2027-03-01~05-30</b>（指定邮箱）·硕 3 年·博 4 年·9 月入学 · 硕士一般 35 岁·博士一般 40 岁以下·<b>HSK 5 级 180 / IELTS·TOEFL</b>·<b>导师预接收函</b>（国际中文教育硕士除外） · 材料 12 种（护照 2028-07 以后·推荐信 2 封·博士学习计划 1,000 字·体检·无犯罪记录 6 个月·经济保证 5 万元以上建议） · 注册费 400 元·学费 <b>硕士 21,000~27,000·博士 25,000~37,000 元/年</b>·住宿 1,300·2,200 元/年·医保 600 元/年 · CSC·教育部奖学金（另行公告）",
      en_note="<b>Self-funded 1–30 May 2027</b> (designated email) · master's 3 years, PhD 4 years · entry September · master's normally under 35, PhD normally under 40 · <b>HSK Level 5 180 / IELTS, TOEFL</b> · <b>supervisor pre-acceptance letter</b> (except TCSOL master's) · 12 documents (passport valid after July 2028 · 2 recommendation letters · PhD study plan 1,000 characters · medical and non-criminal records 6 months · financial guarantee 50,000 RMB+ recommended) · registration fee 400 RMB · tuition <b>master's 21,000–27,000, PhD 25,000–37,000 RMB a year</b> · accommodation 1,300 / 2,200 RMB a year · insurance 600 RMB a year · CSC · Ministry of Education scholarship (separate announcements)"),
 dict(slug="xmu-phd-2027", cafe=189, date="2027-05-31",
      ko_rot="하문대 2027 박사", zh_rot="厦门大学 2027 博士", en_rot="Xiamen University 2027 PhD",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="하문대 2027 국제학생 박사(2026-10-10 공고·2026-12-01 접수 시작·자비 2027-05-31·CSC B·新汉学 2027-02-20·푸젠성·신입생·해안대 2027-04-30·4년(최장 8년)·9월 입학·일반 50세 이하·석사 학위·중문 인문사회·경제경영법·예술 HSK 5급 210·이공의·체육 4급 210·영어 TOEFL iBT 80(C310)·IELTS 6.0·심사료 400위안 불환·서류 13종(여권 2027-10-31 이후·추천서 2통·연구계획 1,000자·출생증명·부모 신분증·체검표 6개월·경제보증서·무범죄 6개월·예술 작품 필수)·학비 중문 문 30,000·그 외 34,000·영문 문 42,000·그 외 55,000위안/년(4년 중 앞 3년만)·보험 800·思明 2인실 1일 35~65·翔安 1,200~4,000·漳州 1,100~1,200위안/년·CSC B 10384·푸젠성(박 5만)·신입생·해안대·商务部·1921년 천자갱·교육부 직속·211·985)",
      zh="厦门大学 2027 年国际学生博士（2026-10-10 公告·2026-12-01 开放·自费 2027-05-31·CSC B·新汉学 2027-02-20·福建省政府·新生·海岸带 2027-04-30·4 年（最长 8 年）·9 月入学·一般 50 周岁以下·硕士学位·中文 人文社科·经管法·艺术 HSK 5 级 210·理工医·体育 4 级 210·英文 TOEFL iBT 80（C310）·IELTS 6.0·报考费 400 元不退·材料 13 项（护照 2027-10-31 以后·推荐信 2 封·研究计划 1,000 字·出生证明·父母身份证件·体检记录表 6 个月·经济保证书·无犯罪记录 6 个月·艺术类作品必交）·学费 中文 文科 30,000·其他 34,000·英文 文科 42,000·其他 55,000 元/年（4 年中前 3 年）·保险 800·思明 2 人间 35~65 元/日·翔安 1,200~4,000·漳州 1,100~1,200 元/年·CSC B 10384·福建省政府（博士 5 万元）·新生·海岸带·商务部·1921 年陈嘉庚·教育部直属·211·985）",
      en="Xiamen University 2027 international PhD (announced 10 October 2026 · opens 1 December 2026 · self-funded 31 May 2027 · CSC Type B and New Sinology 20 February 2027 · Fujian provincial, newcomer and coastal scholarships 30 April 2027 · 4 years (up to 8) · entry September · generally 50 or under · master's degree · Chinese: humanities, social sciences, business, law, art HSK Level 5 210; science, engineering, medicine, sport Level 4 210 · English TOEFL iBT 80 (C310), IELTS 6.0 · application fee 400 RMB non-refundable · 13 documents (passport valid after 31 October 2027 · 2 recommendation letters · research plan 1,000 characters · birth certificate · parents' ID · medical record 6 months · financial guarantee · non-criminal record 6 months · works required for arts) · tuition Chinese humanities 30,000, others 34,000; English humanities 42,000, others 55,000 RMB a year (first 3 of 4 years) · insurance 800 · Siming double 35–65 RMB a day · Xiang'an 1,200–4,000 · Zhangzhou 1,100–1,200 RMB a year · CSC Type B 10384 · Fujian provincial (PhD 50,000) · newcomer · coastal · MOFCOM · 1921 Tan Kah Kee · directly under the Ministry of Education · 211 · 985)",
      ko_note="<b>자비 2027-05-31</b>(12-01 접수 개시)·CSC B·新汉学 02-20·푸젠성·신입생·해안대 04-30·4년(최장 8년)·9월 입학 · 일반 50세 이하·<b>HSK 5급 210(인문·경제법·예술)·4급 210(이공의·체육) / TOEFL iBT 80·IELTS 6.0</b> · 심사료 400위안(불환)·서류 13종(여권 2027-10-31 이후·연구계획 1,000자·추천서 2통·체검표·경제보증서·무범죄 6개월·예술 작품 필수) · 학비 <b>중문 30,000·34,000·영문 42,000·55,000위안/년(前 3년만)</b>·보험 800·思明 35~65위안/일·翔安 1,200~4,000위안/년 · CSC B(10384)·푸젠성(박 5만)·신입생·해안대·商务部",
      zh_note="<b>自费 2027-05-31</b>（12-01 开放）·CSC B·新汉学 02-20·福建省政府·新生·海岸带 04-30·4 年（最长 8 年）·9 月入学 · 一般 50 周岁以下·<b>HSK 5 级 210（人文·经管法·艺术）·4 级 210（理工医·体育）/ TOEFL iBT 80·IELTS 6.0</b> · 报考费 400 元（不退）·材料 13 项（护照 2027-10-31 以后·研究计划 1,000 字·推荐信 2 封·体检记录表·经济保证书·无犯罪记录 6 个月·艺术类作品必交） · 学费 <b>中文 30,000·34,000·英文 42,000·55,000 元/年（前 3 年）</b>·保险 800·思明 35~65 元/日·翔安 1,200~4,000 元/年 · CSC B（10384）·福建省政府（博士 5 万元）·新生·海岸带·商务部",
      en_note="<b>Self-funded 31 May 2027</b> (opens 1 December) · CSC Type B and New Sinology 20 February · Fujian provincial, newcomer, coastal 30 April · 4 years (up to 8) · entry September · generally 50 or under · <b>HSK Level 5 210 (humanities, business, law, art) / Level 4 210 (science, engineering, medicine, sport) / TOEFL iBT 80, IELTS 6.0</b> · application fee 400 RMB (non-refundable) · 13 documents (passport valid after 31 October 2027 · research plan 1,000 characters · 2 recommendation letters · medical record · financial guarantee · non-criminal record 6 months · works required for arts) · tuition <b>Chinese 30,000/34,000, English 42,000/55,000 RMB a year (first 3 years)</b> · insurance 800 · Siming 35–65 RMB a day · Xiang'an 1,200–4,000 RMB a year · CSC Type B (10384) · Fujian provincial (PhD 50,000) · newcomer · coastal · MOFCOM"),
 dict(slug="lzu-grad-2027", cafe=190, date="2027-06-30",
      ko_rot="란주대 2027 대학원", zh_rot="兰州大学 2027 研究生", en_rot="Lanzhou University 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="란주대 2027 국제학생 석·박사(2026-11-01~2027-06-30·장학금 지원자 02-28까지 서류·매년 9월 입학·석 2~3년·박 4년·석 35세·박 40세 이하·중문 문·역·철 HSK 5급 180·국제중문교육 석사 5급 210+HSKK 중급 60·그 외 4급 210·영어 IELTS 5.5·TOEFL 80·성적 3.0/4.0·3.75/5.0·75% 이상·서류 10종(여권 2027-03-01 이후·공증 학력·성적표·추천서 2통·연구계획 1,000자·무범죄 6개월 또는 서약서·예금 증명·언어 증명·지도교수 수락서 선택·체검표 6개월)·등록비 600위안·학비 석 문 25,000~30,000·이 30,000~35,000·의예 40,000~45,000·박 30,000~50,000위안/년·기숙 城关 월 900·榆中 2인실 학기 3,000·4인실 1,800·보험 학기 500·년 1,000·CSC B 기관코드 10730·1909년·교육부 직속·985·211·쌍일류 A류·ESI 1% 17개)",
      zh="兰州大学 2027 年国际学生硕士·博士（2026-11-01~2027-06-30·奖学金申请者 02-28 前交齐·每年 9 月入学·硕 2~3 年·博 4 年·硕士 35·博士 40 岁以下·中文 文学·历史·哲学 HSK 5 级 180·国际中文教育硕士 5 级 210+HSKK 中级 60·其他 4 级 210·英文 IELTS 5.5·TOEFL 80·成绩 3.0/4.0·3.75/5.0·75% 以上·材料 10 项（护照 2027-03-01 以后·公证学历·成绩单·推荐信 2 封·研究计划 1,000 字·无犯罪记录 6 个月或承诺书·存款证明·语言证明·导师接收函可选·体检表 6 个月）·注册费 600 元·学费 硕士 文 25,000~30,000·理 30,000~35,000·医艺 40,000~45,000·博士 30,000~50,000 元/年·宿舍 城关 900 元/月·榆中 2 人间 学期 3,000·4 人间 1,800·保险 学期 500·年 1,000·CSC B 类机构代码 10730·1909 年·教育部直属·985·211·双一流 A 类·ESI 前 1% 17 个）",
      en="Lanzhou University 2027 international master's and PhD (1 November 2026 – 30 June 2027 · scholarship applicants all documents by 28 February · entry every September · master's 2–3 years, PhD 4 years · master's under 35, PhD under 40 · Chinese: literature, history, philosophy HSK Level 5 180; TCSOL master's Level 5 210 + HSKK intermediate 60; others Level 4 210 · English IELTS 5.5, TOEFL 80 · grades 3.0/4.0, 3.75/5.0, 75%+ · 10 documents (passport valid after 1 March 2027 · notarised education · transcripts · 2 recommendation letters · research plan 1,000 characters · non-criminal record 6 months or undertaking · deposit certificate · language proof · supervisor acceptance letter optional · medical form 6 months) · registration fee 600 RMB · tuition master's humanities 25,000–30,000, science 30,000–35,000, medicine and art 40,000–45,000; PhD 30,000–50,000 RMB a year · dormitory Chengguan 900 RMB a month · Yuzhong double 3,000, quadruple 1,800 RMB a semester · insurance 500 a semester, 1,000 a year · CSC Type B institution code 10730 · 1909 · directly under the Ministry of Education · 985 · 211 · Double First-Class Type A · 17 ESI top 1%)",
      ko_note="<b>2027-06-30 마감</b>(장학금 지원자 02-28까지 서류)·석 2~3년·박 4년·매년 9월 입학 · 석 35세·박 40세 이하·<b>HSK 4급 210(문·역·철 5급 180·국제중문교육 5급 210+HSKK 60) / IELTS 5.5·TOEFL 80</b> · 서류 10종(공증 학력·성적표·추천서 2통·연구계획 1,000자·무범죄 6개월·예금 증명·체검표) · 등록비 600위안·학비 <b>석 25,000~45,000·박 30,000~50,000위안/년</b>·기숙 城关 900위안/월·榆中 3,000·1,800위안/학기·보험 500·1,000위안 · CSC B(10730)",
      zh_note="<b>2027-06-30 截止</b>（奖学金申请者 02-28 前交齐）·硕 2~3 年·博 4 年·每年 9 月入学 · 硕士 35·博士 40 岁以下·<b>HSK 4 级 210（文·史·哲 5 级 180·国际中文教育 5 级 210+HSKK 60）/ IELTS 5.5·TOEFL 80</b> · 材料 10 项（公证学历·成绩单·推荐信 2 封·研究计划 1,000 字·无犯罪记录 6 个月·存款证明·体检表） · 注册费 600 元·学费 <b>硕士 25,000~45,000·博士 30,000~50,000 元/年</b>·宿舍 城关 900 元/月·榆中 3,000·1,800 元/学期·保险 500·1,000 元 · CSC B（10730）",
      en_note="<b>Deadline 30 June 2027</b> (scholarship applicants all by 28 February) · master's 2–3 years, PhD 4 years · entry every September · master's under 35, PhD under 40 · <b>HSK Level 4 210 (literature, history, philosophy Level 5 180; TCSOL Level 5 210 + HSKK 60) / IELTS 5.5, TOEFL 80</b> · 10 documents (notarised education · transcripts · 2 recommendation letters · research plan 1,000 characters · non-criminal record 6 months · deposit certificate · medical form) · registration fee 600 RMB · tuition <b>master's 25,000–45,000, PhD 30,000–50,000 RMB a year</b> · dormitory Chengguan 900 RMB a month · Yuzhong 3,000 / 1,800 RMB a semester · insurance 500 / 1,000 RMB · CSC Type B (10730)"),
 dict(slug="cumt-grad-2027", cafe=191, date="2027-06-30",
      ko_rot="중국광업대 2027-2028 대학원", zh_rot="中国矿业大学 2027-2028 研究生", en_rot="CUMT 2027–2028 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="중국광업대 2027-2028 국제학생 석·박사(2026-12-01~2027-06-30·08-30~09-01 등록·석 3년·박 4년·영어 수업 석 14·박 10개 전공(석은 13개 명칭 열거)·중문 HSK 4급 210 이상·영어 IELTS 6.0·TOEFL 85·Duolingo 110·석 35세·박 40세 이하·서류(추천서 2통·지도교수 수락서 필수·체검·무범죄 6개월)·지원비 400위안(60달러·불환)·학비 석 문 15,400·이 16,200·박 17,000위안/년·기숙 2,000~8,000·보험 890·690·CSC A·B 기관코드 10290·교내 장학금 A(학비·기숙·월 1,000)·B(학비·기숙)·1909년·교육부 직속·211·쌍일류·쉬저우·QS 중국 41위)",
      zh="中国矿业大学 2027-2028 学年国际学生硕士·博士（2026-12-01~2027-06-30·08-30~09-01 报到·硕 3 年·博 4 年·英文授课硕士 14·博士 10 个专业（硕士原文列 13 个名称）·中文 HSK 4 级 210 以上·英文 IELTS 6.0·TOEFL 85·Duolingo 110·硕士 35·博士 40 岁以下·材料（推荐信 2 封·导师接收函必交·体检·无犯罪记录 6 个月）·申请费 400 元（60 美元·不退）·学费 硕士 文 15,400·理 16,200·博士 17,000 元/年·宿舍 2,000~8,000·保险 890·690·CSC A·B 机构代码 10290·校内奖学金 A（学费·住宿·月 1,000）·B（学费·住宿）·1909 年·教育部直属·211·双一流·徐州·QS 中国 41 位）",
      en="China University of Mining and Technology 2027–2028 international master's and PhD (1 December 2026 – 30 June 2027 · registration 30 August – 1 September · master's 3 years, PhD 4 years · 14 English-taught master's and 10 PhD majors (the post lists 13 names for the master's) · Chinese HSK Level 4 210 or above · English IELTS 6.0, TOEFL 85, Duolingo 110 · master's under 35, PhD under 40 · documents (2 recommendation letters · supervisor acceptance letter required · medical and non-criminal records 6 months) · application fee 400 RMB (60 USD, non-refundable) · tuition master's humanities 15,400, science 16,200; PhD 17,000 RMB a year · dormitory 2,000–8,000 · insurance 890 / 690 · CSC A and B institution code 10290 · campus scholarship A (tuition, accommodation, 1,000 a month) and B (tuition, accommodation) · 1909 · directly under the Ministry of Education · 211 · Double First-Class · Xuzhou · QS China 41st)",
      ko_note="<b>2027-06-30 마감</b>·08-30~09-01 등록·석 3년·박 4년 · 석 35세·박 40세 이하·<b>HSK 4급 210 / IELTS 6.0·TOEFL 85·Duolingo 110</b>·<b>지도교수 수락서 필수</b>·硕·博 CSCA 없음 · 서류(추천서 2통·체검·무범죄 6개월) · 지원비 400위안(60달러·불환)·학비 <b>석 15,400·16,200·박 17,000위안/년</b>·기숙 2,000~8,000·보험 890·690위안 · CSC B(10290)·교내 A(학비·기숙·월 1,000)·B(학비·기숙)",
      zh_note="<b>2027-06-30 截止</b>·08-30~09-01 报到·硕 3 年·博 4 年 · 硕士 35·博士 40 岁以下·<b>HSK 4 级 210 / IELTS 6.0·TOEFL 85·Duolingo 110</b>·<b>导师接收函必交</b>·硕·博不考 CSCA · 材料（推荐信 2 封·体检·无犯罪记录 6 个月） · 申请费 400 元（60 美元·不退）·学费 <b>硕士 15,400·16,200·博士 17,000 元/年</b>·宿舍 2,000~8,000·保险 890·690 元 · CSC B（10290）·校内 A（学费·住宿·月 1,000）·B（学费·住宿）",
      en_note="<b>Deadline 30 June 2027</b> · registration 30 August – 1 September · master's 3 years, PhD 4 years · master's under 35, PhD under 40 · <b>HSK Level 4 210 / IELTS 6.0, TOEFL 85, Duolingo 110</b> · <b>supervisor acceptance letter required</b> · no CSCA for master's and PhD · documents (2 recommendation letters · medical and non-criminal records 6 months) · application fee 400 RMB (60 USD, non-refundable) · tuition <b>master's 15,400 / 16,200, PhD 17,000 RMB a year</b> · dormitory 2,000–8,000 · insurance 890 / 690 RMB · CSC Type B (10290) · campus A (tuition, accommodation, 1,000 a month) · B (tuition, accommodation)"),
 dict(slug="nmu-grad-2027", cafe=192, date="2027-07-31",
      ko_rot="남경의과대 2027 대학원", zh_rot="南京医科大学 2027 研究生", en_rot="Nanjing Medical University 2027 Graduate",
      ko_date="2027년 7월 31일", zh_date="2027年7月31日", en_date="31 July 2027",
      ko="남경의과대 2027 국제학생 석·박사(2026-12-25~2027-07-31·CSC B 2026-12-25~2027-02-28·석 3년(MPH 2년)·박 4년(3년 조기 졸업 가능)·석 35세 이하·학부 CGPA 2.5/4.0·박 40세 이하·석·박 CGPA 3.0/4.0·영어 IELTS 6.0(각 5.0)·TOEFL 85(각 15)·석 전문형(MPH 제외) HSK 4급 이상·지도교수 수락 의향서(校表)·서류 8종(여권 1년·공증 학위·성적표·영문 연구계획 1,000단어·영문 추천서 2통·무범죄·사진 JPG 100~500KB)·예치금 MPH 5,000·석 18,000·박 5,000위안 불환·등록비 500·학비 석 35,000·박 38,000위안/년·기숙 1인 12,000·2인 6,000~8,000·3인 6,800·4인 6,000위안/년·CSC(석 월 3,000·박 월 3,500)·장쑤성(박 90,000)·남경시(석 20,000)·교내(석 전액 10%·반액 90%·박 전액 100%)·1934년·쌍일류·ESI 1% 14개)",
      zh="南京医科大学 2027 学年国际学生硕士·博士（2026-12-25~2027-07-31·CSC B 类 2026-12-25~2027-02-28·硕 3 年（MPH 2 年）·博 4 年（可 3 年提前毕业）·硕士 35 岁以下·本科 CGPA 2.5/4.0·博士 40 岁以下·硕士 CGPA 3.0/4.0·英语 IELTS 6.0（各项 5.0）·TOEFL 85（各项 15）·硕士专业型（MPH 除外）HSK 4 级以上·导师接收意向书（校表）·材料 8 项（护照 1 年·公证学位·成绩单·英文研究计划 1,000 单词·英文推荐信 2 封·无犯罪记录·照片 JPG 100~500KB）·预存款 MPH 5,000·硕士 18,000·博士 5,000 元不退·注册费 500·学费 硕士 35,000·博士 38,000 元/年·宿舍 1 人 12,000·2 人 6,000~8,000·3 人 6,800·4 人 6,000 元/年·CSC（硕士月 3,000·博士月 3,500）·江苏省（博士 90,000）·南京市（硕士 20,000）·校内（硕士全额 10%·半额 90%·博士全额 100%）·1934 年·双一流·ESI 前 1% 14 个）",
      en="Nanjing Medical University 2027 international master's and PhD (25 December 2026 – 31 July 2027 · CSC Type B 25 December 2026 – 28 February 2027 · master's 3 years (MPH 2) · PhD 4 years (early 3-year graduation possible) · master's under 35, bachelor's CGPA 2.5/4.0 · PhD under 40, master's CGPA 3.0/4.0 · English IELTS 6.0 (each 5.0), TOEFL 85 (each 15) · professional master's (except MPH) HSK Level 4 or above · supervisor acceptance intent letter (university form) · 8 documents (passport 1+ year · notarised degree · transcripts · English research plan 1,000 words · 2 English recommendation letters · non-criminal record · photo JPG 100–500KB) · deposit MPH 5,000, master's 18,000, PhD 5,000 RMB non-refundable · registration fee 500 · tuition master's 35,000, PhD 38,000 RMB a year · dormitory single 12,000, double 6,000–8,000, triple 6,800, quadruple 6,000 RMB a year · CSC (master's 3,000, PhD 3,500 a month) · Jiangsu provincial (PhD 90,000) · Nanjing municipal (master's 20,000) · campus (master's full 10%, half 90%; PhD full 100%) · 1934 · Double First-Class · 14 ESI top 1%)",
      ko_note="<b>2027-07-31 마감</b>(CSC B 02-28)·석 3년(MPH 2년)·박 4년·9월 입학·<b>예치금 MPH 5,000·석 18,000·박 5,000위안 불환</b> · 석 35세·박 40세 이하·CGPA 2.5/3.0·<b>IELTS 6.0·TOEFL 85</b>·석 전문형(MPH 제외) HSK 4급 · 지도교수 수락 의향서·서류 8종(연구계획 1,000단어·영문 추천서 2통) · 등록비 500·학비 <b>석 35,000·박 38,000위안/년</b>·기숙 6,000~12,000위안/년 · CSC(석 3,000·박 3,500/월)·장쑤성(박 90,000)·남경시(석 20,000)·교내 장학금",
      zh_note="<b>2027-07-31 截止</b>（CSC B 02-28）·硕 3 年（MPH 2 年）·博 4 年·9 月入学·<b>预存款 MPH 5,000·硕士 18,000·博士 5,000 元不退</b> · 硕士 35·博士 40 岁以下·CGPA 2.5/3.0·<b>IELTS 6.0·TOEFL 85</b>·硕士专业型（MPH 除外）HSK 4 级 · 导师接收意向书·材料 8 项（研究计划 1,000 单词·英文推荐信 2 封） · 注册费 500·学费 <b>硕士 35,000·博士 38,000 元/年</b>·宿舍 6,000~12,000 元/年 · CSC（硕 3,000·博 3,500/月）·江苏省（博士 90,000）·南京市（硕士 20,000）·校内奖学金",
      en_note="<b>Deadline 31 July 2027</b> (CSC B 28 February) · master's 3 years (MPH 2), PhD 4 years · entry September · <b>deposit MPH 5,000, master's 18,000, PhD 5,000 RMB non-refundable</b> · master's 35, PhD 40 or under · CGPA 2.5/3.0 · <b>IELTS 6.0, TOEFL 85</b> · professional master's (except MPH) HSK Level 4 · supervisor acceptance intent letter · 8 documents (research plan 1,000 words · 2 English recommendation letters) · registration fee 500 · tuition <b>master's 35,000, PhD 38,000 RMB a year</b> · dormitory 6,000–12,000 RMB a year · CSC (master's 3,000, PhD 3,500 a month) · Jiangsu provincial (PhD 90,000) · Nanjing municipal (master's 20,000) · campus scholarship"),
 dict(slug="nuaa-grad-2027", cafe=193, date="2027-05-30",
      ko_rot="남경항공항천대 2027 대학원", zh_rot="南京航空航天大学 2027 研究生", en_rot="NUAA 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="남경항공항천대 2027 국제학생 석·박사(전공 전부 영어 수업·2026-11-01~2027-05-30·CSC 고수평 B 2026-11-01~2027-02-25·석 2.5년·박 4년·15개 학원·연구소 석 35·박 26개 전공·2027-01-01 기준 석 35세·박 40세 미만·IELTS 6.0·TOEFL 70·CSC GPA 3.0/4.0·서류 9종(여권·체검표 6개월+혈액검사·공증 학위·성적표·추천서·무범죄·영어 증명·지도교수 수락서 필수·Study Plan)·등록비 400위안 불환·학비 경영·관리 석 30,000·박 34,000·공학·이공계 석 33,600·박 37,800위안/년·기숙 2인실 4,000·7,000·거류허가 400·보험 600~800·CSC(학비·숙소 100%·석 월 3,000·박 월 3,500)·기관코드 10287·NUAA 플라이하이·어카데믹 장학금·1952년·공업정보화부·211·쌍일류·항공우주",
      zh="南京航空航天大学 2027 学年国际学生硕士·博士（全英文授课·2026-11-01~2027-05-30·CSC 高水平 B 类 2026-11-01~2027-02-25·硕 2.5 年·博 4 年·15 个学院·研究所 硕士 35·博士 26 个专业·2027-01-01 基准 硕士未满 35·博士未满 40·IELTS 6.0·TOEFL 70·CSC GPA 3.0/4.0·材料 9 项（护照·体检表 6 个月+血液检查·公证学位·成绩单·推荐信·无犯罪记录·英语证明·导师接收函必交·Study Plan）·注册费 400 元不退·学费 经营·管理 硕士 30,000·博士 34,000·工学·理工 硕士 33,600·博士 37,800 元/年·宿舍 2 人间 4,000·7,000·居留许可 400·保险 600~800·CSC（学费·宿舍 100%·硕士月 3,000·博士月 3,500）·机构代码 10287·NUAA 飞海·学业奖学金·1952 年·工业和信息化部·211·双一流·航空航天）",
      en="Nanjing University of Aeronautics and Astronautics 2027 international master's and PhD (all taught in English · 1 November 2026 – 30 May 2027 · CSC High-Level Type B 1 November 2026 – 25 February 2027 · master's 2.5 years, PhD 4 years · 15 schools and institutes, 35 master's and 26 PhD majors · as of 1 January 2027 master's under 35, PhD under 40 · IELTS 6.0, TOEFL 70 · CSC GPA 3.0/4.0 · 9 documents (passport · medical form 6 months + blood test · notarised degree · transcripts · recommendation letter · non-criminal record · English proof · supervisor acceptance letter required · study plan) · registration fee 400 RMB non-refundable · tuition business and management master's 30,000, PhD 34,000; engineering and science master's 33,600, PhD 37,800 RMB a year · dormitory double 4,000 / 7,000 · residence permit 400 · insurance 600–800 · CSC (100% tuition and accommodation · master's 3,000, PhD 3,500 a month) · institution code 10287 · NUAA Fly High and Academic scholarships · 1952 · Ministry of Industry and Information Technology · 211 · Double First-Class · aerospace)",
      ko_note="<b>2027-05-30 마감</b>(CSC B 02-25)·전공 전부 영어 수업·석 2.5년·박 4년·석 35·박 26개 전공·9월 등록 · 석 35세·박 40세 미만·<b>IELTS 6.0·TOEFL 70</b>·CSC GPA 3.0/4.0·<b>지도교수 수락서 필수</b> · 서류 9종(체검표 6개월+혈액검사·추천서·Study Plan) · 등록비 400위안(불환)·학비 <b>경영·관리 석 30,000·박 34,000 / 공학·이공계 석 33,600·박 37,800위안/년</b>·기숙 2인실 4,000·7,000·보험 600~800위안 · CSC(석 월 3,000·박 월 3,500·10287)·NUAA 플라이하이·어카데믹",
      zh_note="<b>2027-05-30 截止</b>（CSC B 02-25）·全英文授课·硕 2.5 年·博 4 年·硕士 35·博士 26 个专业·9 月注册 · 硕士 35·博士 40 岁以下·<b>IELTS 6.0·TOEFL 70</b>·CSC GPA 3.0/4.0·<b>导师接收函必交</b> · 材料 9 项（体检表 6 个月+血液检查·推荐信·Study Plan） · 注册费 400 元（不退）·学费 <b>经营·管理 硕士 30,000·博士 34,000 / 工学·理工 硕士 33,600·博士 37,800 元/年</b>·宿舍 2 人间 4,000·7,000·保险 600~800 元 · CSC（硕士月 3,000·博士月 3,500·10287）·NUAA 飞海·学业",
      en_note="<b>Deadline 30 May 2027</b> (CSC B 25 February) · all taught in English · master's 2.5 years, PhD 4 years · 35 master's and 26 PhD majors · registration September · master's 35, PhD 40 or under · <b>IELTS 6.0, TOEFL 70</b> · CSC GPA 3.0/4.0 · <b>supervisor acceptance letter required</b> · 9 documents (medical form 6 months + blood test · recommendation letter · study plan) · registration fee 400 RMB (non-refundable) · tuition <b>business and management master's 30,000, PhD 34,000 / engineering and science master's 33,600, PhD 37,800 RMB a year</b> · dormitory double 4,000 / 7,000 · insurance 600–800 RMB · CSC (master's 3,000, PhD 3,500 a month, 10287) · NUAA Fly High and Academic"),
 dict(slug="cupb-grad-2027", cafe=194, date="2027-05-30",
      ko_rot="중국석유대(베이징) 2027 대학원", zh_rot="中国石油大学（北京） 2027 研究生", en_rot="China University of Petroleum (Beijing) 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="중국석유대(베이징) 2027 국제학생 석·박사(2026-10-25~2027-05-30·CSC B 11414 동기·CSC A 12월~3월·석 2~3년·박 4년·석 중문 18·영문 5개 전공·박 중문 15·영문 5개 전공·2027년 9월 입학·석 35세·박 40세 이하·성적 70% 또는 GPA 3.0/5.0·HSK 5급 180(2년)·영어 IELTS 6.5·TOEFL iBT 80·PTE 65(Duolingo 불인정)·서류 12종(추천서 2통·지도교수 수락서·연구계획 1,000자·체검 2026-10-15 이후+X선·자금 53,000/55,000/60,000위안)·등록비 400위안(70달러) 불환·학비 석 29,000·31,000·박 36,000위안/년·기숙 월 800~1,500·보험 800위안/년 필수·CSC B(11414·CSC+학교 두 곳)·학교 장학금·1953년·교육부 직속·211·쌍일류·베이징 창핑·ESI 1‰ 4개 분야)",
      zh="中国石油大学（北京） 2027 学年国际学生硕士·博士（2026-10-25~2027-05-30·CSC B 类 11414 同期·CSC A 类 12 月~3 月·硕 2~3 年·博 4 年·硕士 中文 18·英文 5 个专业·博士 中文 15·英文 5 个专业·2027 年 9 月入学·硕士 35·博士 40 岁以下·成绩 70% 或 GPA 3.0/5.0·HSK 5 级 180（2 年）·英文 IELTS 6.5·TOEFL iBT 80·PTE 65（不认 Duolingo）·材料 12 项（推荐信 2 封·导师接收函·研究计划 1,000 字·体检 2026-10-15 以后+X 线·资金 53,000/55,000/60,000 元）·注册费 400 元（70 美元）不退·学费 硕士 29,000·31,000·博士 36,000 元/年·宿舍 月 800~1,500·保险 800 元/年 必交·CSC B（11414·CSC+学校两处）·学校奖学金·1953 年·教育部直属·211·双一流·北京昌平·ESI 前 1‰ 4 个领域）",
      en="China University of Petroleum (Beijing) 2027 international master's and PhD (25 October 2026 – 30 May 2027 · CSC Type B 11414 same period · CSC Type A December–March · master's 2–3 years, PhD 4 years · master's 18 Chinese-taught and 5 English-taught majors · PhD 15 Chinese-taught and 5 English-taught majors · entry September 2027 · master's under 35, PhD under 40 · average 70% or GPA 3.0/5.0 · HSK Level 5 180 (2 years) · English IELTS 6.5, TOEFL iBT 80, PTE 65 (Duolingo not accepted) · 12 documents (2 recommendation letters · supervisor acceptance letter · research plan 1,000 characters · medical form after 15 October 2026 + X-ray · financial proof 53,000/55,000/60,000 RMB) · registration fee 400 RMB (70 USD) non-refundable · tuition master's 29,000/31,000, PhD 36,000 RMB a year · dormitory 800–1,500 RMB a month · insurance 800 RMB a year mandatory · CSC Type B (11414, both CSC and university systems) · university scholarship · 1953 · directly under the Ministry of Education · 211 · Double First-Class · Changping, Beijing · 4 ESI top 1‰ fields)",
      ko_note="<b>2027-05-30 마감</b>(CSC B 11414 동기·CSC A 12~3월)·석 2~3년·박 4년·9월 입학 · 석 35세·박 40세 이하·성적 70%/GPA 3.0·<b>HSK 5급 180 / IELTS 6.5·TOEFL 80·PTE 65</b>(Duolingo 불인정) · 서류 12종(추천서 2통·지도교수 수락서·연구계획 1,000자·체검 2026-10-15 이후·자금 53,000~60,000위안) · 등록비 400위안(불환)·학비 <b>석 29,000·31,000·박 36,000위안/년</b>·기숙 월 800~1,500·보험 800위안/년 · CSC B(11414·두 곳 제출)·학교 장학금",
      zh_note="<b>2027-05-30 截止</b>（CSC B 11414 同期·CSC A 12~3 月）·硕 2~3 年·博 4 年·9 月入学 · 硕士 35·博士 40 岁以下·成绩 70%/GPA 3.0·<b>HSK 5 级 180 / IELTS 6.5·TOEFL 80·PTE 65</b>（不认 Duolingo） · 材料 12 项（推荐信 2 封·导师接收函·研究计划 1,000 字·体检 2026-10-15 以后·资金 53,000~60,000 元） · 注册费 400 元（不退）·学费 <b>硕士 29,000·31,000·博士 36,000 元/年</b>·宿舍 月 800~1,500·保险 800 元/年 · CSC B（11414·两处提交）·学校奖学金",
      en_note="<b>Deadline 30 May 2027</b> (CSC B 11414 same period · CSC A December–March) · master's 2–3 years, PhD 4 years · entry September · master's 35, PhD 40 or under · average 70%/GPA 3.0 · <b>HSK Level 5 180 / IELTS 6.5, TOEFL 80, PTE 65</b> (Duolingo not accepted) · 12 documents (2 recommendation letters · supervisor acceptance letter · research plan 1,000 characters · medical form after 15 October 2026 · financial proof 53,000–60,000 RMB) · registration fee 400 RMB (non-refundable) · tuition <b>master's 29,000/31,000, PhD 36,000 RMB a year</b> · dormitory 800–1,500 RMB a month · insurance 800 RMB a year · CSC Type B (11414, both systems) · university scholarship"),
 dict(slug="cug-grad-2027", cafe=195, date="2027-06-01",
      ko_rot="중국지질대(무한) 2027 대학원", zh_rot="中国地质大学（武汉） 2027 研究生", en_rot="China University of Geosciences (Wuhan) 2027 Graduate",
      ko_date="2027년 6월 1일", zh_date="2027年6月1日", en_date="1 June 2027",
      ko="중국지질대(무한) 2027 국제학생 석·박사(CSC 고수평 2026-10-25~2027-02-15·자비·학교 장학금 2027-01-01~06-01·석 3년·박 4년 전일제·2027년 9월 입학·석 35세·박 40세 미만·중문 HSK 4급 이상(2년)·영어 TOEFL iBT 80·IELTS 6.0·서류 13종(공증 학력·성적표·연구계획 1,000자·추천서 2통·체검 6개월·여권 2027-09 이후·무범죄 6개월·경제보증·우수 국제학생 지도교수 추천 의향서)·1인 1건·학비 석 이공 28,000·문 25,000·박 35,000위안/년·CSC 고수평(10491·석 월 3,000·연차 평가)·국별 쌍방·총장 장학금·1952년 베이징지질학원·교육부 직속·211·985 우세학과·쌍일류·지질학·지질자원 전국 1위·US News 세계 지구과학 1위·우한)",
      zh="中国地质大学（武汉） 2027 学年国际学生硕士·博士（CSC 高水平 2026-10-25~2027-02-15·自费·学校奖学金 2027-01-01~06-01·硕 3 年·博 4 年全日制·2027 年 9 月入学·硕士 35·博士 40 岁以下·中文 HSK 4 级以上（2 年）·英文 TOEFL iBT 80·IELTS 6.0·材料 13 项（公证学历·成绩单·研究计划 1,000 字·推荐信 2 封·体检 6 个月·护照 2027-09 以后·无犯罪记录 6 个月·经济担保·优秀国际学生导师推荐意向表）·每人 1 件·学费 硕士 理工 28,000·文 25,000·博士 35,000 元/年·CSC 高水平（10491·硕士月 3,000·年度评审）·国别双边·校长奖学金·1952 年北京地质学院·教育部直属·211·985 优势学科·双一流·地质学·地质资源全国第 1·US News 世界地球科学第 1·武汉）",
      en="China University of Geosciences (Wuhan) 2027 international master's and PhD (CSC High-Level 25 October 2026 – 15 February 2027 · self-funded and university scholarship 1 January – 1 June 2027 · master's 3 years, PhD 4 years full-time · entry September 2027 · master's under 35, PhD under 40 · Chinese HSK Level 4 or above (2 years) · English TOEFL iBT 80, IELTS 6.0 · 13 documents (notarised education · transcripts · research plan 1,000 characters · 2 recommendation letters · medical form 6 months · passport valid after September 2027 · non-criminal record 6 months · financial guarantee · outstanding international student supervisor recommendation form) · one application per person · tuition master's science and engineering 28,000, humanities 25,000; PhD 35,000 RMB a year · CSC High-Level (10491, master's 3,000 a month, annual review) · bilateral · President's Scholarship · 1952 Beijing Institute of Geology · directly under the Ministry of Education · 211 · 985 advantage disciplines · Double First-Class · geology and geological resources 1st nationwide · US News world geosciences 1st · Wuhan)",
      ko_note="<b>자비 2027-01-01~06-01</b>(CSC 고수평 2026-10-25~2027-02-15)·석 3년·박 4년·9월 입학·1인 1건 · 석 35세·박 40세 미만·<b>HSK 4급 이상 / TOEFL iBT 80·IELTS 6.0</b> · 서류 13종(연구계획 1,000자·추천서 2통·체검 6개월·무범죄 6개월·경제보증·지도교수 추천 의향서) · 학비 <b>석 이공 28,000·문 25,000·박 35,000위안/년</b> · CSC 고수평(10491·석 월 3,000)·국별 쌍방·총장 장학금",
      zh_note="<b>自费 2027-01-01~06-01</b>（CSC 高水平 2026-10-25~2027-02-15）·硕 3 年·博 4 年·9 月入学·每人 1 件 · 硕士 35·博士 40 岁以下·<b>HSK 4 级以上 / TOEFL iBT 80·IELTS 6.0</b> · 材料 13 项（研究计划 1,000 字·推荐信 2 封·体检 6 个月·无犯罪记录 6 个月·经济担保·导师推荐意向表） · 学费 <b>硕士 理工 28,000·文 25,000·博士 35,000 元/年</b> · CSC 高水平（10491·硕士月 3,000）·国别双边·校长奖学金",
      en_note="<b>Self-funded 1 January – 1 June 2027</b> (CSC High-Level 25 October 2026 – 15 February 2027) · master's 3 years, PhD 4 years · entry September · one application per person · master's 35, PhD 40 or under · <b>HSK Level 4 or above / TOEFL iBT 80, IELTS 6.0</b> · 13 documents (research plan 1,000 characters · 2 recommendation letters · medical and non-criminal records 6 months · financial guarantee · supervisor recommendation form) · tuition <b>master's science and engineering 28,000, humanities 25,000; PhD 35,000 RMB a year</b> · CSC High-Level (10491, master's 3,000 a month) · bilateral · President's Scholarship"),
]

SHORT = {
    'fzu-grad-2027': ('푸저우대 대학원', '福州大学 研究生', 'Fuzhou University Graduate'),
    'xtu-grad-2027': ('샹탄대 대학원', '湘潭大学 研究生', 'Xiangtan University Graduate'),
    'njust-grad-2027': ('남경이공대 대학원', '南京理工大学 研究生', 'NJUST Graduate'),
    'zjnu-grad-2027': ('절강사범대 대학원', '浙江师范大学 研究生', 'Zhejiang Normal University Graduate'),
    'neu-grad-2027': ('동북대 대학원', '东北大学 研究生', 'Northeastern University Graduate'),
    'zstu-grad-2027': ('절강이공대 대학원', '浙江理工大学 研究生', 'Zhejiang Sci-Tech University Graduate'),
    'fjnu-grad-2027': ('복건사범대 대학원', '福建师范大学 研究生', 'Fujian Normal University Graduate'),
    'xmu-phd-2027': ('하문대 박사', '厦门大学 博士', 'Xiamen University PhD'),
    'lzu-grad-2027': ('란주대 대학원', '兰州大学 研究生', 'Lanzhou University Graduate'),
    'cumt-grad-2027': ('중국광업대 대학원', '中国矿业大学 研究生', 'CUMT Graduate'),
    'nmu-grad-2027': ('남경의과대 대학원', '南京医科大学 研究生', 'Nanjing Medical University Graduate'),
    'nuaa-grad-2027': ('남경항공항천대 대학원', '南京航空航天大学 研究生', 'NUAA Graduate'),
    'cupb-grad-2027': ('중국석유대(베이징) 대학원', '中国石油大学（北京） 研究生', 'CUP Beijing Graduate'),
    'cug-grad-2027': ('중국지질대(무한) 대학원', '中国地质大学（武汉） 研究生', 'CUG Wuhan Graduate'),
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
    print('ko eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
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
    if todo:
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    rows = []
    add_n = 0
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
    if todo:
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    rows = []
    add_n = 0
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
        d['version'] = '2026-12-28a'
        d['updated'] = '2026-12-28 09:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
