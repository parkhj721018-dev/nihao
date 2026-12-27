# -*- coding: utf-8 -*-
"""2026-12-27 09:00 동기화 — 3개 언어 첫 화면에 신규 17곳(카페 V6Iw/150~166) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
마감일이 카페 글에 없는 3곳(151 광동약과대·161 강서사범대·164 저장과학기술대 학부)은
rot·마감 배너에서 빼고 표 행은 ‘마감일 미정’으로 넣는다.
"""
import os, json
from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="shmtu-intl-2027", cafe=150, date="2027-02-01",
      ko_rot="상하이해사대 2027 학부·석·박사", zh_rot="上海海事大学 2027 本科·硕博", en_rot="Shanghai Maritime University 2027 Bachelor's, Master's and PhD",
      ko_date="2027년 2월 1일", zh_date="2027年2月1日", en_date="1 February 2027",
      ko="상하이해사대 2027 외국인 유학생 학부·석사·박사(CSC 석·박사 2027-02-01 마감·상하이시 정부장학금 SGS 2027-04-30·자비 2027-05-30·2026-12-01 접수 시작·2027년 9월 입학·학부 4년 20,000위안·석사 3년 23,000위안·박사 3년 29,000위안·신청비 400위안 불환·학부 18~25세·석사 35세 이하·박사 40세 이하·HSK 5급/IELTS 6.0·TOEFL 80·학부 CSCA 필수·자기소개 영상 5분·학습계획 800자~1,500단어·추천서 2통·SIL 우선 검토·상하이 린강·항운·물류·해양 특화)",
      zh="上海海事大学 2027 年外国留学生本科·硕士·博士（CSC 硕士·博士 2027-02-01 截止·上海市政府奖学金 SGS 2027-04-30·自费 2027-05-30·2026-12-01 起申请·2027 年 9 月入学·本科 4 年 20,000 元·硕士 3 年 23,000 元·博士 3 年 29,000 元·报名费 400 元不退·本科 18~25 周岁·硕士 35 周岁以下·博士 40 周岁以下·HSK 5 级/IELTS 6.0·TOEFL 80·本科须 CSCA·自我介绍视频 5 分钟·学习计划 800 字~1,500 词·推荐书 2 封·SIL 优先审核·上海临港·航运·物流·海洋特色）",
      en="Shanghai Maritime University 2027 international bachelor's, master's and PhD (CSC master's and PhD close 1 February 2027 · Shanghai Government Scholarship SGS 30 April · self-funded 30 May · applications from 1 December 2026 · entry September 2027 · bachelor's 4 years 20,000 RMB, master's 3 years 23,000 RMB, PhD 3 years 29,000 RMB · application fee 400 RMB non-refundable · bachelor's aged 18–25, master's 35 or under, PhD 40 or under · HSK Level 5 / IELTS 6.0, TOEFL 80 · CSCA for bachelor's · self-introduction video 5 minutes · study plan 800 characters–1,500 words · two recommendation letters · SIL priority review · Lin'gang, Shanghai · shipping, logistics, maritime)",
      ko_note="<b>CSC 석·박사 2027-02-01 截止</b>·상하이시 SGS 04-30·자비 05-30 · 2027년 9월 입학·<b>학부 4년 20,000·석사 3년 23,000·박사 3년 29,000위안</b>·신청비 400위안 불환 · 학부 18~25세·석사 35세 이하·박사 40세 이하 · <b>HSK 5급/IELTS 6.0·TOEFL 80</b>·학부 CSCA 필수 · 소개 영상 5분·추천서 2통·SIL 우선 검토",
      zh_note="<b>CSC 硕博 2027-02-01 截止</b>·上海 SGS 04-30·自费 05-30 · 2027 年 9 月入学·<b>本科 4 年 20,000·硕士 3 年 23,000·博士 3 年 29,000 元</b>·报名费 400 元不退 · 本科 18~25 周岁·硕士 35 周岁以下·博士 40 周岁以下 · <b>HSK 5 级/IELTS 6.0·TOEFL 80</b>·本科须 CSCA · 介绍视频 5 分钟·推荐书 2 封·SIL 优先审核",
      en_note="<b>CSC master's and PhD close 1 February 2027</b> · Shanghai SGS 30 April · self-funded 30 May · entry September 2027 · <b>bachelor's 4 years 20,000, master's 3 years 23,000, PhD 3 years 29,000 RMB</b> · application fee 400 RMB non-refundable · bachelor's aged 18–25, master's 35 or under, PhD 40 or under · <b>HSK Level 5 / IELTS 6.0, TOEFL 80</b> · CSCA for bachelor's · video 5 minutes, two recommendation letters, SIL priority"),
 dict(slug="gmu-undergrad-2027", cafe=152, date="2027-02-15",
      ko_rot="귀주의과대 2027 학부·어학", zh_rot="贵州医科大学 2027 本科·语言", en_rot="Guizhou Medical University 2027 Bachelor's and Language",
      ko_date="2027년 2월 15일", zh_date="2027年2月15日", en_date="15 February 2027",
      ko="귀주의과대 2027 국제학생 학부·어학 과정(봄 입학 2027-02-15 마감·가을 입학 2027-09-30 마감·임상의학 1+5년 첫해 15,000·2년 차부터 25,000위안·약학 4년 15,000위안·중국어 어학 0.5~1년 4,000·12,000위안·18~25세·고졸·고교 종합 70%·생물·화학·수학 75%·면접 60%·IELTS 6.5/TOEFL iBT 80·예비 과정 뒤 HSK 4급·기숙사 2인실 4,000위안·중국정부장학금 ASEAN 10660·총장 장학금)",
      zh="贵州医科大学 2027 年国际学生本科·语言课程（春季入学 2027-02-15 截止·秋季入学 2027-09-30 截止·临床医学 1+5 年首年 15,000·第 2 年起 25,000 元·药学 4 年 15,000 元·中文语言 0.5~1 年 4,000·12,000 元·18~25 周岁·高中毕业·高中综合 70%·生物·化学·数学 75%·面试 60%·IELTS 6.5/TOEFL iBT 80·预科后须 HSK 4 级·宿舍 2 人间 4,000 元·中国政府奖学金 ASEAN 10660·校长奖学金）",
      en="Guizhou Medical University 2027 international bachelor's and language programmes (spring intake closes 15 February 2027 · autumn 30 September · Clinical Medicine 1+5 years, 15,000 first year and 25,000 RMB from year two · Pharmacy 4 years 15,000 RMB · Chinese language 0.5–1 year 4,000/12,000 RMB · aged 18–25 · senior high school · average 70%, biology, chemistry and mathematics 75% · interview 60% · IELTS 6.5 / TOEFL iBT 80 · HSK Level 4 after the foundation year · double room 4,000 RMB · CGS ASEAN 10660 · president's scholarship)",
      ko_note="<b>봄 입학 2027-02-15 截止</b>·가을 09-30 · <b>임상의학 1+5년</b>(첫해 15,000·2년 차부터 25,000위안)·약학 4년 15,000위안·언어 0.5~1년 · <b>18~25세</b>·고교 종합 70%·생물·화학·수학 75%·면접 60% · <b>IELTS 6.5/TOEFL 80</b>·예비 뒤 HSK 4급 · 학비·기숙사·장학금",
      zh_note="<b>春季入学 2027-02-15 截止</b>·秋季 09-30 · <b>临床医学 1+5 年</b>（首年 15,000·第 2 年起 25,000 元）·药学 4 年 15,000 元·语言 0.5~1 年 · <b>18~25 周岁</b>·综合 70%·生物·化学·数学 75%·面试 60% · <b>IELTS 6.5/TOEFL 80</b>·预科后 HSK 4 级 · 学费·宿舍·奖学金",
      en_note="<b>Spring intake closes 15 February 2027</b> · autumn 30 September · <b>Clinical Medicine 1+5 years</b> (15,000 first year, 25,000 RMB from year two), Pharmacy 4 years 15,000 RMB, language 0.5–1 year · <b>aged 18–25</b>, average 70%, biology, chemistry and mathematics 75%, interview 60% · <b>IELTS 6.5 / TOEFL 80</b>, HSK Level 4 after the foundation year · tuition, dormitory, scholarships"),
 dict(slug="zjut-grad-2027", cafe=153, date="2027-05-30",
      ko_rot="저장공업대 2027 석·박사", zh_rot="浙江工业大学 2027 硕博", en_rot="Zhejiang University of Technology 2027 Master's and PhD",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="저장공업대 2027 국제학생 연구생(석·박사·2027-05-30 마감·30 영업일 내 결과·석사 3년·박사 4년·석사 16개 학원·박사 10개 학원·영문 석사 11·박사 6개 전공·중문 HSK 5급 180·영문 석사 IELTS 6.0/TOEFL 75·영문 박사 IELTS 6.5/TOEFL 85·학비 중문 석 22,600·영문 석 24,800·중문 박 25,000·영문 박 27,800위안·신청비 400위안 불환·보험 1,000위안·14종 서류·추천서 2통·지도교수 수락서 일부 필수·중국정부장학금 10337·신입생 장학금)",
      zh="浙江工业大学 2027 年国际学生研究生（硕士·博士·2027-05-30 截止·30 个工作日内出结果·硕士 3 年·博士 4 年·硕士 16 个学院·博士 10 个学院·英文授课硕士 11 个·博士 6 个专业·中文 HSK 5 级 180·英文硕士 IELTS 6.0/TOEFL 75·英文博士 IELTS 6.5/TOEFL 85·学费中文硕士 22,600·英文硕士 24,800·中文博士 25,000·英文博士 27,800 元·报名费 400 元不退·保险 1,000 元·14 项材料·推荐书 2 封·部分专业须导师接收表·中国政府奖学金 10337·新生奖学金）",
      en="Zhejiang University of Technology 2027 international graduate programmes, master's and PhD (deadline 30 May 2027 · results in 30 working days · master's 3 years, PhD 4 years · master's in 16 colleges, PhD in 10 · 11 English-taught master's and 6 PhD majors · Chinese HSK Level 5 with 180 · English master's IELTS 6.0 / TOEFL 75 · English PhD IELTS 6.5 / TOEFL 85 · tuition Chinese master's 22,600, English master's 24,800, Chinese PhD 25,000, English PhD 27,800 RMB · application fee 400 RMB non-refundable · insurance 1,000 RMB · 14 documents · two recommendation letters · supervisor form for some majors · CGS agency 10337 · freshmen scholarship)",
      ko_note="<b>2027-05-30 截止</b>·30 영업일 내 결과 · <b>석사 3년·박사 4년</b>·영문 석사 11·박사 6개 전공 · <b>HSK 5급 180 / IELTS 6.0·6.5</b> · 학비 <b>22,600~27,800위안</b>·신청비 400위안 불환·보험 1,000위안/년 · 14종 서류·추천서 2통·중국정부장학금 10337",
      zh_note="<b>2027-05-30 截止</b>·30 个工作日内出结果 · <b>硕士 3 年·博士 4 年</b>·英文硕士 11·博士 6 个专业 · <b>HSK 5 级 180 / IELTS 6.0·6.5</b> · 学费 <b>22,600~27,800 元</b>·报名费 400 元不退·保险 1,000 元/年 · 14 项材料·推荐书 2 封·中国政府奖学金 10337",
      en_note="<b>Deadline 30 May 2027</b> · results within 30 working days · <b>master's 3 years, PhD 4 years</b> · 11 English-taught master's and 6 PhD majors · <b>HSK Level 5 with 180 / IELTS 6.0–6.5</b> · tuition <b>22,600–27,800 RMB</b>, application fee 400 RMB non-refundable, insurance 1,000 RMB a year · 14 documents, two recommendation letters, CGS agency 10337"),
 dict(slug="swufe-grad-2027", cafe=154, date="2027-06-15",
      ko_rot="서남재경대 2027 석·박사", zh_rot="西南财经大学 2027 硕博", en_rot="Southwestern University of Finance and Economics 2027 Master's and PhD",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="서남재경대 2027 국제학생 연구생(석·박사·2026-12-01~2027-06-15·신청비 600위안 불환·석사 2~3년·박사 3~4년·영문 석사 12개 전공(경제·경영연구원 7 + 전용반 4 + 외국어학원 1)·영문 박사 8개 전공·중문 석사 14개 학원·학비 중문 석 20,000·영문 석 25,000·중문 박 25,000·영문 박 30,000위안·석사 40세 이하·박사 45세 이하·HSK 5급 180·IELTS 6.5/TOEFL 95/Duolingo 120·박사 지도교수 사전 연락 불요·연구계획 800자·추천서 2통·기숙사 4,000~6,500위안/학기·보험 500위안/학기)",
      zh="西南财经大学 2027 年国际学生硕士·博士（2026-12-01~2027-06-15·申请费 600 元不退·硕士 2~3 年·博士 3~4 年·英文硕士 12 个专业（经济与管理研究院 7 + 专门班 4 + 外国语学院 1）·英文博士 8 个专业·中文硕士 14 个学院·学费中文硕士 20,000·英文硕士 25,000·中文博士 25,000·英文博士 30,000 元·硕士 40 周岁以下·博士 45 周岁以下·HSK 5 级 180·IELTS 6.5/TOEFL 95/Duolingo 120·博士无需提前联系导师·研究计划 800 字·推荐书 2 封·宿舍 4,000~6,500 元/学期·保险 500 元/学期）",
      en="Southwestern University of Finance and Economics 2027 international master's and PhD (1 December 2026–15 June 2027 · application fee 600 RMB non-refundable · master's 2–3 years, PhD 3–4 years · 12 English-taught master's majors (7 at the Research Institute of Economics and Management + 4 dedicated classes + 1 at the School of Foreign Languages) · 8 English-taught PhD majors · Chinese-taught master's in 14 colleges · tuition Chinese master's 20,000, English master's 25,000, Chinese PhD 25,000, English PhD 30,000 RMB · master's aged 40 or under, PhD 45 or under · HSK Level 5 with 180 · IELTS 6.5 / TOEFL 95 / Duolingo 120 · no supervisor contact needed for PhD · research plan 800 characters · two recommendation letters · dormitory 4,000–6,500 RMB a semester · insurance 500 RMB a semester)",
      ko_note="<b>2026-12-01~2027-06-15</b>·신청비 600위안 불환 · <b>석사 2~3년·박사 3~4년</b>·영문 석사 12·박사 8개 전공 · 석사 40세·박사 45세 이하 · <b>HSK 5급 180 / IELTS 6.5·TOEFL 95·Duolingo 120</b> · 학비 <b>20,000~30,000위안</b>·기숙사 4,000~6,500위안/학기·보험 500위안",
      zh_note="<b>2026-12-01~2027-06-15</b>·申请费 600 元不退 · <b>硕士 2~3 年·博士 3~4 年</b>·英文硕士 12·博士 8 个专业 · 硕士 40 周岁·博士 45 周岁以下 · <b>HSK 5 级 180 / IELTS 6.5·TOEFL 95·Duolingo 120</b> · 学费 <b>20,000~30,000 元</b>·宿舍 4,000~6,500 元/学期·保险 500 元",
      en_note="<b>1 December 2026–15 June 2027</b> · application fee 600 RMB non-refundable · <b>master's 2–3 years, PhD 3–4 years</b> · 12 English-taught master's and 8 PhD majors · master's aged 40 or under, PhD 45 or under · <b>HSK Level 5 with 180 / IELTS 6.5, TOEFL 95, Duolingo 120</b> · tuition <b>20,000–30,000 RMB</b>, dormitory 4,000–6,500 RMB a semester, insurance 500 RMB"),
 dict(slug="cdutcm-undergrad-2027", cafe=155, date="2027-05-30",
      ko_rot="성도중의약대 2027 학부", zh_rot="成都中医药大学 2027 本科", en_rot="Chengdu University of TCM 2027 Bachelor's",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="성도중의약대 2027 국제학생 학부(2027-05-30 마감·9개 전공 전부 중국어 수업·5년제 의학 4개(중의학·중서의임상의학·침구추나학·임상의학)·4년제 5개(약학·간호학·안시광학·마케팅·국제중문교육)·17~35세·고졸·HSK 4급·전원 CSCA(중국어·수학)·본인 명의 3만 위안 예금 증명·학비 25,000위안/년·신청비 600위안 불환·2인실 2,400위안/년·보험 1,000위안/년·개인 진술 1,000자·1956년 설립·쌍일류 중약학·사천성 정부장학금 20,000위안·청두시 장학금 20,000위안·성중의 장학금)",
      zh="成都中医药大学 2027 年国际学生本科（2027-05-30 截止·9 个专业全部中文授课·5 年制医学 4 个（中医学·中西医临床医学·针灸推拿学·临床医学）·4 年制 5 个（药学·护理学·眼视光学·市场营销·汉语国际教育）·17~35 周岁·高中毕业·HSK 4 级·全员 CSCA（中文·数学）·本人名下 3 万元存款证明·学费 25,000 元/年·申请费 600 元不退·双人间 2,400 元/年·保险 1,000 元/年·个人陈述 1,000 字·1956 年建校·双一流 中药学·四川省政府奖学金 20,000 元·成都市政府奖学金 20,000 元·成中医奖学金）",
      en="Chengdu University of Traditional Chinese Medicine 2027 international bachelor's (deadline 30 May 2027 · 9 majors all taught in Chinese · 4 five-year medical majors (Chinese Medicine, Integrated Chinese and Western Clinical Medicine, Acupuncture and Tuina, Clinical Medicine) · 5 four-year majors (Pharmacy, Nursing, Optometry, Marketing, Teaching Chinese) · aged 17–35 · senior high school · HSK Level 4 · CSCA for all (Chinese and mathematics) · deposit certificate of 30,000 RMB in the applicant's name · tuition 25,000 RMB a year · application fee 600 RMB non-refundable · double room 2,400 RMB a year · insurance 1,000 RMB a year · personal statement 1,000 characters · founded 1956 · Double First-Class Chinese pharmacology · Sichuan provincial scholarship 20,000 RMB · Chengdu city scholarship 20,000 RMB · CDUTCM scholarship)",
      ko_note="<b>2027-05-30 截止</b>·9개 전공 모두 중국어 수업 · <b>5년제 4·4년제 5</b>·17~35세·고졸·<b>HSK 4급·CSCA(중국어·수학)</b> · 학비 <b>25,000위안/년</b>·신청비 600위안·2인실 2,400위안·보험 1,000위안 · 3만 위안 예금 증명·개인 진술 1,000자 · 쌍일류(중약학)·사천성 장학금 20,000위안",
      zh_note="<b>2027-05-30 截止</b>·9 个专业全部中文授课 · <b>5 年制 4·4 年制 5</b>·17~35 周岁·高中毕业·<b>HSK 4 级·CSCA（中文·数学）</b> · 学费 <b>25,000 元/年</b>·申请费 600 元·双人间 2,400 元·保险 1,000 元 · 3 万元存款证明·个人陈述 1,000 字 · 双一流（中药学）·四川省奖学金 20,000 元",
      en_note="<b>Deadline 30 May 2027</b> · 9 majors all taught in Chinese · <b>4 five-year, 5 four-year</b>·aged 17–35, senior high school, <b>HSK Level 4, CSCA (Chinese and mathematics)</b> · tuition <b>25,000 RMB a year</b>, application fee 600 RMB, double room 2,400 RMB, insurance 1,000 RMB · 30,000 RMB deposit certificate, personal statement 1,000 characters · Double First-Class (Chinese pharmacology), Sichuan scholarship 20,000 RMB"),
 dict(slug="buaa-csc-2027", cafe=156, date="2026-12-28",
      ko_rot="북경항공항천대 2027 CSC 고수평", zh_rot="北京航空航天大学 2027 CSC 高水平", en_rot="Beihang University 2027 CSC High-Level",
      ko_date="2026년 12월 28일", zh_date="2026年12月28日", en_date="28 December 2026",
      ko="북경항공항천대 2027 중국정부장학금 고수평 연구생(기관코드 10006·B류·2026-11-01 접수 시작·1차 2026-11-25·2차 2026-12-28·3차 2027-01-22 마감·2027년 9월 입학·석사 2~3년·박사 4년·학비·기숙사·생활비(석 3,000·박 3,500위안/월)·종합보험 전액·석사 35세·박사 40세 이하·중문 HSK 5급 180·HSK 3~4급은 1년 예과·영문 IELTS 6.0/TOEFL 90/Duolingo 105·지도교수 수락서 필수·학습계획 1,000자(지도교수 서명)·추천서 2통·신청비 400위안 은행 송금·북항+CSC 두 시스템 동시 신청)",
      zh="北京航空航天大学 2027 年中国政府奖学金高水平研究生（机构代码 10006·B 类·2026-11-01 起申请·第 1 批 2026-11-25·第 2 批 2026-12-28·第 3 批 2027-01-22 截止·2027 年 9 月入学·硕士 2~3 年·博士 4 年·学费·住宿·生活费（硕 3,000·博 3,500 元/月）·综合保险全免·硕士 35 周岁以下·博士 40 周岁以下·中文 HSK 5 级 180·HSK 3~4 级先读 1 年预科·英文 IELTS 6.0/TOEFL 90/Duolingo 105·须导师接收函·学习计划 1,000 字（导师签名）·推荐书 2 封·申请费 400 元银行汇款·北航 + CSC 两系统同时申请）",
      en="Beihang University 2027 Chinese Government Scholarship High-Level Graduate Programme (agency code 10006 · Type B · from 1 November 2026 · round 1 on 25 November 2026, round 2 on 28 December 2026, round 3 on 22 January 2027 · entry September 2027 · master's 2–3 years, PhD 4 years · tuition, accommodation, stipend (master's 3,000, PhD 3,500 RMB a month) and comprehensive insurance covered · master's aged 35 or under, PhD 40 or under · Chinese HSK Level 5 with 180 · HSK Level 3–4 first takes a 1-year preparatory course · English IELTS 6.0 / TOEFL 90 / Duolingo 105 · supervisor acceptance letter required · study plan 1,000 characters signed by the supervisor · two recommendation letters · application fee 400 RMB bank transfer · apply in both Beihang and CSC systems)",
      ko_note="<b>2차 2026-12-28·3차 2027-01-22 截止</b>·기관코드 10006 · 2027년 9월 입학·<b>학비·기숙사·생활비(석 3,000·박 3,500위안/월)·보험 전액</b> · 석사 35세·박사 40세 이하 · <b>HSK 5급 180 / IELTS 6.0·TOEFL 90·Duolingo 105</b> · <b>지도교수 수락서 필수</b>·학습계획 1,000자·추천서 2통·신청비 400위안 · 북항+CSC 두 시스템 동시 신청",
      zh_note="<b>第 2 批 2026-12-28·第 3 批 2027-01-22 截止</b>·机构代码 10006 · 2027 年 9 月入学·<b>学费·住宿·生活费（硕 3,000·博 3,500 元/月）·保险全免</b> · 硕士 35 周岁·博士 40 周岁以下 · <b>HSK 5 级 180 / IELTS 6.0·TOEFL 90·Duolingo 105</b> · <b>须导师接收函</b>·学习计划 1,000 字·推荐书 2 封·申请费 400 元 · 北航 + CSC 两系统同时申请",
      en_note="<b>Round 2 on 28 December 2026, round 3 on 22 January 2027</b> · agency code 10006 · entry September 2027 · <b>tuition, accommodation, stipend (master's 3,000, PhD 3,500 RMB a month) and insurance covered</b> · master's aged 35 or under, PhD 40 or under · <b>HSK Level 5 with 180 / IELTS 6.0, TOEFL 90, Duolingo 105</b> · <b>supervisor acceptance letter required</b>, study plan 1,000 characters, two recommendation letters, application fee 400 RMB · apply in both Beihang and CSC systems"),
 dict(slug="sut-csc-2027", cafe=157, date="2027-02-15",
      ko_rot="심양공업대 2027 CSC 고수평", zh_rot="沈阳工业大学 2027 CSC 高水平", en_rot="Shenyang University of Technology 2027 CSC High-Level",
      ko_date="2027년 2월 15일", zh_date="2027年2月15日", en_date="15 February 2027",
      ko="심양공업대 2027 중국정부장학금 고수평 연구생(기관번호 10142·2026-11-01~2027-02-15·2027년 7월 말 합격·9월 입학·석사 3년·박사 4년·학비·기숙사·생활비(석 3,000·박 3,500위안/월)·종합보험 전액·석사 35세·박사 40세 이하·중문 이공·경관 HSK 4급 180·인문사회·철학 HSK 5급 180·영문 TOEFL 80/IELTS 5.5·학습계획 1,000자(지도교수 서명)·추천서 2통·혈액검사(HIV·VDRL·HBsAg·HCV)·체격검사 6개월·무범죄 6개월(약정서 가능)·CSC 시스템 + zip 파일 메일)",
      zh="沈阳工业大学 2027 年中国政府奖学金高水平研究生（机构编号 10142·2026-11-01~2027-02-15·2027 年 7 月末录取·9 月入学·硕士 3 年·博士 4 年·学费·住宿·生活费（硕 3,000·博 3,500 元/月）·综合保险全免·硕士 35 周岁以下·博士 40 周岁以下·中文 理工·经管 HSK 4 级 180·人文社科·哲学 HSK 5 级 180·英文 TOEFL 80/IELTS 5.5·学习计划 1,000 字（导师签名）·推荐书 2 封·血液检查（HIV·VDRL·HBsAg·HCV）·体检表 6 个月·无犯罪 6 个月（可承诺书）·CSC 系统 + zip 文件邮件）",
      en="Shenyang University of Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (agency number 10142 · 1 November 2026–15 February 2027 · results late July 2027 · entry September · master's 3 years, PhD 4 years · tuition, accommodation, stipend (master's 3,000, PhD 3,500 RMB a month) and comprehensive insurance covered · master's aged 35 or under, PhD 40 or under · Chinese science and management HSK Level 4 with 180, humanities and philosophy HSK Level 5 with 180 · English TOEFL 80 / IELTS 5.5 · study plan 1,000 characters signed by the supervisor · two recommendation letters · blood test (HIV, VDRL, HBsAg, HCV) · medical form 6 months · non-criminal record 6 months (undertaking allowed) · CSC system + zip file by email)",
      ko_note="<b>2026-11-01~2027-02-15</b>·기관번호 10142·7월 말 합격 · <b>석사 3년·박사 4년</b>·학비·기숙사·생활비(석 3,000·박 3,500위안/월)·보험 전액 · 석사 35세·박사 40세 이하 · <b>HSK 4급/5급 180·TOEFL 80·IELTS 5.5</b> · 학습계획 1,000자·추천서 2통·혈액검사·CSC + zip 메일",
      zh_note="<b>2026-11-01~2027-02-15</b>·机构编号 10142·7 月末录取 · <b>硕士 3 年·博士 4 年</b>·学费·住宿·生活费（硕 3,000·博 3,500 元/月）·保险全免 · 硕士 35 周岁·博士 40 周岁以下 · <b>HSK 4 级/5 级 180·TOEFL 80·IELTS 5.5</b> · 学习计划 1,000 字·推荐书 2 封·血液检查·CSC + zip 邮件",
      en_note="<b>1 November 2026–15 February 2027</b> · agency 10142 · results late July · <b>master's 3 years, PhD 4 years</b> · tuition, accommodation, stipend (master's 3,000, PhD 3,500 RMB a month) and insurance covered · master's aged 35 or under, PhD 40 or under · <b>HSK Level 4/5 with 180, TOEFL 80, IELTS 5.5</b> · study plan 1,000 characters, two recommendation letters, blood test, CSC + zip email"),
 dict(slug="cupl-undergrad-2027", cafe=158, date="2027-05-15",
      ko_rot="중국정법대 2027 외국인 학부", zh_rot="中国政法大学 2027 外国留学生本科", en_rot="China University of Political Science and Law 2027 International Bachelor's",
      ko_date="2027년 5월 15일", zh_date="2027年5月15日", en_date="15 May 2027",
      ko="중국정법대 2027 외국인 학부(2027-05-15 온라인 마감·4년·18~25세·전일제 고졸·HSK 4급 180(한어언 전공은 생략 가능)·전원 CSCA(한어언 전공 HSK 4급 180이면 文科中文 면제)·5월 하순~6월 상순 온라인 면접·학비 20,000위안/년·신청비 660위안 불환(인민폐 송금만)·의료보험 800위안/년·14종 서류·학습계획 중국어 200자·체격검사 6개월·무범죄 6개월·여권 2028-03-31 이후·국적 변경자는 2023-04-30 이전 외국 여권·해외 2년 거주)",
      zh="中国政法大学 2027 年外国留学生本科（2027-05-15 在线截止·4 年·18~25 周岁·全日制高中毕业·HSK 4 级 180（汉语言专业可免交）·全员 CSCA（汉语言专业 HSK 4 级 180 可免文科中文）·5 月下旬~6 月上旬在线面试·学费 20,000 元/年·报名费 660 元不退（仅人民币银行汇款）·医疗保险 800 元/年·14 项材料·学习计划中文 200 字·体检表 6 个月·无犯罪 6 个月·护照 2028-03-31 之后·国籍变更者 2023-04-30 前外国护照且近 4 年海外居住 2 年）",
      en="China University of Political Science and Law 2027 international bachelor's (online deadline 15 May 2027 · 4 years · aged 18–25 · full-time senior high school · HSK Level 4 with 180 (Chinese Language major may omit) · CSCA for all (arts Chinese waived for Chinese Language major with HSK Level 4 180) · online interviews late May–early June · tuition 20,000 RMB a year · application fee 660 RMB non-refundable (RMB bank transfer only) · medical insurance 800 RMB a year · 14 documents · study plan in Chinese 200 characters · medical form 6 months · non-criminal record 6 months · passport valid beyond 31 March 2028 · nationality changers: foreign passport before 30 April 2023 and 2 years' residence abroad in the last 4 years)",
      ko_note="<b>2027-05-15 온라인 마감</b>·4년·18~25세·전일제 고졸 · <b>HSK 4급 180·전원 CSCA</b>·5월 하순~6월 상순 온라인 면접 · 학비 <b>20,000위안/년</b>·신청비 660위안 불환(인민폐 송금만)·보험 800위안/년 · 14종 서류·학습계획 200자·여권 2028-03-31 이후",
      zh_note="<b>2027-05-15 在线截止</b>·4 年·18~25 周岁·全日制高中毕业 · <b>HSK 4 级 180·全员 CSCA</b>·5 月下旬~6 月上旬在线面试 · 学费 <b>20,000 元/年</b>·报名费 660 元不退（仅人民币银行汇款）·保险 800 元/年 · 14 项材料·学习计划 200 字·护照 2028-03-31 之后",
      en_note="<b>Online deadline 15 May 2027</b> · 4 years · aged 18–25, full-time senior high school · <b>HSK Level 4 with 180, CSCA for all</b> · online interviews late May–early June · tuition <b>20,000 RMB a year</b>, application fee 660 RMB non-refundable (RMB transfer only), insurance 800 RMB a year · 14 documents, study plan 200 characters, passport valid beyond 31 March 2028"),
 dict(slug="ahtcm-intl-2027", cafe=159, date="2027-06-20",
      ko_rot="안후이중의약대 2027 학부·대학원", zh_rot="安徽中医药大学 2027 本科·研究生", en_rot="Anhui University of Chinese Medicine 2027 Bachelor's and Graduate",
      ko_date="2027년 6월 20일", zh_date="2027年6月20日", en_date="20 June 2027",
      ko="안후이중의약대 2027 국제학생 학부·대학원(2027-01-01~06-20·학부 6개 전공: 중의학·침구학·중서의임상의학 5년, 중약학·컴퓨터과학기술 4년 중국어, 약학 4년 영어·석사 5개·박사 3개 3년·18~30세·고졸·중문 HSK 4급·영문(IELTS 6.0/TOEFL 80)·학부 CSCA·학비 중문 학부 20,000·영문 약학 8,000·석 25,000·박 32,000위안·기숙사 2인실 2,000위안/년·보험 800위안/년·학습계획·추천서 2통(대학원)·지도교수 수락서·안후이성·총장·제인·단항 장학금)",
      zh="安徽中医药大学 2027 年国际学生本科·研究生（2027-01-01~06-20·本科 6 个专业：中医学·针灸学·中西医临床医学 5 年，中药学·计算机科学与技术 4 年中文，药学 4 年英文·硕士 5 个·博士 3 个 3 年·18~30 周岁·高中毕业·中文 HSK 4 级·英文 IELTS 6.0/TOEFL 80·本科须 CSCA·学费中文本科 20,000·英文药学 8,000·硕士 25,000·博士 32,000 元·宿舍 2 人间 2,000 元/年·保险 800 元/年·学习计划·推荐书 2 封（研究生）·导师接收函·安徽省·校长·济人·单航奖学金）",
      en="Anhui University of Chinese Medicine 2027 international bachelor's and graduate (1 January–20 June 2027 · 6 bachelor's majors: Chinese Medicine, Acupuncture and Integrated Chinese and Western Clinical Medicine 5 years; Chinese Pharmacy and Computer Science 4 years in Chinese; Pharmacy 4 years in English · 5 master's and 3 PhD majors, 3 years · aged 18–30 · senior high school · Chinese HSK Level 4 · English IELTS 6.0 / TOEFL 80 · CSCA for bachelor's · tuition Chinese bachelor's 20,000, English Pharmacy 8,000, master's 25,000, PhD 32,000 RMB · double room 2,000 RMB a year · insurance 800 RMB a year · study plan · two recommendation letters (graduate) · supervisor acceptance letter · Anhui provincial, president's, Jiren and Danhang scholarships)",
      ko_note="<b>2027-01-01~06-20</b>·<b>학부 6개(5년제 3·4년제 3, 영문 약학)</b>·석 5·박 3(3년) · 18~30세·고졸·<b>HSK 4급·IELTS 6.0·TOEFL 80·CSCA</b> · 학비 <b>중문 20,000·영문 약학 8,000·석 25,000·박 32,000위안</b>·기숙사 2,000위안/년·보험 800위안 · 신입생 첫해 학비 장학 커버",
      zh_note="<b>2027-01-01~06-20</b>·<b>本科 6 个（5 年制 3·4 年制 3，英文药学）</b>·硕士 5·博士 3（3 年） · 18~30 周岁·高中毕业·<b>HSK 4 级·IELTS 6.0·TOEFL 80·CSCA</b> · 学费 <b>中文 20,000·英文药学 8,000·硕士 25,000·博士 32,000 元</b>·宿舍 2,000 元/年·保险 800 元 · 新生首年学费奖学金覆盖",
      en_note="<b>1 January–20 June 2027</b> · <b>6 bachelor's majors (3 five-year, 3 four-year, English Pharmacy)</b>, 5 master's, 3 PhD (3 years) · aged 18–30, senior high school, <b>HSK Level 4, IELTS 6.0, TOEFL 80, CSCA</b> · tuition <b>Chinese 20,000, English Pharmacy 8,000, master's 25,000, PhD 32,000 RMB</b>, dormitory 2,000 RMB a year, insurance 800 RMB · first-year tuition covered by scholarship for new students"),
 dict(slug="yangtzeu-intl-2027", cafe=160, date="2027-05-31",
      ko_rot="장강대 2027-2028 국제학생", zh_rot="长江大学 2027-2028 国际学生", en_rot="Yangtze University 2027-2028 International Students",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="장강대 2027-2028 국제학생(가을 학기 2027-08-27 개강 → 3개월 전 5월 말까지 신청·등록 2027-08-27~09-10·예과 1년·학부 4년(임상의학 5년)·석사 3년·박사 3년·18~45세·학부 18~25세·현지 고시 70% 이상·CSCA 필수·HSK 4급 우대·석·박 교수 2명 추천·학비 예과 12,000·학부 20,000·석 22,000·박 24,000위안·신청비 800위안·기숙사 2,400위안·보험 600위안·예비합격·납부 통지 후 2주 내 전액 납부·영문 학부 4개·영문 석사 9개)",
      zh="长江大学 2027-2028 学年国际学生（秋季学期 2027-08-27 开学 → 提前 3 个月即 5 月底前申请·注册 2027-08-27~09-10·预科 1 年·本科 4 年（临床医学 5 年）·硕士 3 年·博士 3 年·18~45 周岁·本科 18~25 周岁·当地高考 70% 以上·须 CSCA·HSK 4 级优录·硕士·博士 2 名教授推荐·学费预科 12,000·本科 20,000·硕士 22,000·博士 24,000 元·报名费 800 元·宿舍 2,400 元·保险 600 元·预录取及缴费通知后 2 周内全额缴费·英文本科 4 个·英文硕士 9 个）",
      en="Yangtze University 2027-2028 international students (autumn term starts 27 August 2027 → apply 3 months ahead, by late May · registration 27 August–10 September 2027 · foundation 1 year · bachelor's 4 years (Clinical Medicine 5) · master's 3 years · PhD 3 years · aged 18–45 · bachelor's 18–25 · local gaokao 70%+ · CSCA required · HSK Level 4 preferred · master's and PhD need 2 professor recommendations · tuition foundation 12,000, bachelor's 20,000, master's 22,000, PhD 24,000 RMB · application fee 800 RMB · dormitory 2,400 RMB · insurance 600 RMB · pay in full within 2 weeks of the pre-admission and payment notice · 4 English-taught bachelor's, 9 English-taught master's)",
      ko_note="<b>가을 학기 2027-08-27 개강·5월 말까지 신청</b>·등록 08-27~09-10 · 예과 1년·<b>학부 4년(임상 5년)</b>·석 3년·박 3년 · <b>학부 18~25세·고시 70% 이상·CSCA·HSK 4급 우대</b> · 학비 <b>예과 12,000·학부 20,000·석 22,000·박 24,000위안</b>·신청비 800위안·기숙사 2,400위안 · 예비합격 통지 후 2주 내 전액 납부",
      zh_note="<b>秋季学期 2027-08-27 开学·5 月底前申请</b>·注册 08-27~09-10 · 预科 1 年·<b>本科 4 年（临床 5 年）</b>·硕士 3 年·博士 3 年 · <b>本科 18~25 周岁·高考 70% 以上·CSCA·HSK 4 级优录</b> · 学费 <b>预科 12,000·本科 20,000·硕士 22,000·博士 24,000 元</b>·报名费 800 元·宿舍 2,400 元 · 预录取通知后 2 周内全额缴费",
      en_note="<b>Autumn term starts 27 August 2027, apply by late May</b> · registration 27 August–10 September · foundation 1 year, <b>bachelor's 4 years (Clinical Medicine 5)</b>, master's 3, PhD 3 · <b>bachelor's aged 18–25, gaokao 70%+, CSCA, HSK Level 4 preferred</b> · tuition <b>foundation 12,000, bachelor's 20,000, master's 22,000, PhD 24,000 RMB</b>, application fee 800 RMB, dormitory 2,400 RMB · pay in full within 2 weeks of the pre-admission notice"),
 dict(slug="bigc-undergrad-2027", cafe=162, date="2027-06-30",
      ko_rot="북경인쇄학원 2027 학부", zh_rot="北京印刷学院 2027 本科", en_rot="Beijing Institute of Graphic Communication 2027 Bachelor's",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="북경인쇄학원 2027 국제학생 학부(2026-11-10~2027-06-30·17개 전공: 중문 11·영문 6·4년·18~25세·고졸·성적 평균 80점 이상·중문 HSK 4급·영문 IELTS 5.5·CSCA 제출자 우선·학비 16,000위안/년(중·영문 동일)·신청비(등록비) 600위안 불환·기숙사 3인실 5,760·2인실 11,520위안/년·보험 800위안·거류허가 400위안·중문 신입생 첫해 학비·기숙사·보험 전액 장학·영문 신입생 첫해 학비·보험 전액 장학)",
      zh="北京印刷学院 2027 年国际学生本科（2026-11-10~2027-06-30·17 个专业：中文 11·英文 6·4 年·18~25 周岁·高中毕业·成绩平均 80 分以上·中文 HSK 4 级·英文 IELTS 5.5·提交 CSCA 者优先·学费 16,000 元/年（中·英文同价）·申请费（注册费）600 元不退·宿舍 3 人间 5,760·2 人间 11,520 元/年·保险 800 元·居留许可 400 元·中文新生首年学费·宿舍·保险全免·英文新生首年学费·保险全免）",
      en="Beijing Institute of Graphic Communication 2027 international bachelor's (10 November 2026–30 June 2027 · 17 majors: 11 Chinese, 6 English · 4 years · aged 18–25 · senior high school · average 80+ · Chinese HSK Level 4 · English IELTS 5.5 · CSCA submitters prioritised · tuition 16,000 RMB a year (same for Chinese and English) · application (registration) fee 600 RMB non-refundable · dormitory triple room 5,760, double room 11,520 RMB a year · insurance 800 RMB · residence permit 400 RMB · Chinese-taught new students: first-year tuition, accommodation and insurance covered · English-taught new students: first-year tuition and insurance covered)",
      ko_note="<b>2026-11-10~2027-06-30</b>·<b>17개 전공(중문 11·영문 6)</b>·4년 · 18~25세·고졸·<b>평균 80점 이상·HSK 4급·IELTS 5.5</b>·CSCA 우선 · 학비 <b>16,000위안/년</b>·신청비 600위안·3인실 5,760위안 · <b>중문 신입생 첫해 학비·기숙사·보험 전액 장학</b>",
      zh_note="<b>2026-11-10~2027-06-30</b>·<b>17 个专业（中文 11·英文 6）</b>·4 年 · 18~25 周岁·高中毕业·<b>平均 80 分以上·HSK 4 级·IELTS 5.5</b>·CSCA 优先 · 学费 <b>16,000 元/年</b>·申请费 600 元·3 人间 5,760 元 · <b>中文新生首年学费·宿舍·保险全免</b>",
      en_note="<b>10 November 2026–30 June 2027</b> · <b>17 majors (11 Chinese, 6 English)</b> · 4 years · aged 18–25, senior high school, <b>average 80+, HSK Level 4, IELTS 5.5</b>, CSCA prioritised · tuition <b>16,000 RMB a year</b>, application fee 600 RMB, triple room 5,760 RMB · <b>Chinese-taught new students: first-year tuition, accommodation and insurance covered</b>"),
 dict(slug="jsnu-undergrad-2027", cafe=163, date="2027-06-06",
      ko_rot="강소사범대 2027 학부", zh_rot="江苏师范大学 2027 本科", en_rot="Jiangsu Normal University 2027 Bachelor's",
      ko_date="2027년 6월 6일", zh_date="2027年6月6日", en_date="6 June 2027",
      ko="강소사범대 2027 가을학기 국제학생 학부(2027-02-22~06-06·정원 차면 조기 마감·11개 전공: 중문 3(운동훈련·축구운동·한어국제교육)·영문 6(국제경제와 무역·전기공정·제약공정·기계설계제조·소프트웨어공정·컴퓨터과학)·러시아어 2(국제경제와 무역·러시아어-중국어 번역)·4년·18~30세(2027-05-31 기준)·고졸 이상·HSK 4급 180 또는 TOEFL 70/IELTS 5.5·전원 CSCA·학비 14,000위안/년·신청비 400위안·기숙사 4인실 2,000위안·보험 800위안·우수 국제 학위과정 장학금 1등 1년 학비·2등 반년 학비)",
      zh="江苏师范大学 2027 年秋季国际学生本科（2027-02-22~06-06·额满提前截止·11 个专业：中文 3（运动训练·足球运动·汉语国际教育）·英文 6（国际经济与贸易·电气工程及其自动化·制药工程·机械设计制造及其自动化·软件工程·计算机科学与技术）·俄语 2（国际经济与贸易·俄汉翻译）·4 年·18~30 周岁（2027-05-31 基准）·高中以上·HSK 4 级 180 或 TOEFL 70/IELTS 5.5·全员 CSCA·学费 14,000 元/年·申请费 400 元·宿舍 4 人间 2,000 元·保险 800 元·优秀国际学位生奖学金一等 1 年学费·二等半年学费）",
      en="Jiangsu Normal University 2027 autumn international bachelor's (22 February–6 June 2027 · closes early when full · 11 majors: 3 Chinese (Sports Training, Football, Teaching Chinese) · 6 English (International Economics and Trade, Electrical Engineering and Automation, Pharmaceutical Engineering, Mechanical Design Manufacturing and Automation, Software Engineering, Computer Science) · 2 Russian (International Economics and Trade, Russian-Chinese Translation) · 4 years · aged 18–30 (as of 31 May 2027) · senior high school or above · HSK Level 4 with 180 or TOEFL 70 / IELTS 5.5 · CSCA for all · tuition 14,000 RMB a year · application fee 400 RMB · quadruple room 2,000 RMB · insurance 800 RMB · outstanding international degree student scholarship first prize one year's tuition, second half a year's tuition)",
      ko_note="<b>2027-02-22~06-06·조기 마감</b>·<b>11개 전공(중문 3·영문 6·러시아어 2)</b>·4년 · 18~30세·고졸 이상 · <b>HSK 4급 180·IELTS 5.5·TOEFL 70·전원 CSCA</b> · 학비 <b>14,000위안/년</b>·신청비 400위안·4인실 2,000위안·보험 800위안 · 우수 국제 학위과정 장학금",
      zh_note="<b>2027-02-22~06-06·提前截止</b>·<b>11 个专业（中文 3·英文 6·俄语 2）</b>·4 年 · 18~30 周岁·高中以上 · <b>HSK 4 级 180·IELTS 5.5·TOEFL 70·全员 CSCA</b> · 学费 <b>14,000 元/年</b>·申请费 400 元·4 人间 2,000 元·保险 800 元 · 优秀国际学位生奖学金",
      en_note="<b>22 February–6 June 2027, closes early when full</b> · <b>11 majors (3 Chinese, 6 English, 2 Russian)</b> · 4 years · aged 18–30, senior high school or above · <b>HSK Level 4 with 180, IELTS 5.5, TOEFL 70, CSCA for all</b> · tuition <b>14,000 RMB a year</b>, application fee 400 RMB, quadruple room 2,000 RMB, insurance 800 RMB · outstanding international degree student scholarship"),
 dict(slug="btbu-undergrad-2027", cafe=165, date="2027-06-01",
      ko_rot="북경공상대 2027 학부", zh_rot="北京工商大学 2027 本科", en_rot="Beijing Technology and Business University 2027 Bachelor's",
      ko_date="2027년 6월 1일", zh_date="2027年6月1日", en_date="1 June 2027",
      ko="북경공상대 2027 국제학생 학부(2027-06-01 마감·31개 전공: 중문 30·영문 1(회계학)·4년(공상관리 3년)·18~25세·고졸·중문 HSK 5급(2년 내)·영문 IELTS 5.5/TOEFL 80·전원 CSCA(면접 전 제출)·학비 1류 20,000·2류 23,000·3류 27,000위안/년·신청비 420위안 불환·량샹 2인실 40위안/일·보험 800위안·거류허가 400위안·디자인예술학원 미술작품 2점·중국정부장학금 Type A·베이징시 정부장학금 A·B·C류 2027-06-01 마감)",
      zh="北京工商大学 2027 年国际学生本科（2027-06-01 截止·31 个专业：中文 30·英文 1（会计学）·4 年（工商管理 3 年）·18~25 周岁·高中毕业·中文 HSK 5 级（2 年内）·英文 IELTS 5.5/TOEFL 80·全员 CSCA（面试前提交）·学费 1 类 20,000·2 类 23,000·3 类 27,000 元/年·申请费 420 元不退·良乡 2 人间 40 元/天·保险 800 元·居留许可 400 元·设计与艺术学院美术作品 2 幅·中国政府奖学金 Type A·北京市政府奖学金 A·B·C 类 2027-06-01 截止）",
      en="Beijing Technology and Business University 2027 international bachelor's (deadline 1 June 2027 · 31 majors: 30 Chinese, 1 English (Accounting) · 4 years (Business Administration 3 years) · aged 18–25 · senior high school · Chinese HSK Level 5 (within 2 years) · English IELTS 5.5 / TOEFL 80 · CSCA for all (before the interview) · tuition Category 1: 20,000 · 2: 23,000 · 3: 27,000 RMB a year · application fee 420 RMB non-refundable · Liangxiang double room 40 RMB a day · insurance 800 RMB · residence permit 400 RMB · School of Design and Art: 2+ artworks · Chinese Government Scholarship Type A · Beijing government scholarship Categories A, B, C close 1 June 2027)",
      ko_note="<b>2027-06-01 截止</b>·<b>31개 전공(중문 30·영문 1 회계학)</b>·4년(공상관리 3년) · 18~25세·고졸·<b>HSK 5급·IELTS 5.5·TOEFL 80·전원 CSCA</b> · 학비 <b>1류 20,000·2류 23,000·3류 27,000위안</b>·신청비 420위안·2인실 40위안/일 · 중국정부 Type A·베이징시 A·B·C류 장학금",
      zh_note="<b>2027-06-01 截止</b>·<b>31 个专业（中文 30·英文 1 会计学）</b>·4 年（工商管理 3 年） · 18~25 周岁·高中毕业·<b>HSK 5 级·IELTS 5.5·TOEFL 80·全员 CSCA</b> · 学费 <b>1 类 20,000·2 类 23,000·3 类 27,000 元</b>·申请费 420 元·2 人间 40 元/天 · 中国政府 Type A·北京市 A·B·C 类奖学金",
      en_note="<b>Deadline 1 June 2027</b> · <b>31 majors (30 Chinese, 1 English: Accounting)</b> · 4 years (Business Administration 3 years) · aged 18–25, senior high school, <b>HSK Level 5, IELTS 5.5, TOEFL 80, CSCA for all</b> · tuition <b>Category 1 20,000, 2 23,000, 3 27,000 RMB</b>, application fee 420 RMB, double room 40 RMB a day · Chinese Government Type A, Beijing Categories A, B, C"),
 dict(slug="xtu-intl-2027", cafe=166, date="2027-04-30",
      ko_rot="샹탄대 2027 국제학생", zh_rot="湘潭大学 2027 国际学生", en_rot="Xiangtan University 2027 International Students",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="샹탄대 2027 국제학생(자비 학위 2027-04-30 마감·언어연수 05-31 마감·학부 31개 전공 4년·석사 3년·박사 4년·18세 이상(2009-03-01 전 출생)·학부 25세·석사 35세·박사 40세 이하·중문 HSK 4급·영문 IELTS 6.0/TOEFL 80·학부 CSCA·학비 학부 14,000·석 18,000·박 23,000·언어연수 14,000위안/년·보험 400위안/학기·기숙사 1인실 900·2인실 600위안/월·수료증·학습계획·자기소개 영상 50MB·추천서 2통(석·박)·중국정부장학금 CSC 10530·국제중문교사·후난성·교내 장학금)",
      zh="湘潭大学 2027 年国际学生（自费学位 2027-04-30 截止·语言进修 05-31 截止·本科 31 个专业 4 年·硕士 3 年·博士 4 年·18 周岁以上（2009-03-01 前出生）·本科 25·硕士 35·博士 40 周岁以下·中文 HSK 4 级·英文 IELTS 6.0/TOEFL 80·本科须 CSCA·学费本科 14,000·硕士 18,000·博士 23,000·语言进修 14,000 元/年·保险 400 元/学期·宿舍 1 人间 900·2 人间 600 元/月·学习计划·自我介绍视频 50MB·推荐书 2 封（硕博）·中国政府奖学金 CSC 10530·国际中文教师·湖南省·校内奖学金）",
      en="Xiangtan University 2027 international students (self-funded degree deadline 30 April 2027 · language study 31 May · bachelor's 31 majors 4 years · master's 3 years · PhD 4 years · aged 18+ (born before 1 March 2009) · bachelor's 25, master's 35, PhD 40 or under · Chinese HSK Level 4 · English IELTS 6.0 / TOEFL 80 · CSCA for bachelor's · tuition bachelor's 14,000, master's 18,000, PhD 23,000, language study 14,000 RMB a year · insurance 400 RMB a semester · dormitory single 900, double 600 RMB a month · study plan · self-introduction video 50 MB · two recommendation letters (graduate) · Chinese Government Scholarship CSC 10530 · International Chinese Language Teacher, Hunan provincial and university scholarships)",
      ko_note="<b>자비 학위 2027-04-30·언어연수 05-31 截止</b>·<b>학부 31개 전공 4년</b>·석 3년·박 4년 · 18세 이상·학부 25·석 35·박 40세 이하 · <b>HSK 4급·IELTS 6.0·TOEFL 80·학부 CSCA</b> · 학비 <b>학부 14,000·석 18,000·박 23,000위안/년</b>·기숙사 600~900위안/월 · 중국정부장학금 10530",
      zh_note="<b>自费学位 2027-04-30·语言进修 05-31 截止</b>·<b>本科 31 个专业 4 年</b>·硕士 3 年·博士 4 年 · 18 周岁以上·本科 25·硕士 35·博士 40 周岁以下 · <b>HSK 4 级·IELTS 6.0·TOEFL 80·本科须 CSCA</b> · 学费 <b>本科 14,000·硕士 18,000·博士 23,000 元/年</b>·宿舍 600~900 元/月 · 中国政府奖学金 10530",
      en_note="<b>Self-funded degree deadline 30 April 2027, language study 31 May</b> · <b>31 bachelor's majors, 4 years</b>, master's 3, PhD 4 · aged 18+, bachelor's 25, master's 35, PhD 40 or under · <b>HSK Level 4, IELTS 6.0, TOEFL 80, CSCA for bachelor's</b> · tuition <b>bachelor's 14,000, master's 18,000, PhD 23,000 RMB a year</b>, dormitory 600–900 RMB a month · Chinese Government Scholarship 10530"),
]

U = [
 dict(slug="gdpu-undergrad-2027", cafe=151,
      ko_rot="광동약과대 2027 학부", zh_rot="广东药科大学 2027 本科", en_rot="Guangdong Pharmaceutical University 2027 Bachelor's",
      ko="광동약과대 2027 국제학생 학부(마감일 미정·영문 국제경제무역 4년 18,000위안·중문 임상의학 5년 25,000위안·약학 4년 15,000위안·고교 GPA 3.0 이상·물리·수학·생물·화학 필수·중문 HSK 4급 180·영문 IELTS 5.5/TOEFL 68/Duolingo 100·전원 CSCA·학습계획 600자·신청비 500위안 불환·보험 400·800위안·대학성 4인실 2,500위안·1년 예비과정 16,000위안·광동성 정부 우수 외국인 유학생 장학금 최대 10,000위안)",
      zh="广东药科大学 2027 年国际学生本科（截止日期未列·英文国际经济与贸易 4 年 18,000 元·中文临床医学 5 年 25,000 元·药学 4 年 15,000 元·高中 GPA 3.0 以上·物理·数学·生物·化学必修·中文 HSK 4 级 180·英文 IELTS 5.5/TOEFL 68/Duolingo 100·全员 CSCA·学习计划 600 字·申请费 500 元不退·保险 400·800 元·大学城 4 人间 2,500 元·1 年预科 16,000 元·广东省政府优秀外国留学生奖学金最高 10,000 元）",
      en="Guangdong Pharmaceutical University 2027 international bachelor's (no deadline stated · English-taught International Economics and Trade 4 years 18,000 RMB · Chinese-taught Clinical Medicine 5 years 25,000 RMB · Pharmacy 4 years 15,000 RMB · high school GPA 3.0+ · physics/mathematics, biology and chemistry required · Chinese HSK Level 4 180 · English IELTS 5.5 / TOEFL 68 / Duolingo 100 · CSCA for all · study plan 600 characters · application fee 500 RMB non-refundable · insurance 400/800 RMB · University Town quadruple room 2,500 RMB · 1-year foundation 16,000 RMB · Guangdong provincial outstanding international student scholarship up to 10,000 RMB)",
      ko_note="<b>마감일 미정</b>(모집요강에 없음)·9월 입학 · 3개 전공(영문 국제경제무역 4년·중문 임상의학 5년·약학 4년) · 고교 GPA 3.0 이상·<b>HSK 4급 180·IELTS 5.5·전원 CSCA</b> · 학비 <b>15,000~25,000위안/년</b>·신청비 500위안·4인실 2,500위안 · 1년 예비과정 16,000위안·광동성 장학금",
      zh_note="<b>截止日期未列</b>（简章未列）·9 月入学 · 3 个专业（英文国际经济与贸易 4 年·中文临床医学 5 年·药学 4 年） · 高中 GPA 3.0 以上·<b>HSK 4 级 180·IELTS 5.5·全员 CSCA</b> · 学费 <b>15,000~25,000 元/年</b>·申请费 500 元·4 人间 2,500 元 · 1 年预科 16,000 元·广东省奖学金",
      en_note="<b>Deadline not stated</b> (not in the guide) · September entry · 3 majors (English International Economics and Trade 4 years, Chinese Clinical Medicine 5 years, Pharmacy 4 years) · high school GPA 3.0+, <b>HSK Level 4 180, IELTS 5.5, CSCA for all</b> · tuition <b>15,000–25,000 RMB a year</b>, application fee 500 RMB, quadruple room 2,500 RMB · 1-year foundation 16,000 RMB · Guangdong scholarship"),
 dict(slug="jxnu-intl-2027", cafe=161,
      ko_rot="강서사범대 2027 국제학생", zh_rot="江西师范大学 2027 国际学生", en_rot="Jiangxi Normal University 2027 International Students",
      ko="강서사범대 2027 국제학생(마감일 미정·학부 4년 69개 전공(영문 3: 컴퓨터과학·국제경제무역·경영학)·석사 2~3년·박사 3년·언어연수·학부 25세·석 35세·박 40세 이하·중문 이공·경법관교예 HSK 4급 180·문사철 HSK 6급 180·영문 TOEFL iBT 80/IELTS 6.0/Duolingo 100·한어국제교육·한어언문학 학부 CSCA 면제·학비 학부 중문 14,000~21,000·영문 8,000~16,000위안·석 18,000~27,000·박 22,000~33,000위안·기숙사 2인실 2,400위안·등록비 400위안·보험 800위안·중국정부장학금 B류 10414)",
      zh="江西师范大学 2027 年国际学生（截止日期未列·本科 4 年 69 个专业（英文 3：计算机科学与技术·国际经济与贸易·工商管理）·硕士 2~3 年·博士 3 年·语言进修·本科 25·硕士 35·博士 40 周岁以下·中文 理工·经法管教艺 HSK 4 级 180·文史哲 HSK 6 级 180·英文 TOEFL iBT 80/IELTS 6.0/Duolingo 100·汉语国际教育·汉语言文学本科免 CSCA·学费本科中文 14,000~21,000·英文 8,000~16,000 元·硕士 18,000~27,000·博士 22,000~33,000 元·宿舍 2 人间 2,400 元·注册费 400 元·保险 800 元·中国政府奖学金 B 类 10414）",
      en="Jiangxi Normal University 2027 international students (no deadline stated · bachelor's 4 years, 69 majors (3 English: Computer Science and Technology, International Economics and Trade, Business Administration) · master's 2–3 years · PhD 3 years · language study · bachelor's 25, master's 35, PhD 40 or under · Chinese science, engineering, economics, law, management, education, art HSK Level 4 with 180 · humanities, history, philosophy HSK Level 6 with 180 · English TOEFL iBT 80 / IELTS 6.0 / Duolingo 100 · CSCA waived for Chinese International Education and Chinese Language and Literature bachelor's · tuition Chinese bachelor's 14,000–21,000, English 8,000–16,000 RMB · master's 18,000–27,000 · PhD 22,000–33,000 RMB · double room 2,400 RMB · registration fee 400 RMB · insurance 800 RMB · Chinese Government Scholarship Type B 10414)",
      ko_note="<b>마감일 미정</b>(2026-11-23 공개简章에 미표기) · <b>학부 69개 전공(영문 3)</b>·석 2~3년·박 3년 · <b>HSK 4급/6급 180·IELTS 6.0·TOEFL iBT 80</b> · 학비 <b>학부 8,000~21,000위안/년</b>·기숙사 2,400위안·등록비 400위안 · 중국정부장학금 B류 10414·국제중문교사장학금",
      zh_note="<b>截止日期未列</b>（2026-11-23 公布简章未标） · <b>本科 69 个专业（英文 3）</b>·硕士 2~3 年·博士 3 年 · <b>HSK 4 级/6 级 180·IELTS 6.0·TOEFL iBT 80</b> · 学费 <b>本科 8,000~21,000 元/年</b>·宿舍 2,400 元·注册费 400 元 · 中国政府奖学金 B 类 10414·国际中文教师奖学金",
      en_note="<b>Deadline not stated</b> (not in the guide published 23 November 2026) · <b>69 bachelor's majors (3 English)</b>, master's 2–3 years, PhD 3 years · <b>HSK Level 4/6 with 180, IELTS 6.0, TOEFL iBT 80</b> · tuition <b>bachelor's 8,000–21,000 RMB a year</b>, dormitory 2,400 RMB, registration fee 400 RMB · Chinese Government Scholarship Type B 10414, International Chinese Language Teacher Scholarship"),
 dict(slug="zust-undergrad-2027", cafe=164,
      ko_rot="저장과학기술대 2027 학부", zh_rot="浙江科技大学 2027 本科", en_rot="Zhejiang University of Science and Technology 2027 Bachelor's",
      ko="저장과학기술대 2027 국제학생 학부(마감일 미정·영문 12개·중문 11개 전공·4년(건축학·도시규획 5년)·25세 이하·고졸·영문 IELTS 5.5/TOEFL iBT 80·중문 HSK 4급 180(문학·교육학 195)·전원 CSCA·학비 영문 18,000~24,000·중문 17,000~20,000위안/년·신청비 400위안·좌석비 3,000위안 불환·보험 1,000위안/년·기숙사 2인실 월 600위안·한어언문학(상무한어) 1학기 이상 중국어 학습·1980년 설립·소화산·안지 캠퍼스)",
      zh="浙江科技大学 2027 年国际学生本科（截止日期未列·英文 12 个·中文 11 个专业·4 年（建筑学·城乡规划 5 年）·25 周岁以下·高中毕业·英文 IELTS 5.5/TOEFL iBT 80·中文 HSK 4 级 180（文学·教育学 195）·全员 CSCA·学费英文 18,000~24,000·中文 17,000~20,000 元/年·申请费 400 元·座位费 3,000 元不退·保险 1,000 元/年·宿舍 2 人间 600 元/月·汉语言文学（商务汉语）1 学期以上中文学习·1980 年建校·小和山·安吉校区）",
      en="Zhejiang University of Science and Technology 2027 international bachelor's (no deadline stated · 12 English-taught, 11 Chinese-taught majors · 4 years (Architecture and Urban-Rural Planning 5 years) · aged 25 or under · senior high school · English IELTS 5.5 / TOEFL iBT 80 · Chinese HSK Level 4 with 180 (Literature and Education 195) · CSCA for all · tuition English 18,000–24,000, Chinese 17,000–20,000 RMB a year · application fee 400 RMB · seat fee 3,000 RMB non-refundable · insurance 1,000 RMB a year · double room 600 RMB a month · Chinese Language and Literature (Business Chinese) needs 1 semester of Chinese study · founded 1980 · Xiaoheshan and Anji campuses)",
      ko_note="<b>마감일 미정</b>(简章에 없음)·2026-12-18 공개 · <b>영문 12·중문 11개 전공</b>·4년(건축 5년) · ≤25세·고졸·<b>HSK 4급 180·IELTS 5.5·전원 CSCA</b> · 학비 <b>17,000~24,000위안/년</b>·신청비 400+좌석비 3,000위안 불환·보험 1,000위안·2인실 월 600위안 · 1980년·독일 FH 모델",
      zh_note="<b>截止日期未列</b>（简章未列）·2026-12-18 公布 · <b>英文 12·中文 11 个专业</b>·4 年（建筑 5 年） · ≤25 周岁·高中毕业·<b>HSK 4 级 180·IELTS 5.5·全员 CSCA</b> · 学费 <b>17,000~24,000 元/年</b>·申请费 400 + 座位费 3,000 元不退·保险 1,000 元·2 人间 600 元/月 · 1980 年·德国 FH 模式",
      en_note="<b>Deadline not stated</b> (not in the guide) · published 18 December 2026 · <b>12 English-taught, 11 Chinese-taught majors</b> · 4 years (Architecture 5 years) · aged 25 or under, senior high school, <b>HSK Level 4 with 180, IELTS 5.5, CSCA for all</b> · tuition <b>17,000–24,000 RMB a year</b>, application fee 400 + seat fee 3,000 RMB non-refundable, insurance 1,000 RMB, double room 600 RMB a month · founded 1980, German FH model"),
]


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
    rows = []
    for s in S:
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
            '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
            '          </tr>',
        ]
    for u in U:
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (u['cafe'], esc_attr(u['ko_rot']), esc_text(u['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>마감일 미정</b></td>',
            '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
            '            <td class="note" data-label="비고">%s</td>' % u['ko_note'],
            '          </tr>',
        ]
    if 'V6Iw/166"' not in txt:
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
    rows = []
    for s in S:
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
            '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
            '          </tr>',
        ]
    for u in U:
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (u['slug'], esc_text(u['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>截止日期未公布</b></td>',
            '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
            '            <td class="note" data-label="备注">%s</td>' % u['zh_note'],
            '          </tr>',
        ]
    if 'guide/xtu-intl-2027.html"' not in txt:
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
    rows = []
    for s in S:
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
            '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
            '          </tr>',
        ]
    for u in U:
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (u['slug'], esc_text(u['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>Deadline not stated</b></td>',
            '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
            '            <td class="note" data-label="Notes">%s</td>' % u['en_note'],
            '          </tr>',
        ]
    if 'guide/xtu-intl-2027.html"' not in txt:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    slugs = {it.get('slug') for it in d['items']}
    short = {
        'shmtu-intl-2027': ('상하이해사대 학부·석·박사', '上海海事大学 本科·硕博', 'Shanghai Maritime University Bachelor\'s, Master\'s and PhD'),
        'gmu-undergrad-2027': ('귀주의과대 학부·어학', '贵州医科大学 本科·语言', 'Guizhou Medical University Bachelor\'s and Language'),
        'zjut-grad-2027': ('저장공업대 석·박사', '浙江工业大学 硕博', 'Zhejiang University of Technology Master\'s and PhD'),
        'swufe-grad-2027': ('서남재경대 석·박사', '西南财经大学 硕博', 'SWUFE Master\'s and PhD'),
        'cdutcm-undergrad-2027': ('성도중의약대 학부', '成都中医药大学 本科', 'Chengdu University of TCM Bachelor\'s'),
        'buaa-csc-2027': ('북경항공항천대 CSC 고수평', '北京航空航天大学 CSC 高水平', 'Beihang CSC High-Level'),
        'sut-csc-2027': ('심양공업대 CSC 고수평', '沈阳工业大学 CSC 高水平', 'Shenyang University of Technology CSC High-Level'),
        'cupl-undergrad-2027': ('중국정법대 외국인 학부', '中国政法大学 外国留学生本科', 'CUPL International Bachelor\'s'),
        'ahtcm-intl-2027': ('안후이중의약대 학부·대학원', '安徽中医药大学 本科·研究生', 'Anhui University of Chinese Medicine Bachelor\'s and Graduate'),
        'yangtzeu-intl-2027': ('장강대 국제학생', '长江大学 国际学生', 'Yangtze University International Students'),
        'bigc-undergrad-2027': ('북경인쇄학원 학부', '北京印刷学院 本科', 'Beijing Institute of Graphic Communication Bachelor\'s'),
        'jsnu-undergrad-2027': ('강소사범대 학부', '江苏师范大学 本科', 'Jiangsu Normal University Bachelor\'s'),
        'btbu-undergrad-2027': ('북경공상대 학부', '北京工商大学 本科', 'Beijing Technology and Business University Bachelor\'s'),
        'xtu-intl-2027': ('샹탄대 국제학생', '湘潭大学 国际学生', 'Xiangtan University International Students'),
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
        d['version'] = '2026-12-27a'
        d['updated'] = '2026-12-27 09:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
