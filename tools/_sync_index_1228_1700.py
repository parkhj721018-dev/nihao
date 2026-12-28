# -*- coding: utf-8 -*-
"""2026-12-28 17:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/199~203) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
V6Iw/202(상하이이공대 자비 석·박사)는 카페 글에 자비 마감일이 없어(학교 온라인 페이지 공지)
rot·마감 배너에서는 빼고 표 행은 '마감일 미정'으로 넣는다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="sisu-grad-2027", cafe=199, order=199, date="2027-04-30",
      ko_rot="상하이외대 2027 대학원", zh_rot="上海外国语大学 2027 研究生", en_rot="Shanghai International Studies University 2027 Graduate",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="상하이외대 2027 국제학생 석·박사(자비 2027-04-30 마감·상하이시 정부장학금 2027-03-31 마감·CSC B류 2026-11-22 마감·2027년 9월 입학·전일제·석사 학술 3년·전문 2년(일부 3년)·전영문 석사 2년·박사 4년·석사 학술·전문(조선어 구역 포함)·전영문 7개·박사 학술 25개·전문 1·전영문 2개·1인 1개 전공·만 55세 이하·중문 HSK 5급 180(석 2년·박 1년 중국어 학습 증명 대체)·영문 IELTS 6.0·입학시험 3월 하순~6월 상순 필기·구술·서류 9종(개인 진술 1,000자·논문 목록·추천서 2통·체검·무범죄·여권)·박사 지도교수 수락서 필수·지원비 800위안(130달러·불환)·학비 석 학술 23,000·영문 26,000·전문 26,000~104,000·박 28,000위안/년·1949년 12월 신중국 첫 외국어 대학·교육부 직속 211·훙커우·쑹장 캠퍼스·상하이시 정부장학금·CSC)",
      zh="上海外国语大学 2027 年国际学生硕士·博士（自费 2027-04-30 截止·上海市政府奖学金 2027-03-31 截止·CSC B 类 2026-11-22 已截止·2027 年 9 月入学·全日制·硕士学术 3 年·专业 2 年（部分 3 年）·全英文硕士 2 年·博士 4 年·硕士学术·专业学位（含朝鲜语口译）·全英文硕士 7 个·博士学术 25 个·专业 1·全英文 2 个·每人限报 1 个专业·年满 55 周岁以下·中文 HSK 5 级 180（硕士 2 年·博士 1 年中文学习证明可替代）·英文 IELTS 6.0·入学考试 3 月下旬~6 月上旬 笔试·口试·材料 9 项（个人陈述 1,000 字·论文目录·推荐信 2 封·体检记录·无犯罪记录·护照）·博士导师接收函必备·申请费 800 元（130 美元·不退）·学费 硕士学术 23,000·英文 26,000·专业学位 26,000~104,000·博士 28,000 元/年·1949 年 12 月 新中国第一所外语高等学府·教育部直属 211·虹口·松江校区·上海市政府奖学金·CSC）",
      en="Shanghai International Studies University 2027 international master's and PhD (self-funded deadline 30 April 2027 · Shanghai municipal scholarship 31 March 2027 · CSC Type B closed 22 November 2026 · entry September 2027 · full-time · master's academic 3 years, professional 2 years (some 3), full-English master's 2 years · PhD 4 years · master's academic and professional degrees (including Korean interpreting) · 7 full-English master's · PhD 25 academic, 1 professional, 2 full-English · one major per applicant · aged 55 or under · Chinese HSK Level 5 180 (master's may substitute 2 years, PhD 1 year of Chinese study) · English IELTS 6.0 · entrance examination late March – early June, written and oral · 9 documents (personal statement about 1,000 characters, publication list, 2 recommendation letters, medical record, non-criminal record, passport) · PhD supervisor acceptance letter required · application fee 800 RMB (130 USD, non-refundable) · tuition master's academic 23,000, English 26,000, professional 26,000–104,000, PhD 28,000 RMB a year · December 1949, New China's first foreign language university · 211 under the Ministry of Education · Hongkou and Songjiang campuses · Shanghai municipal scholarship · CSC)",
      ko_note="<b>자비 2027-04-30 마감</b>·상하이시 정부장학금 2027-03-31·CSC B류 2026-11-22 마감 · <b>석사 학술 3년·전문 2년(일부 3년)·전영문 2년·박사 4년</b>·1인 1개 전공·만 55세 이하 · <b>중문 HSK 5급 180 / 영문 IELTS 6.0</b>·입학시험 3월 하순~6월 상순 필기·구술 · 서류 9종(개인 진술 1,000자·논문 목록·추천서 2통·체검·무범죄)·<b>박사 지도교수 수락서 필수</b> · 지원비 800위안(130달러·불환)·학비 <b>석 학술 23,000·영문 26,000·전문 26,000~104,000·박 28,000위안/년</b> · 상하이시 정부장학금·CSC",
      zh_note="<b>自费 2027-04-30 截止</b>·上海市政府奖学金 2027-03-31·CSC B 类 2026-11-22 已截止 · <b>硕士学术 3 年·专业 2 年（部分 3 年）·全英文 2 年·博士 4 年</b>·每人限报 1 个专业·年满 55 周岁以下 · <b>中文 HSK 5 级 180 / 英文 IELTS 6.0</b>·入学考试 3 月下旬~6 月上旬 笔试·口试 · 材料 9 项（个人陈述 1,000 字·论文目录·推荐信 2 封·体检记录·无犯罪记录）·<b>博士导师接收函必备</b> · 申请费 800 元（130 美元·不退）·学费 <b>硕士学术 23,000·英文 26,000·专业 26,000~104,000·博士 28,000 元/年</b> · 上海市政府奖学金·CSC",
      en_note="<b>Self-funded deadline 30 April 2027</b> · Shanghai municipal scholarship 31 March · CSC Type B closed 22 November · <b>master's academic 3 years, professional 2 years (some 3), full-English 2 years, PhD 4 years</b> · one major per applicant · aged 55 or under · <b>Chinese HSK Level 5 180 / English IELTS 6.0</b> · entrance examination late March – early June, written and oral · 9 documents (personal statement about 1,000 characters, publication list, 2 recommendation letters, medical record, non-criminal record) · <b>PhD supervisor acceptance letter required</b> · application fee 800 RMB (130 USD, non-refundable) · tuition <b>master's academic 23,000, English 26,000, professional 26,000–104,000, PhD 28,000 RMB a year</b> · Shanghai municipal scholarship · CSC"),
 dict(slug="shou-grad-2027", cafe=200, order=200, date="2027-05-30",
      ko_rot="상하이해양대 2027 대학원", zh_rot="上海海洋大学 2027 研究生", en_rot="Shanghai Ocean University 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="상하이해양대 2027 국제학생 석·박사(자비 2027-05-30 마감·석·박 장학금 2027-02-01 마감·린강 캠퍼스 2027년 9월 오프라인 개학·석 3년·11개 전공(영문 8·중문 3)·박 4년·7개 전공(전원 영문)·석 30세·박 35세 이하·박사 학술논문 1편 이상·중문 HSK 5급 180(2년 내)·영문 IELTS 6.0·TOEFL iBT 80(2년 내)·서류 12종(지도교수 사전 승인·연구계획 지도교수 전자서명·추천서 2통 2026-09-01 이후·체검 6개월+혈액검사·여권 2028-03-01 이후)·지원비 400위안 불환·보험 800·학비 석 중문 25,000·영문 31,000·박 중문 28,000·영문 35,000위안/년·기숙 2인실 6,600~10,000·1인실 13,200~20,000위안/년·CSC 10264·상하이시 정부장학금 SGS·총장장학금 SHOU-PS·1912년 장건·황염배·쌍일류 수산양식)",
      zh="上海海洋大学 2027 年国际学生硕士·博士（自费 2027-05-30 截止·硕士·博士奖学金 2027-02-01 截止·临港校区 2027 年 9 月线下开学·硕士 3 年·11 个专业（英文 8·中文 3）·博士 4 年·7 个专业（全部英文）·硕士 30 岁·博士 35 岁以下·博士学术论文 1 篇以上·中文 HSK 5 级 180（2 年内）·英文 IELTS 6.0·TOEFL iBT 80（2 年内）·材料 12 项（导师预审同意·研究计划导师电子签名·推荐信 2 封 2026-09-01 以后·体检表 6 个月+血液检查·护照 2028-03-01 以后）·申请费 400 元不退·保险 800·学费 硕士 中文 25,000·英文 31,000·博士 中文 28,000·英文 35,000 元/年·宿舍 2 人间 6,600~10,000·1 人间 13,200~20,000 元/年·CSC 10264·上海市政府奖学金 SGS·校长奖学金 SHOU-PS·1912 年 张謇·黄炎培·双一流 水产养殖）",
      en="Shanghai Ocean University 2027 international master's and PhD (self-funded deadline 30 May 2027 · master's and PhD scholarships 1 February 2027 · Lingang campus, offline start September 2027 · master's 3 years, 11 majors (8 English, 3 Chinese) · PhD 4 years, 7 majors (all English) · master's under 30, PhD under 35 · PhD at least 1 academic paper · Chinese HSK Level 5 180 (within 2 years) · English IELTS 6.0, TOEFL iBT 80 (within 2 years) · 12 documents (supervisor pre-approval, research plan with supervisor e-signature, 2 recommendation letters after 1 September 2026, medical form 6 months plus blood test, passport after 1 March 2028) · application fee 400 RMB non-refundable · insurance 800 · tuition master's Chinese 25,000, English 31,000, PhD Chinese 28,000, English 35,000 RMB a year · dormitory double 6,600–10,000, single 13,200–20,000 RMB a year · CSC 10264 · Shanghai municipal scholarship SGS · President's scholarship SHOU-PS · 1912 Zhang Jian and Huang Yanpei · Double First-Class aquaculture)",
      ko_note="<b>자비 2027-05-30 마감</b>·<b>석·박 장학금 2027-02-01 마감</b>·2027년 9월 린강 캠퍼스 오프라인 개학(신입생 유예 없음) · <b>석 3년·11개 전공(영문 8·중문 3)·박 4년·7개 전공(전원 영문)</b>·석 30세·박 35세 이하·<b>박사 학술논문 1편 이상</b> · <b>중문 HSK 5급 180 / 영문 IELTS 6.0·TOEFL iBT 80</b>(2년 내) · 서류 12종(지도교수 사전 승인·연구계획 지도교수 전자서명·추천서 2통 2026-09-01 이후·체검 6개월+혈액검사·여권 2028-03-01 이후) · 지원비 400위안(불환)·보험 800·학비 <b>석 중문 25,000·영문 31,000·박 중문 28,000·영문 35,000위안/년</b>·기숙 2인실 6,600~10,000·1인실 13,200~20,000위안/년 · CSC(10264)·상하이시 정부장학금(SGS)·총장장학금(SHOU-PS)",
      zh_note="<b>自费 2027-05-30 截止</b>·<b>硕士·博士奖学金 2027-02-01 截止</b>·2027 年 9 月临港校区线下开学（新生不保留学籍） · <b>硕士 3 年·11 个专业（英文 8·中文 3）·博士 4 年·7 个专业（全部英文）</b>·硕士 30 岁·博士 35 岁以下·<b>博士学术论文 1 篇以上</b> · <b>中文 HSK 5 级 180 / 英文 IELTS 6.0·TOEFL iBT 80</b>（2 年内） · 材料 12 项（导师预审同意·研究计划导师电子签名·推荐信 2 封 2026-09-01 以后·体检表 6 个月+血液检查·护照 2028-03-01 以后） · 申请费 400 元（不退）·保险 800·学费 <b>硕士 中文 25,000·英文 31,000·博士 中文 28,000·英文 35,000 元/年</b>·宿舍 2 人间 6,600~10,000·1 人间 13,200~20,000 元/年 · CSC（10264）·上海市政府奖学金（SGS）·校长奖学金（SHOU-PS）",
      en_note="<b>Self-funded deadline 30 May 2027</b> · <b>master's and PhD scholarships 1 February 2027</b> · Lingang campus, offline start September 2027 (no deferral) · <b>master's 3 years, 11 majors (8 English, 3 Chinese); PhD 4 years, 7 majors (all English)</b> · master's under 30, PhD under 35 · <b>PhD at least 1 academic paper</b> · <b>Chinese HSK Level 5 180 / English IELTS 6.0, TOEFL iBT 80</b> (within 2 years) · 12 documents (supervisor pre-approval, research plan with supervisor e-signature, 2 recommendation letters after 1 September 2026, medical form 6 months plus blood test, passport after 1 March 2028) · application fee 400 RMB (non-refundable) · insurance 800 · tuition <b>master's Chinese 25,000, English 31,000, PhD Chinese 28,000, English 35,000 RMB a year</b> · dormitory double 6,600–10,000, single 13,200–20,000 RMB a year · CSC (10264) · Shanghai municipal scholarship (SGS) · President's scholarship (SHOU-PS)"),
 dict(slug="qut-grad-2027", cafe=201, order=201, date="2027-05-31",
      ko_rot="칭다오이공대 2027 대학원", zh_rot="青岛理工大学 2027 研究生", en_rot="Qingdao University of Technology 2027 Graduate",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="칭다오이공대 2027 국제학생 석·박사(2027-05-31 마감·2027년 가을 9월 입학·석 3년·13개 전공·박 4년·3개 전공·영문·중문 병행·중문 HSK 4급 210·영문은 모집위원회 심사(HSK 불요)·비중국 국적·석 학사·박 석사·서류 14종(자기소개 영상 3~5분·추천서 2통·자산 증명 연 2만~3만 위안·체검 6개월·무범죄·종교·안전 서약서·무범죄 증명)·지원비 400위안 불환·보험 800·기숙 2~4인실 4,500~9,000위안/년·학비 석 22,000·박 26,000위안/년·산둥성 정부장학금·칭다오이공대 장학금·조학금·1953년·황다오·스베이 캠퍼스·1996년 중국 유학생 교육 자격·토목공학 산둥성 정점학과·ESI 1% 5개)",
      zh="青岛理工大学 2027 年国际学生硕士·博士（2027-05-31 截止·2027 年秋季 9 月入学·硕士 3 年·13 个专业·博士 4 年·3 个专业·英文·中文并行·中文 HSK 4 级 210·英文 学校招生委员会审核（不需 HSK）·非中国国籍·硕士 学士·博士 硕士·材料 14 项（自我介绍视频 3~5 分钟·推荐信 2 封·资产证明 年 2 万~3 万元·体检表 6 个月·无犯罪·宗教·安全承诺书·无犯罪记录证明）·申请费 400 元不退·保险 800·宿舍 2~4 人间 4,500~9,000 元/年·学费 硕士 22,000·博士 26,000 元/年·山东省政府奖学金·青岛理工大学奖学金·助学金·1953 年·黄岛·市北校区·1996 年中国留学生教育资格·土木工程 山东省高峰学科·ESI 前 1% 5 个）",
      en="Qingdao University of Technology 2027 international master's and PhD (deadline 31 May 2027 · entry autumn September 2027 · master's 3 years, 13 majors · PhD 4 years, 3 majors · English and Chinese taught · Chinese HSK Level 4 210 · English reviewed by the admissions committee (no HSK) · non-Chinese nationality · master's: bachelor's, PhD: master's · 14 documents (3–5 minute self-introduction video, 2 recommendation letters, financial proof 20,000–30,000 RMB a year, medical form 6 months, non-criminal, religion and safety pledge, non-criminal record certificate) · application fee 400 RMB non-refundable · insurance 800 · dormitory 2–4 bed room 4,500–9,000 RMB a year · tuition master's 22,000, PhD 26,000 RMB a year · Shandong Provincial Government Scholarship · QUT scholarship and grant · 1953 · Huangdao and Shibei campuses · China international student education qualification 1996 · civil engineering a Shandong peak discipline · 5 ESI top 1% disciplines)",
      ko_note="<b>2027-05-31 마감</b>·2027년 가을(9월) 입학 · <b>석 3년·13개 전공(영문 3·영중 병행 5·중문 5)·박 4년·3개 전공</b>·<b>영문·중문 병행</b> · <b>중문 HSK 4급 210 / 영문 모집위원회 심사(HSK 불요)</b> · 서류 14종(자기소개 영상 3~5분·추천서 2통·자산 증명 연 2만~3만 위안·체검 6개월·무범죄·종교·안전 서약서·무범죄 증명) · 지원비 400위안(불환)·보험 800·기숙 2~4인실 4,500~9,000위안/년 · 학비 <b>석 22,000·박 26,000위안/년</b> · 산둥성 정부장학금·칭다오이공대 장학금·조학금",
      zh_note="<b>2027-05-31 截止</b>·2027 年秋季（9 月）入学 · <b>硕士 3 年·13 个专业（英文 3·英中并行 5·中文 5）·博士 4 年·3 个专业</b>·<b>英文·中文并行</b> · <b>中文 HSK 4 级 210 / 英文 招生委员会审核（不需 HSK）</b> · 材料 14 项（自我介绍视频 3~5 分钟·推荐信 2 封·资产证明 年 2 万~3 万元·体检表 6 个月·无犯罪·宗教·安全承诺书·无犯罪记录证明） · 申请费 400 元（不退）·保险 800·宿舍 2~4 人间 4,500~9,000 元/年 · 学费 <b>硕士 22,000·博士 26,000 元/年</b> · 山东省政府奖学金·青岛理工大学奖学金·助学金",
      en_note="<b>Deadline 31 May 2027</b> · entry autumn (September) 2027 · <b>master's 3 years, 13 majors (3 English, 5 bilingual, 5 Chinese); PhD 4 years, 3 majors</b> · <b>English and Chinese taught</b> · <b>Chinese HSK Level 4 210 / English reviewed by the admissions committee (no HSK)</b> · 14 documents (3–5 minute self-introduction video, 2 recommendation letters, financial proof 20,000–30,000 RMB a year, medical form 6 months, non-criminal, religion and safety pledge, non-criminal record certificate) · application fee 400 RMB (non-refundable) · insurance 800 · dormitory 2–4 bed room 4,500–9,000 RMB a year · tuition <b>master's 22,000, PhD 26,000 RMB a year</b> · Shandong Provincial Government Scholarship · QUT scholarship and grant"),
 dict(slug="swpu-grad-2027", cafe=203, order=203, date="2027-05-31",
      ko_rot="서남석유대 2027 대학원", zh_rot="西南石油大学 2027 研究生", en_rot="Southwest Petroleum University 2027 Graduate",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="서남석유대 2027 국제학생 석·박사(2027-05-31 마감·CSC 고수평 2027-02-26 마감·2027년 9월 입학·석 3년·영문 11개+중문 MBA·박 4년·6개 전공 전원 영문·비중국 국적·석 35세·박 40세 이하·여권 3년 이상·영어 능력 증명(TOEFL·IELTS·전 학위 영문 수업 증명·CSC 고수평 IELTS 6.0·TOEFL 80·Duolingo 120)·서류 10종(연구계획 1,500자 이상·추천서 2통·무범죄 3개월·자금 증명·체검 6개월)·등록비 600위안·보험 1,000위안/년·학비 석 20,000·박 25,000위안/년·기숙 2인실 4,400위안/년·1958년 청두 신두구·석유천연가스공학 쌍일류 A+·ESI 1% 6개·중국정부·쓰촨성·청두시 장학금)",
      zh="西南石油大学 2027 年国际学生硕士·博士（2027-05-31 截止·CSC 高水平 2027-02-26 截止·2027 年 9 月入学·硕士 3 年·英文 11 个+中文 MBA·博士 4 年·6 个专业全部英文·非中国国籍·硕士 35 岁·博士 40 岁以下·护照 3 年以上·英语能力证明（TOEFL·IELTS·前学位英文授课证明；CSC 高水平 IELTS 6.0·TOEFL 80·Duolingo 120）·材料 10 项（研究计划 1,500 字以上·推荐信 2 封·无犯罪记录 3 个月·资金证明·体检表 6 个月）·注册费 600 元·保险 1,000 元/年·学费 硕士 20,000·博士 25,000 元/年·宿舍 2 人间 4,400 元/年·1958 年 成都新都·石油与天然气工程 双一流 A+·ESI 前 1% 6 个·中国政府·四川省·成都市奖学金）",
      en="Southwest Petroleum University 2027 international master's and PhD (deadline 31 May 2027 · CSC High-Level 26 February 2027 · entry September 2027 · master's 3 years, 11 English-taught majors plus a Chinese MBA · PhD 4 years, 6 majors all English-taught · non-Chinese nationality · master's under 35, PhD under 40 · passport valid 3+ years · English proof (TOEFL, IELTS, English-medium previous degree; CSC High-Level IELTS 6.0, TOEFL 80, Duolingo 120) · 10 documents (research plan 1,500+ characters, 2 recommendation letters, non-criminal record within 3 months, financial proof, medical form 6 months) · registration fee 600 RMB · insurance 1,000 RMB a year · tuition master's 20,000, PhD 25,000 RMB a year · dormitory double 4,400 RMB a year · 1958 Xindu, Chengdu · Petroleum and Natural Gas Engineering Double First-Class A+ · 6 ESI top 1% disciplines · Chinese Government, Sichuan and Chengdu scholarships)",
      ko_note="<b>2027-05-31 마감</b>·<b>CSC 고수평 2027-02-26 마감</b>·2027년 9월 입학 · <b>석 3년·영문 11개+중문 MBA·박 4년·6개 전공 전원 영문</b>·석 35세·박 40세 이하·<b>여권 3년 이상</b> · <b>영어 능력 증명(TOEFL·IELTS·전 학위 영문 수업 증명)</b>·CSC 고수평 IELTS 6.0·TOEFL 80·Duolingo 120 · 서류 10종(연구계획 1,500자 이상·추천서 2통·무범죄 3개월·자금 증명·체검 6개월) · 등록비 600위안·보험 1,000위안/년·학비 <b>석 20,000·박 25,000위안/년</b>·기숙 2인실 4,400위안/년 · 중국정부·쓰촨성·청두시 장학금(일대일로·자매도시)",
      zh_note="<b>2027-05-31 截止</b>·<b>CSC 高水平 2027-02-26 截止</b>·2027 年 9 月入学 · <b>硕士 3 年·英文 11 个+中文 MBA·博士 4 年·6 个专业全部英文</b>·硕士 35 岁·博士 40 岁以下·<b>护照 3 年以上</b> · <b>英语能力证明（TOEFL·IELTS·前学位英文授课证明）</b>·CSC 高水平 IELTS 6.0·TOEFL 80·Duolingo 120 · 材料 10 项（研究计划 1,500 字以上·推荐信 2 封·无犯罪记录 3 个月·资金证明·体检表 6 个月） · 注册费 600 元·保险 1,000 元/年·学费 <b>硕士 20,000·博士 25,000 元/年</b>·宿舍 2 人间 4,400 元/年 · 中国政府·四川省·成都市奖学金（一带一路·友好城市）",
      en_note="<b>Deadline 31 May 2027</b> · <b>CSC High-Level 26 February 2027</b> · entry September 2027 · <b>master's 3 years, 11 English-taught majors plus a Chinese MBA; PhD 4 years, 6 majors all English-taught</b> · master's under 35, PhD under 40 · <b>passport valid 3+ years</b> · <b>English proof (TOEFL, IELTS, English-medium previous degree)</b> · CSC High-Level IELTS 6.0, TOEFL 80, Duolingo 120 · 10 documents (research plan 1,500+ characters, 2 recommendation letters, non-criminal record within 3 months, financial proof, medical form 6 months) · registration fee 600 RMB · insurance 1,000 RMB a year · tuition <b>master's 20,000, PhD 25,000 RMB a year</b> · dormitory double 4,400 RMB a year · Chinese Government, Sichuan and Chengdu scholarships (Belt and Road, Sister-City)"),
]

# 자비 마감일이 카페 글에 없는 1곳 (V6Iw/202 상하이이공대 2027 국제학생 자비 석·박사)
U = [
 dict(slug="usst-grad-2027", cafe=202, order=202,
      ko_rot="상하이이공대 2027 대학원", zh_rot="上海理工大学 2027 研究生", en_rot="University of Shanghai for Science and Technology 2027 Graduate",
      ko="상하이이공대 2027 국제학생 자비 석·박사(자비 접수 기간 학교 온라인 페이지 공지·CSC-B 2026-11-20~2027-03-05·상하이시 정부장학금·석 26개·박 14개 전공 전부 중국어 수업·석 3년(신문전파학·설계학 2.5년)·박 4년(관리과학과 공정·시스템과학 3년)·신 HSK 4급 180(2024-08-31~2026-08-31 시험)·석 35세·박 40세 이하·서류 16종(지도교수 수락서 필수·학습·연구 계획서 1,000자 이상·추천서 2통·자기소개 영상 30~80MB·혈액검사 4항·무범죄 5~6개월)·지원비 800위안 불환·학비 석 24,000·30,000·35,000·박 35,000·40,000위안/년·자비생 교외 숙소 자체 해결(학교 기숙사 미제공)·1906년 후장대학·1907년 덕문의공학당·공학·재료학 ESI 1%·5대 일류학과)",
      zh="上海理工大学 2027 年国际学生自费硕士·博士（自费申请期间 学校在线申请页面公布·CSC-B 2026-11-20~2027-03-05·上海市政府奖学金·硕士 26 个·博士 14 个专业全部中文授课·硕士 3 年（新闻传播学·设计学 2.5 年）·博士 4 年（管理科学与工程·系统科学 3 年）·新 HSK 4 级 180（2024-08-31~2026-08-31 考试）·硕士 35 岁·博士 40 岁以下·材料 16 项（导师接收函必备·学习·研究计划书 1,000 字以上·推荐信 2 封·自我介绍视频 30~80MB·血液检查 4 项·无犯罪记录 5~6 个月）·申请费 800 元不退·学费 硕士 24,000·30,000·35,000·博士 35,000·40,000 元/年·自费生校外住宿自行解决（学校不提供宿舍）·1906 年 沪江大学·1907 年 德文医工学堂·工程·材料科学 ESI 前 1%·五大一流学科）",
      en="University of Shanghai for Science and Technology 2027 international self-funded master's and PhD (self-funded period announced on the university online application page · CSC-B 20 November 2026 – 5 March 2027 · Shanghai municipal scholarship · 26 master's and 14 PhD majors, all Chinese-taught · master's 3 years (Journalism and Communication, Design 2.5 years) · PhD 4 years (Management Science and Engineering, Systems Science 3 years) · new HSK Level 4 180 (test 31 August 2024 – 31 August 2026) · master's under 35, PhD under 40 · 16 documents (supervisor acceptance letter required, study and research plan 1,000+ characters, 2 recommendation letters, self-introduction video 30–80MB, 4 blood tests, non-criminal record within 5–6 months) · application fee 800 RMB non-refundable · tuition master's 24,000 / 30,000 / 35,000, PhD 35,000 / 40,000 RMB a year · self-funded students arrange off-campus accommodation (no university dormitory) · 1906 University of Shanghai, 1907 German Medical and Engineering School · engineering and materials science ESI top 1% · five first-class disciplines)",
      ko_note="<b>자비 마감 미표기</b>(학교 온라인 페이지 공지)·CSC-B 2026-11-20~2027-03-05·상하이시 정부장학금 · <b>석 26개·박 14개 전공 전부 중국어 수업</b>·석 3년(신문전파학·설계학 2.5년)·박 4년(관리과학과 공정·시스템과학 3년) · <b>신 HSK 4급 180(2024-08-31~2026-08-31 시험)</b>·석 35세·박 40세 이하 · 서류 16종(<b>지도교수 수락서 필수</b>·학습·연구 계획서 1,000자 이상·추천서 2통·자기소개 영상 30~80MB·혈액검사 4항·무범죄 5~6개월) · 지원비 800위안(불환) · 학비 <b>석 24,000·30,000·35,000·박 35,000·40,000위안/년</b>·자비생 교외 숙소 자체 해결(학교 기숙사 미제공) · 공학·재료학 ESI 1%·5대 일류학과",
      zh_note="<b>自费截止未标注</b>（学校在线页面公布）·CSC-B 2026-11-20~2027-03-05·上海市政府奖学金 · <b>硕士 26 个·博士 14 个专业全部中文授课</b>·硕士 3 年（新闻传播学·设计学 2.5 年）·博士 4 年（管理科学与工程·系统科学 3 年） · <b>新 HSK 4 级 180（2024-08-31~2026-08-31 考试）</b>·硕士 35 岁·博士 40 岁以下 · 材料 16 项（<b>导师接收函必备</b>·学习·研究计划书 1,000 字以上·推荐信 2 封·自我介绍视频 30~80MB·血液检查 4 项·无犯罪记录 5~6 个月） · 申请费 800 元（不退） · 学费 <b>硕士 24,000·30,000·35,000·博士 35,000·40,000 元/年</b>·自费生校外住宿自行解决（学校不提供宿舍） · 工程·材料科学 ESI 前 1%·五大一流学科",
      en_note="<b>Self-funded deadline not stated</b> (announced on the university online page) · CSC-B 20 November 2026 – 5 March 2027 · Shanghai municipal scholarship · <b>26 master's and 14 PhD majors, all Chinese-taught</b> · master's 3 years (Journalism and Communication, Design 2.5 years), PhD 4 years (Management Science and Engineering, Systems Science 3 years) · <b>new HSK Level 4 180 (test 31 August 2024 – 31 August 2026)</b> · master's under 35, PhD under 40 · 16 documents (<b>supervisor acceptance letter required</b>, study and research plan 1,000+ characters, 2 recommendation letters, self-introduction video 30–80MB, 4 blood tests, non-criminal record within 5–6 months) · application fee 800 RMB (non-refundable) · tuition <b>master's 24,000 / 30,000 / 35,000, PhD 35,000 / 40,000 RMB a year</b> · self-funded students arrange off-campus accommodation (no university dormitory) · engineering and materials science ESI top 1% · five first-class disciplines"),
]

SHORT = {
    'sisu-grad-2027': ('상하이외대 대학원', '上海外国语大学 研究生', 'SISU Graduate'),
    'shou-grad-2027': ('상하이해양대 대학원', '上海海洋大学 研究生', 'Shanghai Ocean University Graduate'),
    'qut-grad-2027': ('칭다오이공대 대학원', '青岛理工大学 研究生', 'Qingdao University of Technology Graduate'),
    'swpu-grad-2027': ('서남석유대 대학원', '西南石油大学 研究生', 'Southwest Petroleum University Graduate'),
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
        if s in U:
            rows += [
                '<tr>',
                '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
                '            <td class="date" data-label="가장 먼저 닫히는 문"><b>마감일 미정</b></td>',
                '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
                '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
                '          </tr>',
            ]
        else:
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
        if s in U:
            rows += [
                '<tr>',
                '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
                '            <td class="date" data-label="最早截止的一轮"><b>截止日期未公布</b></td>',
                '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
                '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
                '          </tr>',
            ]
        else:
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
        if s in U:
            rows += [
                '<tr>',
                '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
                '            <td class="date" data-label="First round to close"><b>Deadline not stated</b></td>',
                '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
                '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
                '          </tr>',
            ]
        else:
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
        d['version'] = '2026-12-28c'
        d['updated'] = '2026-12-28 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
