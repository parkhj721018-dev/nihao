# -*- coding: utf-8 -*-
"""2026-12-28 21:00 동기화 — 3개 언어 첫 화면에 신규 6곳(카페 V6Iw/204~209) 반영.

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
 dict(slug="fjmu-grad-2027", cafe=204, order=204, date="2027-06-30",
      ko_rot="복건의과대 2027 대학원", zh_rot="福建医科大学 2027 研究生", en_rot="Fujian Medical University 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="복건의과대 2027 국제학생 석·박사(2026-11-30~2027-06-30·2027년 9월 입학·석 3년·박 3년(2027학번까지·2028학번부터 4년)·중문 HSK 5급 180(2년)·영문 IELTS 6.0·TOEFL iBT 70·석 35세·박 40세 이하·석 학사·박 석사·서류 13종(지도교수 예비 수락서·학습·연구계획 800자·추천서 2통·자기소개 영상 3~5분 50MB 이내·박사 논문 필수·체검·경제 보증서)·지원비 800위안 불환·학비 석 중문 35,000·영문 40,000·박 중문 38,000·영문 45,000위안/년·기숙 2인실 4,000위안/년·1995년부터 외국인 유학생·ESI 1% 10개(임상의학 1‰)·중국정부장학금)",
      zh="福建医科大学 2027 年国际学生硕士·博士（申请 2026-11-30~2027-06-30·2027 年 9 月入学·硕士 3 年·博士 3 年（2027 级为止·2028 级起 4 年）·中文 HSK 5 级 180（2 年内）·英文 IELTS 6.0·TOEFL iBT 70·硕士 35 岁·博士 40 岁以下·硕士 学士·博士 硕士·材料 13 项（导师预接收函·学习·研究计划 800 字·推荐信 2 封·自我介绍视频 3~5 分钟 50MB 以内·博士论文必备·体检表·经济担保书）·申请费 800 元不退·学费 硕士 中文 35,000·英文 40,000·博士 中文 38,000·英文 45,000 元/年·宿舍 2 人间 4,000 元/年·1995 年起招收外国留学生·ESI 前 1% 10 个（临床医学 前 1‰）·中国政府奖学金）",
      en="Fujian Medical University 2027 international master's and PhD (application 30 November 2026 – 30 June 2027 · entry September 2027 · master's 3 years · PhD 3 years (last 3-year cohort 2027, 4 years from 2028) · Chinese HSK Level 5 180 (within 2 years) · English IELTS 6.0, TOEFL iBT 70 · master's under 35, PhD under 40 · master's: bachelor's, PhD: master's · 13 documents (supervisor pre-acceptance letter, study and research plan 800 characters, 2 recommendation letters, 3–5 minute self-introduction video under 50MB, PhD publications required, medical form, financial guarantee) · application fee 800 RMB non-refundable · tuition master's Chinese 35,000, English 40,000, PhD Chinese 38,000, English 45,000 RMB a year · dormitory double 4,000 RMB a year · enrolling international students since 1995 · 10 ESI top 1% disciplines (Clinical Medicine top 1‰) · Chinese Government Scholarship)",
      ko_note="<b>2027-06-30 마감</b>·2027년 9월 입학 · <b>석 3년·박 3년(2027학번까지·2028학번부터 4년)</b>·중문·영문 수업 · <b>중문 HSK 5급 180(2년)·영문 IELTS 6.0·TOEFL iBT 70</b>·석 35세·박 40세 이하 · 서류 13종(<b>지도교수 예비 수락서</b>·학습·연구계획 800자·추천서 2통·자기소개 영상 3~5분·박사 논문 필수·체검·경제 보증서) · 지원비 800위안(불환)·학비 <b>석 중문 35,000·영문 40,000·박 중문 38,000·영문 45,000위안/년</b>·기숙 2인실 4,000위안/년 · 1995년부터 외국인 유학생·ESI 1% 10개(임상의학 1‰)·중국정부장학금",
      zh_note="<b>2027-06-30 截止</b>·2027 年 9 月入学 · <b>硕士 3 年·博士 3 年（2027 级为止·2028 级起 4 年）</b>·中文·英文授课 · <b>中文 HSK 5 级 180（2 年内）·英文 IELTS 6.0·TOEFL iBT 70</b>·硕士 35 岁·博士 40 岁以下 · 材料 13 项（<b>导师预接收函</b>·学习·研究计划 800 字·推荐信 2 封·自我介绍视频 3~5 分钟·博士论文必备·体检表·经济担保书） · 申请费 800 元（不退）·学费 <b>硕士 中文 35,000·英文 40,000·博士 中文 38,000·英文 45,000 元/年</b>·宿舍 2 人间 4,000 元/年 · 1995 年起招收外国留学生·ESI 前 1% 10 个（临床医学 前 1‰）·中国政府奖学金",
      en_note="<b>Deadline 30 June 2027</b> · entry September 2027 · <b>master's 3 years, PhD 3 years (last 3-year cohort in 2027; 4 years from 2028)</b> · Chinese and English taught · <b>Chinese HSK Level 5 180 (within 2 years), English IELTS 6.0, TOEFL iBT 70</b> · master's under 35, PhD under 40 · 13 documents (<b>supervisor pre-acceptance letter</b>, study and research plan 800 characters, 2 recommendation letters, 3–5 minute self-introduction video, PhD publications required, medical form, financial guarantee) · application fee 800 RMB (non-refundable) · tuition <b>master's Chinese 35,000, English 40,000; PhD Chinese 38,000, English 45,000 RMB a year</b> · dormitory double 4,000 RMB a year · enrolling international students since 1995 · 10 ESI top 1% disciplines (Clinical Medicine top 1‰) · Chinese Government Scholarship"),
 dict(slug="nuist-grad-2027", cafe=205, order=205, date="2027-04-30",
      ko_rot="남경정보공정대 2027 대학원", zh_rot="南京信息工程大学 2027 研究生", en_rot="NUIST 2027 Graduate",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="남경정보공정대 2027 국제학생 석·박사(2027-04-30 마감·장학금·자비 동일·정원 차면 조기 마감·2027년 9월 입학·석 48개 전공(★ 22개 중·영 수업)·박 29개 전공(전원 중·영 수업)·석 3년(일부 2년·3년/2년)·박 4년·중문 HSK 5급·영문 TOEFL iBT 80·IELTS 6.0·Duolingo 100·석 35세·박 40세 이하·박사 지도교수 동의 수령함 필수·서류 12~13종(연구계획 1,000자·추천서 2통·체검 6개월·무범죄·예금 증명)·신청비 500위안 불환·보험 600·학비 석 20,000·박 25,000위안/년·기숙 2인실 2,500~3,000·1인실 4,000위안/년·룽산장학금 A류·WMO 장학금·CSC 고수평 2027-02-15(10300)·1960년 남경기상학원·대기과학 쌍일류 A+)",
      zh="南京信息工程大学 2027 年国际学生硕士·博士（2027-04-30 截止·奖学金·自费同日·额满提前截止·2027 年 9 月入学·硕士 48 个专业（★ 22 个中英文授课）·博士 29 个专业（全部中英文授课）·硕士 3 年（部分 2 年·3 年/2 年）·博士 4 年·中文 HSK 5 级·英文 TOEFL iBT 80·IELTS 6.0·Duolingo 100·硕士 35 岁·博士 40 岁以下·博士须导师同意接收函·材料 12~13 项（研究计划 1,000 字·推荐信 2 封·体检表 6 个月·无犯罪记录·存款证明）·申请费 500 元不退·保险 600·学费 硕士 20,000·博士 25,000 元/年·宿舍 2 人间 2,500~3,000·1 人间 4,000 元/年·龙山奖学金 A 类·WMO 奖学金·CSC 高水平 2027-02-15（10300）·1960 年南京气象学院·大气科学 双一流 A+）",
      en="NUIST 2027 international master's and PhD (deadline 30 April 2027 · scholarship and self-funded on the same date, closes early when full · entry September 2027 · 48 master's majors (22 ★ taught in Chinese and English) · 29 PhD majors (all taught in Chinese and English) · master's 3 years (some 2 or 3/2 years) · PhD 4 years · Chinese HSK Level 5 · English TOEFL iBT 80, IELTS 6.0, Duolingo 100 · master's under 35, PhD under 40 · PhD requires supervisor acceptance letter · 12–13 documents (research plan 1,000 characters, 2 recommendation letters, medical form 6 months, non-criminal record, bank deposit proof) · application fee 500 RMB non-refundable · insurance 600 · tuition master's 20,000, PhD 25,000 RMB a year · dormitory double 2,500–3,000, single 4,000 RMB a year · Longshan Scholarship Category A · WMO Scholarship · CSC High-Level 15 February 2027 (10300) · 1960 Nanjing Institute of Meteorology · Atmospheric Sciences Double First-Class A+)",
      ko_note="<b>2027-04-30 마감</b>(장학금·자비 동일·정원 차면 조기 마감)·2027년 9월 입학 · <b>석 48개 전공(★ 22개 중·영 수업)·박 29개 전공(전원 중·영 수업)</b>·석 3년(일부 2년·3년/2년)·박 4년 · <b>중문 HSK 5급 / 영문 TOEFL iBT 80·IELTS 6.0·Duolingo 100</b>·석 35세·박 40세 이하·<b>박사 지도교수 동의 수령함 필수</b> · 서류 12~13종(연구계획 1,000자·추천서 2통·체검 6개월·무범죄·예금 증명) · 신청비 500위안(불환)·보험 600·학비 <b>석 20,000·박 25,000위안/년</b>·기숙 2인실 2,500~3,000·1인실 4,000위안/년 · 룽산장학금 A류·WMO 장학금·CSC 고수평 2027-02-15(10300)",
      zh_note="<b>2027-04-30 截止</b>（奖学金·自费同日·额满提前截止）·2027 年 9 月入学 · <b>硕士 48 个专业（★ 22 个中英文授课）·博士 29 个专业（全部中英文授课）</b>·硕士 3 年（部分 2 年·3 年/2 年）·博士 4 年 · <b>中文 HSK 5 级 / 英文 TOEFL iBT 80·IELTS 6.0·Duolingo 100</b>·硕士 35 岁·博士 40 岁以下·<b>博士须导师同意接收函</b> · 材料 12~13 项（研究计划 1,000 字·推荐信 2 封·体检表 6 个月·无犯罪记录·存款证明） · 申请费 500 元（不退）·保险 600·学费 <b>硕士 20,000·博士 25,000 元/年</b>·宿舍 2 人间 2,500~3,000·1 人间 4,000 元/年 · 龙山奖学金 A 类·WMO 奖学金·CSC 高水平 2027-02-15（10300）",
      en_note="<b>Deadline 30 April 2027</b> (scholarship and self-funded same date, closes early when full) · entry September 2027 · <b>48 master's majors (22 ★ taught in Chinese and English); 29 PhD majors (all taught in Chinese and English)</b> · master's 3 years (some 2 or 3/2 years), PhD 4 years · <b>Chinese HSK Level 5 / English TOEFL iBT 80, IELTS 6.0, Duolingo 100</b> · master's under 35, PhD under 40 · <b>PhD requires supervisor acceptance letter</b> · 12–13 documents (research plan 1,000 characters, 2 recommendation letters, medical form 6 months, non-criminal record, deposit proof) · application fee 500 RMB (non-refundable) · insurance 600 · tuition <b>master's 20,000, PhD 25,000 RMB a year</b> · dormitory double 2,500–3,000, single 4,000 RMB a year · Longshan Scholarship Category A · WMO Scholarship · CSC High-Level 15 February 2027 (10300)"),
 dict(slug="sicau-grad-2027", cafe=206, order=206, date="2027-05-31",
      ko_rot="사천농업대 2027 대학원", zh_rot="四川农业大学 2027 研究生", en_rot="Sichuan Agricultural University 2027 Graduate",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="사천농업대 2027 국제학생 석·박사(석 30명·박 40명·2026-12-01~2027-05-31·2027년 9월 입학·석 3년(최장 4년)·박 4년(최장 6년)·지도교수 먼저 연락·수령 의향서·연구계획 지도교수 서명·중문 HSK 5급·영문 IELTS 6.0·TOEFL iBT 80·Duolingo 110·석 35세·박 40세 이하·서류 12종(체검 6개월·무범죄 6개월·예금 3만 위안 이상·추천서 2통)·지원비 600위안(약 90달러) 불환·학비 석 16,000·박 20,000위안/년·기숙 2인실 3,300·4인실 1,200위안/년·보험 800·거류허가 400·1906년·211·쌍일류(작물학)·ESI 1‰ 2개·중국정부·쓰촨성·청두시·학교 장학금)",
      zh="四川农业大学 2027 年国际学生硕士·博士（硕士 30 人·博士 40 人·2026-12-01~2027-05-31·2027 年 9 月入学·硕士 3 年（最长 4 年）·博士 4 年（最长 6 年）·先联系导师·接收意向书·研究计划导师签名·中文 HSK 5 级·英文 IELTS 6.0·TOEFL iBT 80·Duolingo 110·硕士 35 岁·博士 40 岁以下·材料 12 项（体检表 6 个月·无犯罪记录 6 个月·存款 3 万元以上·推荐信 2 封）·申请费 600 元（约 90 美元）不退·学费 硕士 16,000·博士 20,000 元/年·宿舍 2 人间 3,300·4 人间 1,200 元/年·保险 800·居留许可 400·1906 年·211·双一流（作物学）·ESI 前 1‰ 2 个·中国政府·四川省·成都市·学校奖学金）",
      en="Sichuan Agricultural University 2027 international master's and PhD (30 master's places, 40 PhD places · 1 December 2026 – 31 May 2027 · entry September 2027 · master's 3 years (max 4) · PhD 4 years (max 6) · contact supervisor first, acceptance intent letter, research plan signed by supervisor · Chinese HSK Level 5 · English IELTS 6.0, TOEFL iBT 80, Duolingo 110 · master's under 35, PhD under 40 · 12 documents (medical form 6 months, non-criminal record 6 months, deposit 30,000+ RMB, 2 recommendation letters) · application fee 600 RMB (about 90 USD) non-refundable · tuition master's 16,000, PhD 20,000 RMB a year · dormitory double 3,300, four-bed 1,200 RMB a year · insurance 800 · residence permit 400 · founded 1906 · Project 211 · Double First-Class (Crop Science) · 2 ESI top 1‰ disciplines · Chinese Government, Sichuan, Chengdu and university scholarships)",
      ko_note="<b>석 30명·박 40명</b>·<b>2026-12-01~2027-05-31</b>·2027년 9월 입학 · <b>석 3년(최장 4년)·박 4년(최장 6년)</b>·<b>지도교수 먼저 연락·수령 의향서·연구계획 지도교수 서명</b> · <b>중문 HSK 5급 / 영문 IELTS 6.0·TOEFL iBT 80·Duolingo 110</b>·석 35세·박 40세 이하 · 서류 12종(체검 6개월·무범죄 6개월·예금 3만 위안 이상·추천서 2통) · 지원비 600위안(약 90달러·불환)·학비 <b>석 16,000·박 20,000위안/년</b>·기숙 2인실 3,300·4인실 1,200위안/년·보험 800·거류허가 400 · 1906년·211·쌍일류(작물학)·ESI 1‰ 2개·중국정부·쓰촨성·청두시·학교 장학금",
      zh_note="<b>硕士 30 人·博士 40 人</b>·<b>2026-12-01~2027-05-31</b>·2027 年 9 月入学 · <b>硕士 3 年（最长 4 年）·博士 4 年（最长 6 年）</b>·<b>先联系导师·接收意向书·研究计划导师签名</b> · <b>中文 HSK 5 级 / 英文 IELTS 6.0·TOEFL iBT 80·Duolingo 110</b>·硕士 35 岁·博士 40 岁以下 · 材料 12 项（体检表 6 个月·无犯罪记录 6 个月·存款 3 万元以上·推荐信 2 封） · 申请费 600 元（约 90 美元·不退）·学费 <b>硕士 16,000·博士 20,000 元/年</b>·宿舍 2 人间 3,300·4 人间 1,200 元/年·保险 800·居留许可 400 · 1906 年·211·双一流（作物学）·ESI 前 1‰ 2 个·中国政府·四川省·成都市·学校奖学金",
      en_note="<b>30 master's and 40 PhD places</b> · <b>1 December 2026 – 31 May 2027</b> · entry September 2027 · <b>master's 3 years (max 4), PhD 4 years (max 6)</b> · <b>contact supervisor first, acceptance intent letter, research plan signed by supervisor</b> · <b>Chinese HSK Level 5 / English IELTS 6.0, TOEFL iBT 80, Duolingo 110</b> · master's under 35, PhD under 40 · 12 documents (medical form 6 months, non-criminal record 6 months, deposit 30,000+ RMB, 2 recommendation letters) · application fee 600 RMB (about 90 USD, non-refundable) · tuition <b>master's 16,000, PhD 20,000 RMB a year</b> · dormitory double 3,300, four-bed 1,200 RMB a year · insurance 800 · residence permit 400 · founded 1906 · Project 211 · Double First-Class (Crop Science) · 2 ESI top 1‰ disciplines · Chinese Government, Sichuan, Chengdu and university scholarships"),
 dict(slug="dlufl-grad-2027", cafe=207, order=207, date="2027-05-31",
      ko_rot="대련외대 2027 대학원", zh_rot="大连外国语大学 2027 研究生", en_rot="Dalian University of Foreign Languages 2027 Graduate",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="대련외대 2027 외국인 유학생 석사(매년 9월 개학·등록 마감 매년 5월 말·국제중문교육 전공석사 HSK 5급 180+HSKK 중급 50·기타 석사 전공 HSK 6급 180·학부 졸업·비중국 국적·서류 심사→면접→합격·서류 10종(학습·연구계획 800자·추천서 2통·HSK·HSKK·체격검사 기록·사진 6장 35×45mm)·등록비 400위안(첫 학년만)·학비 25,100위안/년·보험 등록 전 가입 필수·1964년·랴오닝성 성립·18개 외국어·한학원 1985년·70개국 1,500명·CSC·국제중문교사·랴오닝성 정부장학금·교육부 유학 품질 인증)",
      zh="大连外国语大学 2027 年外国留学生硕士（每年 9 月开学·注册截止每年 5 月底·国际中文教育专业硕士 HSK 5 级 180+HSKK 中级 50·其他硕士专业 HSK 6 级 180·本科毕业·非中国国籍·材料审核→面试→录取·材料 10 项（学习·研究计划 800 字·推荐信 2 封·HSK·HSKK·体格检查记录·照片 6 张 35×45mm）·注册费 400 元（仅第一学年）·学费 25,100 元/年·保险注册前必保·1964 年·辽宁省省属·18 个外语语种·汉学院 1985 年·70 国 1,500 名·CSC·国际中文教师·辽宁省政府奖学金·教育部留学质量认证）",
      en="Dalian University of Foreign Languages 2027 master's for international students (classes start each September · registration closes at the end of May · International Chinese Language Education HSK Level 5 180 plus HSKK Intermediate 50 · other master's HSK Level 6 180 · bachelor's degree · non-Chinese nationality · document review → interview → admission · 10 documents (study and research plan 800 characters, 2 recommendation letters, HSK, HSKK, medical examination record, 6 photos 35×45mm) · registration fee 400 RMB (first year only) · tuition 25,100 RMB a year · insurance compulsory before registration · 1964 · Liaoning provincial · 18 foreign languages · College of Chinese Studies 1985 · 70 countries, 1,500 students · CSC, International Chinese Language Teachers and Liaoning scholarships · MOE study-in-China quality accreditation)",
      ko_note="<b>매년 9월 개학·등록 마감 매년 5월 말</b> · <b>국제중문교육 전공석사 HSK 5급 180 + HSKK 중급 50 / 기타 석사 전공 HSK 6급 180</b>·학부 졸업·비중국 국적 · 서류 심사 → 학교 면접 → 합격 · 서류 10종(학습·연구계획 800자·추천서 2통·HSK·HSKK·체격검사 기록·사진 6장 35×45mm) · 등록비 400위안(첫 학년만)·학비 <b>25,100위안/년</b>·보험 등록 전 가입 필수 · 1964년·랴오닝성 성립·18개 외국어·한학원 1985년·70개국 약 1,500명·CSC·국제중문교사·랴오닝성 정부장학금·교육부 유학 품질 인증",
      zh_note="<b>每年 9 月开学·注册截止每年 5 月底</b> · <b>国际中文教育专业硕士 HSK 5 级 180 + HSKK 中级 50 / 其他硕士专业 HSK 6 级 180</b>·本科毕业·非中国国籍 · 材料审核 → 学校面试 → 录取 · 材料 10 项（学习·研究计划 800 字·推荐信 2 封·HSK·HSKK·体格检查记录·照片 6 张 35×45mm） · 注册费 400 元（仅第一学年）·学费 <b>25,100 元/年</b>·保险注册前必保 · 1964 年·辽宁省省属·18 个外语语种·汉学院 1985 年·70 国约 1,500 名·CSC·国际中文教师·辽宁省政府奖学金·教育部留学质量认证",
      en_note="<b>Classes start each September; registration closes at the end of May</b> · <b>International Chinese Language Education HSK Level 5 180 + HSKK Intermediate 50 / other master's HSK Level 6 180</b> · bachelor's degree, non-Chinese nationality · document review → university interview → admission · 10 documents (study and research plan 800 characters, 2 recommendation letters, HSK, HSKK, medical examination record, 6 photos 35×45mm) · registration fee 400 RMB (first year only) · tuition <b>25,100 RMB a year</b> · insurance compulsory before registration · 1964 · Liaoning provincial · 18 foreign languages · College of Chinese Studies 1985 · 70 countries, about 1,500 students · CSC, International Chinese Language Teachers and Liaoning scholarships · MOE study-in-China quality accreditation"),
 dict(slug="sspu-grad-2027", cafe=208, order=208, date="2027-07-31",
      ko_rot="상해제2공업대 2027 대학원", zh_rot="上海第二工业大学 2027 研究生", en_rot="Shanghai Polytechnic University 2027 Graduate",
      ko_date="2027년 7월 31일", zh_date="2027年7月31日", en_date="31 July 2027",
      ko="상해제2공업대 2027 국제학생 석사(2027-07-31 마감·2027년 가을 학기·6개 전공 전부 전문석사·국제비즈니스·국제중문교육 2.5년·전자정보·자원과 환경·재료와 화공·에너지 동력 3년·중문 HSK 5급·영문 IELTS 6.0·영어 모국어 면제·서류 10종(추천서 2통 부교수 이상·개인 진술·자기소개 영상·경제 보증·무범죄 기록 증명)·신청비 600위안 불환·학비 문과·관리 25,000·이과·공과 29,000·예술 34,000위안/년·기숙 교내 유학생 아파트 2인실 40위안/침대/일·보험 800위안/년·1960년·상하이 푸둥 진차오·공학·화학·재료과학 ESI 1%·입학 통지서·JW202)",
      zh="上海第二工业大学 2027 年国际学生硕士（2027-07-31 截止·2027 年秋季学期·6 个专业全部专业学位·国际商务·国际中文教育 2.5 年·电子与信息·资源与环境·材料与化工·能源动力 3 年·中文 HSK 5 级·英文 IELTS 6.0·英语母语免·材料 10 项（推荐信 2 封副教授以上·个人陈述·自我介绍视频·经济担保·无犯罪记录证明）·申请费 600 元不退·学费 文科·管理 25,000·理工科 29,000·艺术 34,000 元/年·宿舍 校内留学生公寓 2 人间 40 元/床/天·保险 800 元/年·1960 年·上海浦东金桥·工程·化学·材料科学 ESI 前 1%·入学通知书·JW202）",
      en="Shanghai Polytechnic University 2027 international master's (deadline 31 July 2027 · autumn semester 2027 · 6 majors, all professional degrees · International Business and International Chinese Language Education 2.5 years · Electronic Information, Resources and Environment, Materials and Chemical Engineering, Energy and Power 3 years · Chinese HSK Level 5 · English IELTS 6.0 · native English exempt · 10 documents (2 recommendation letters from associate professors or above, personal statement, self-introduction video, financial guarantee, non-criminal record certificate) · application fee 600 RMB non-refundable · tuition humanities and management 25,000, science and engineering 29,000, arts 34,000 RMB a year · dormitory on-campus apartment double room 40 RMB per bed per day · insurance 800 RMB a year · 1960 · Jinqiao, Pudong, Shanghai · Engineering, Chemistry and Materials Science ESI top 1% · admission letter and JW202)",
      ko_note="<b>2027-07-31 마감</b>·2027년 가을 학기 · <b>6개 전공 전부 전문석사</b>·국제비즈니스·국제중문교육 2.5년 · 전자정보·자원과 환경·재료와 화공·에너지 동력 3년 · <b>중문 HSK 5급 / 영문 IELTS 6.0</b>·영어 모국어 면제 · 서류 10종(추천서 2통 부교수 이상·개인 진술·자기소개 영상·경제 보증·무범죄 기록 증명) · 신청비 600위안(불환)·학비 <b>문과·관리 25,000·이과·공과 29,000·예술 34,000위안/년</b>·기숙 2인실 40위안/침대/일·보험 800위안/년 · 1960년·상하이 푸둥 진차오·공학·화학·재료과학 ESI 1%",
      zh_note="<b>2027-07-31 截止</b>·2027 年秋季学期 · <b>6 个专业全部专业学位</b>·国际商务·国际中文教育 2.5 年 · 电子与信息·资源与环境·材料与化工·能源动力 3 年 · <b>中文 HSK 5 级 / 英文 IELTS 6.0</b>·英语母语免 · 材料 10 项（推荐信 2 封副教授以上·个人陈述·自我介绍视频·经济担保·无犯罪记录证明） · 申请费 600 元（不退）·学费 <b>文科·管理 25,000·理工科 29,000·艺术 34,000 元/年</b>·宿舍 2 人间 40 元/床/天·保险 800 元/年 · 1960 年·上海浦东金桥·工程·化学·材料科学 ESI 前 1%",
      en_note="<b>Deadline 31 July 2027</b> · autumn semester 2027 · <b>6 majors, all professional degrees</b> · International Business and International Chinese Language Education 2.5 years · Electronic Information, Resources and Environment, Materials and Chemical Engineering, Energy and Power 3 years · <b>Chinese HSK Level 5 / English IELTS 6.0</b> · native English exempt · 10 documents (2 recommendation letters from associate professors or above, personal statement, self-introduction video, financial guarantee, non-criminal record certificate) · application fee 600 RMB (non-refundable) · tuition <b>humanities and management 25,000, science and engineering 29,000, arts 34,000 RMB a year</b> · dormitory double 40 RMB per bed per day · insurance 800 RMB a year · 1960 · Jinqiao, Pudong, Shanghai · Engineering, Chemistry and Materials Science ESI top 1%"),
 dict(slug="sufe-phd-2027", cafe=209, order=209, date="2027-05-31",
      ko_rot="상해재경대 2027 박사", zh_rot="上海财经大学 2027 博士", en_rot="SUFE 2027 PhD",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="상해재경대 2027 국제학생 박사(2026-12-01~2027-05-31·2027년 가을 학기·전일제 3~4년 연구형·중문·영문 수업·18~45세·석사 학위(석사 졸업예정자 포함)·중문 HSK 5급 180·영문 영어 모국어 또는 IELTS 6.5·TOEFL(컴퓨터) 80·Duolingo 110·성적 2년 유효·서류 13항목(연구계획 800~1,000자·추천서 2통·무범죄 6개월·경제 보증·체검—장학금 신청자·지도교수 수령함—중문 수업 신청자·여권 2028-01-31 이후)·신청비 중문 830·영문 1,660위안 불환(본교 졸업생 면제)·학비 학기 20,000~25,000위안·재학 확인 2027-06-20 전·학비 납부 2027-06-30 23:59·네트워크 면접·CSC 고수평·1917년·211·쌍일류(응용경제학))",
      zh="上海财经大学 2027 年国际学生博士（2026-12-01~2027-05-31·2027 年秋季学期·全日制 3~4 年研究型·中文·英文授课·18~45 周岁·硕士学位（含应届）·中文 HSK 5 级 180·英文 英语母语或 IELTS 6.5·TOEFL（机考）80·Duolingo 110·成绩 2 年有效·材料 13 项（学习·研究计划 800~1,000 字·推荐信 2 封·无犯罪记录 6 个月内·经济担保·外国人体格检查表—奖学金申请者·导师接收函—中文授课申请者·护照 2028-01-31 以后）·申请费 中文 830·英文 1,660 元不退（本校毕业生免）·学费 学期 20,000~25,000 元·2027-06-20 前确认入学·学费缴纳 2027-06-30 23:59·网络面试·CSC 高水平·1917 年·211·双一流（应用经济学））",
      en="Shanghai University of Finance and Economics 2027 international PhD (1 December 2026 – 31 May 2027 · autumn semester 2027 · full-time 3–4 year research degree · Chinese and English taught · aged 18–45 · master's degree (including final-year students) · Chinese HSK Level 5 180 · English native or IELTS 6.5, TOEFL (computer) 80, Duolingo 110 · scores valid 2 years · 13 documents (study and research plan 800–1,000 characters, 2 recommendation letters, non-criminal record within 6 months, financial guarantee, Foreigner Physical Examination Form for scholarship applicants, supervisor acceptance letter for Chinese-taught applicants, passport valid after 31 January 2028) · application fee Chinese 830, English 1,660 RMB non-refundable (SUFE graduates exempt) · tuition 20,000–25,000 RMB per semester · confirm enrolment by 20 June 2027 · tuition due 30 June 2027, 23:59 · online interview · CSC High-Level · 1917 · Project 211 · Double First-Class (Applied Economics))",
      ko_note="<b>2026-12-01~2027-05-31 마감</b>·2027년 가을 학기 · <b>전일제 3~4년 연구형 박사</b>·중문·영문 수업·18~45세·석사 학위(석사 졸업예정자 포함) · <b>중문 HSK 5급 180 / 영문 영어 모국어 또는 IELTS 6.5·TOEFL(컴퓨터) 80·Duolingo 110</b>·성적 2년 유효 · 서류 13항목(연구계획 800~1,000자·추천서 2통·무범죄 6개월·경제 보증·체검—장학금 신청자·지도교수 수령함—중문 수업 신청자·여권 2028-01-31 이후) · 신청비 중문 830·영문 1,660위안(불환·본교 졸업생 면제)·학비 <b>학기 20,000~25,000위안</b>·<b>재학 확인 2027-06-20 전</b>·학비 납부 2027-06-30 23:59·네트워크 면접·CSC 고수평·1917년·211·쌍일류(응용경제학)",
      zh_note="<b>2026-12-01~2027-05-31 截止</b>·2027 年秋季学期 · <b>全日制 3~4 年研究型博士</b>·中文·英文授课·18~45 周岁·硕士学位（含应届） · <b>中文 HSK 5 级 180 / 英文 英语母语或 IELTS 6.5·TOEFL（机考）80·Duolingo 110</b>·成绩 2 年有效 · 材料 13 项（学习·研究计划 800~1,000 字·推荐信 2 封·无犯罪记录 6 个月内·经济担保·外国人体格检查表—奖学金申请者·导师接收函—中文授课申请者·护照 2028-01-31 以后） · 申请费 中文 830·英文 1,660 元（不退·本校毕业生免）·学费 <b>学期 20,000~25,000 元</b>·<b>2027-06-20 前在线确认入学</b>·学费缴纳 2027-06-30 23:59·网络面试·CSC 高水平·1917 年·211·双一流（应用经济学）",
      en_note="<b>Deadline 31 May 2027 (applications from 1 December 2026)</b> · autumn semester 2027 · <b>full-time 3–4 year research PhD</b> · Chinese and English taught · aged 18–45 · master's degree (including final-year students) · <b>Chinese HSK Level 5 180 / English native or IELTS 6.5, TOEFL (computer) 80, Duolingo 110</b> · scores valid 2 years · 13 documents (study and research plan 800–1,000 characters, 2 recommendation letters, non-criminal record within 6 months, financial guarantee, Foreigner Physical Examination Form for scholarship applicants, supervisor acceptance letter for Chinese-taught applicants, passport valid after 31 January 2028) · application fee Chinese 830, English 1,660 RMB (non-refundable, SUFE graduates exempt) · tuition <b>20,000–25,000 RMB per semester</b> · <b>confirm enrolment online by 20 June 2027</b> · tuition due 30 June 2027, 23:59 · online interview · CSC High-Level · 1917 · Project 211 · Double First-Class (Applied Economics)"),
]

SHORT = {
    'fjmu-grad-2027': ('복건의과대 대학원', '福建医科大学 研究生', 'Fujian Medical University Graduate'),
    'nuist-grad-2027': ('남경정보공정대 대학원', '南京信息工程大学 研究生', 'NUIST Graduate'),
    'sicau-grad-2027': ('사천농업대 대학원', '四川农业大学 研究生', 'Sichuan Agricultural University Graduate'),
    'dlufl-grad-2027': ('대련외대 대학원', '大连外国语大学 研究生', 'Dalian University of Foreign Languages Graduate'),
    'sspu-grad-2027': ('상해제2공업대 대학원', '上海第二工业大学 研究生', 'Shanghai Polytechnic University Graduate'),
    'sufe-phd-2027': ('상해재경대 박사', '上海财经大学 博士', 'SUFE PhD'),
}

DATED = sorted(S, key=lambda x: x['order'])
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
    slugs = {it.get('slug') for it in d['items']}
    add = []
    for s in DATED:
        if s['slug'] in slugs:
            continue
        k, z, e = SHORT[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-28d'
        d['updated'] = '2026-12-28 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
