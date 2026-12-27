# -*- coding: utf-8 -*-
"""2026-12-27 21:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/177~181) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
V6Iw/178(태원이공대)·179(북경공업대)는 카페 글에 자비 지원 마감일이 없어
rot·마감 배너에서는 빼고 표 행은 '마감일 미정'으로 넣는다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="xidian-grad-2027", cafe=180, date="2027-03-05",
      ko_rot="서안전자과기대 2027 대학원", zh_rot="西安电子科技大学 2027 研究生", en_rot="Xidian University 2027 Graduate",
      ko_date="2027년 3월 5일", zh_date="2027年3月5日", en_date="5 March 2027",
      ko="서안전자과기대 2027 국제학생 석·박사(1차 2026-12-14~2027-03-05·2차 2027-03-06~05-14·3차 2027-05-15~07-02·2027년 9월 입학·석사 31·박사 30개 전공·석 3년·박 4년·원칙적으로 만 18세 이상(상한 없음)·중문 HSK 4급 210·영문 IELTS 6.0(각 5.5)·TOEFL 80·Duolingo 110·AI 지원서·AI 전공·지도교수 추천·AI 면접·서류 10종(여권 2년 이상·학습계획 800자 이상·경제보증 3만 위안·체검·무범죄 6개월·지도교수 수락서)·신청비 800위안·학비 석사 30,000·박사 40,000위안/년·보험 1,000위안·기숙사 3,600~9,600위안/년·중국정부장학금 고수평(1차만)·Type A·실크로드·시안·1931년·교육부 직속·쌍일류·국제학생 1,300여 명)",
      zh="西安电子科技大学 2027 年国际学生硕士·博士（第一批 2026-12-14~2027-03-05·第二批 2027-03-06~05-14·第三批 2027-05-15~07-02·2027 年 9 月入学·硕士 31·博士 30 个专业·硕 3 年·博 4 年·原则上满 18 周岁（无上限）·中文 HSK 4 级 210·英文 IELTS 6.0（各项 5.5）·TOEFL 80·Duolingo 110·AI 生成申请表·AI 推荐专业·导师·AI 面试·材料 10 项（护照 2 年以上·学习计划 800 字以上·经济担保 3 万元·体检·无犯罪记录 6 个月·导师接收函）·申请费 800 元·学费 硕士 30,000·博士 40,000 元/年·医保 1,000 元·宿舍 3,600~9,600 元/年·中国政府奖学金高水平（仅第一批）·Type A·丝绸之路·西安·1931 年·教育部直属·双一流·国际学生 1,300 余人）",
      en="Xidian University 2027 international master's and PhD (round 1: 14 December 2026–5 March 2027 · round 2: 6 March–14 May 2027 · round 3: 15 May–2 July 2027 · entry September 2027 · 31 master's and 30 PhD majors · master's 3 years, PhD 4 years · generally aged 18 or over (no upper limit) · Chinese HSK Level 4 210 · English IELTS 6.0 (each skill 5.5), TOEFL 80, Duolingo 110 · AI application form, AI major and supervisor recommendation, AI interview · 10 documents (passport valid 2+ years · study plan 800+ characters · financial guarantee 30,000 RMB · medical and non-criminal records 6 months · supervisor acceptance letter) · application fee 800 RMB · tuition master's 30,000, PhD 40,000 RMB a year · medical insurance 1,000 RMB · dormitory 3,600–9,600 RMB a year · Chinese Government Scholarship High-Level (round 1 only) · type A · Silk Road · Xi'an · 1931 · directly under the Ministry of Education · Double First-Class · 1,300+ international students)",
      ko_note="<b>1차 마감 2027-03-05</b>(2차 05-14·3차 07-02)·<b>석사 31·박사 30개 전공</b>·2027년 9월 입학·석 3년·박 4년 · 원칙적으로 만 18세 이상(상한 없음)·<b>HSK 4급 210 / IELTS 6.0(각 5.5)·TOEFL 80·Duolingo 110</b> · AI 지원서·전공·지도교수 추천·AI 면접 · 서류 10종(여권 2년 이상·학습계획 800자·경제보증 3만 위안·지도교수 수락서) · 학비 <b>석사 30,000·박사 40,000위안/년</b>·신청비 800위안·보험 1,000위안·기숙사 3,600~9,600위안/년 · 중국정부장학금 고수평(1차만)·Type A·실크로드",
      zh_note="<b>第一批截止 2027-03-05</b>（第二批 05-14·第三批 07-02）·<b>硕士 31·博士 30 个专业</b>·2027 年 9 月入学·硕 3 年·博 4 年 · 原则上满 18 周岁（无上限）·<b>HSK 4 级 210 / IELTS 6.0（各项 5.5）·TOEFL 80·Duolingo 110</b> · AI 生成申请表·专业和导师推荐·AI 面试 · 材料 10 项（护照 2 年以上·学习计划 800 字·经济担保 3 万元·导师接收函） · 学费 <b>硕士 30,000·博士 40,000 元/年</b>·申请费 800 元·医保 1,000 元·宿舍 3,600~9,600 元/年 · 中国政府奖学金高水平（仅第一批）·Type A·丝绸之路",
      en_note="<b>Round 1 closes 5 March 2027</b> (round 2 14 May · round 3 2 July) · <b>31 master's and 30 PhD majors</b> · entry September 2027 · master's 3 years, PhD 4 years · generally aged 18 or over (no upper limit) · <b>HSK Level 4 210 / IELTS 6.0 (each skill 5.5), TOEFL 80, Duolingo 110</b> · AI application form, major and supervisor recommendation, AI interview · 10 documents (passport valid 2+ years · study plan 800+ characters · financial guarantee 30,000 RMB · supervisor acceptance letter) · tuition <b>master's 30,000, PhD 40,000 RMB a year</b> · application fee 800 RMB · medical insurance 1,000 RMB · dormitory 3,600–9,600 RMB a year · Chinese Government Scholarship High-Level (round 1 only) · type A · Silk Road"),
 dict(slug="swu-grad-2027", cafe=181, date="2027-06-15",
      ko_rot="서남대 2027-2028 대학원", zh_rot="西南大学 2027-2028 研究生", en_rot="Southwest University 2027–2028 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="서남대 2027-2028 국제학생 석·박사(2027-01-01~06-15·2027년 9월 초 입학·석사 중문 163(38개 학원·부)·영문 77·박사 중문 107(35개 학원)·영문 79개 전공·석 2~3년(대부분 3년)·박 4년·만 35/40세 이하·석사 학사·박사 석사·중문 석사 HSK 5급 190·박사 200(일부 210·6급 180·면접)·영문 석사 TOEFL iBT 80·IELTS 6.0·Duolingo 115·박사 TOEFL iBT 85·IELTS 6.5·Duolingo 120·서류 10종(추천서 2통·연구계획 800자 이상·체검·무범죄·여권 1년 이상)·지원비 500위안 불환·학비 석사 중문 22,000~26,000·영문 26,000~28,000·박사 중문 30,000~35,000·영문 34,000~37,000위안/년·기숙 1인실 12,000·2인실 9,000·4인실 6,000위안·보험 800위안/년·등록 시 1년도 분 일시 납부·중국정부장학금·국제중문교사·서남대 총장·신실크로드 장학금·충칭 베이베이)",
      zh="西南大学 2027-2028 学年国际学生硕士·博士（2027-01-01~06-15·2027 年 9 月初入学·硕士 中文 163（38 个学院·部）·英文 77·博士 中文 107（35 个学院）·英文 79 个专业·硕 2~3 年（大部分 3 年）·博 4 年·硕士 35·博士 40 周岁以下·硕士学士·博士硕士·中文 硕士 HSK 5 级 190·博士 200（部分 210·6 级 180·面试）·英文 硕士 TOEFL iBT 80·IELTS 6.0·Duolingo 115·博士 TOEFL iBT 85·IELTS 6.5·Duolingo 120·材料 10 项（推荐信 2 封·研修计划 800 字以上·体检·无犯罪记录·护照 1 年以上）·申请费 500 元（不退）·学费 硕士 中文 22,000~26,000·英文 26,000~28,000·博士 中文 30,000~35,000·英文 34,000~37,000 元/年·宿舍 1 人间 12,000·2 人间 9,000·4 人间 6,000 元·医保 800 元/年·注册时第一年费用一次性缴纳·中国政府奖学金·国际中文教师·西大校长·新丝路奖学金·重庆北碚）",
      en="Southwest University 2027–2028 international master's and PhD (1 January–15 June 2027 · entry early September 2027 · master's 163 Chinese-taught (38 schools/departments) and 77 English-taught majors · PhD 107 Chinese-taught (35 schools) and 79 English-taught majors · master's 2–3 years (mostly 3), PhD 4 years · master's 35 or under, PhD 40 or under · bachelor's for master's, master's for PhD · Chinese: master's HSK Level 5 190, PhD 200 (some 210, Level 6 180, interview) · English: master's TOEFL iBT 80, IELTS 6.0, Duolingo 115; PhD TOEFL iBT 85, IELTS 6.5, Duolingo 120 · 10 documents (2 recommendation letters · research plan 800+ characters · medical and non-criminal records · passport valid 1+ year) · application fee 500 RMB (non-refundable) · tuition master's Chinese 22,000–26,000, English 26,000–28,000, PhD Chinese 30,000–35,000, English 34,000–37,000 RMB a year · dormitory single 12,000, double 9,000, quadruple 6,000 RMB · insurance 800 RMB a year · first-year fees paid in one payment at registration · Chinese Government Scholarship · International Chinese Language Teacher · SWU President's · New Silk Road scholarships · Beibei, Chongqing)",
      ko_note="<b>2027-01-01~06-15</b>·<b>석사 중문 163·영문 77·박사 중문 107·영문 79개 전공</b>·2027년 9월 초 입학·석 2~3년·박 4년 · 만 35세(석)·40세(박) 이하·<b>중문 석 HSK 5급 190·박 200 / 영문 석 IELTS 6.0·TOEFL 80·박 IELTS 6.5·TOEFL 85</b> · 서류 10종(추천서 2통·연구계획 800자 이상·체검·무범죄) · 학비 <b>석사 중문 22,000~26,000·영문 26,000~28,000·박사 중문 30,000~35,000·영문 34,000~37,000위안/년</b>·지원비 500위안·기숙 1인실 12,000·4인실 6,000위안 · 중국정부장학금·국제중문교사·서남대 총장·신실크로드 장학금",
      zh_note="<b>2027-01-01~06-15</b>·<b>硕士 中文 163·英文 77·博士 中文 107·英文 79 个专业</b>·2027 年 9 月初入学·硕 2~3 年·博 4 年 · 硕士 35·博士 40 周岁以下·<b>中文 硕 HSK 5 级 190·博 200 / 英文 硕 IELTS 6.0·TOEFL 80·博 IELTS 6.5·TOEFL 85</b> · 材料 10 项（推荐信 2 封·研修计划 800 字以上·体检·无犯罪记录） · 学费 <b>硕士 中文 22,000~26,000·英文 26,000~28,000·博士 中文 30,000~35,000·英文 34,000~37,000 元/年</b>·申请费 500 元·宿舍 1 人间 12,000·4 人间 6,000 元 · 中国政府奖学金·国际中文教师·西大校长·新丝路奖学金",
      en_note="<b>1 January–15 June 2027</b> · <b>master's 163 Chinese-taught and 77 English-taught, PhD 107 Chinese-taught and 79 English-taught majors</b> · entry early September 2027 · master's 2–3 years, PhD 4 years · master's 35 or under, PhD 40 or under · <b>Chinese: master's HSK Level 5 190, PhD 200 / English: master's IELTS 6.0, TOEFL 80; PhD IELTS 6.5, TOEFL 85</b> · 10 documents (2 recommendation letters · research plan 800+ characters · medical and non-criminal records) · tuition <b>master's Chinese 22,000–26,000, English 26,000–28,000, PhD Chinese 30,000–35,000, English 34,000–37,000 RMB a year</b> · application fee 500 RMB · dormitory single 12,000, quadruple 6,000 RMB · Chinese Government Scholarship · International Chinese Language Teacher · SWU President's · New Silk Road scholarships"),
 dict(slug="hainanu-grad-2027", cafe=177, date="2027-06-30",
      ko_rot="하이난대 2027-2028 대학원", zh_rot="海南大学 2027-2028 研究生", en_rot="Hainan University 2027–2028 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="하이난대 2027-2028 국제학생 대학원(2027-06-30 마감·석사 48·박사 20개 전공·전공별 수업 언어(중문·영문)·캠퍼스 다름·만 18~45세·석사 학사·박사 석사·중문 HSK 4급 180(인문학원 석사 HSK 6급 180)·영문 IELTS 6.0(단과 6.0)·TOEFL 560·인터넷 78·2025년 5월 이후 성적만 유효·서류 9종(연구계획 1,000~1,500자·추천서 2통·체검표 6개월·무범죄 6개월·예금 5만 위안)·신청비 400위안·학비 석사 인문 20,700·이공 23,000·박사 인문 23,000·이공 25,300위안/년·어학연수 1학기 8,050·1년 16,100위안·보험 800위안/년·체검 약 400위안·중국정부장학금·하이난성 정부장학금·4캠퍼스(하이뎬·단저우·관란호·야저우)·1958년·2007년 합병·쌍일류·부성합건·211·국제학생 498명)",
      zh="海南大学 2027-2028 学年国际学生研究生（2027-06-30 截止·硕士 48 个专业·博士 20 个专业·各专业授课语言（中文·英文）和校区不同·年满 18~45 周岁·硕士学士·博士硕士学位·中文 HSK 4 级 180（人文学院硕士 HSK 6 级 180）·英文 IELTS 6.0（单项 6.0）·TOEFL 560·网考 78·2025 年 5 月以后取得的证书有效·材料 9 项（研究计划 1,000~1,500 字·推荐信 2 封·体格检查表 6 个月·无犯罪记录 6 个月·存款 5 万元）·申请费 400 元·学费 硕士 人文 20,700·理工 23,000·博士 人文 23,000·理工 25,300 元/年·汉语进修 1 学期 8,050·1 学年 16,100 元·保险 800 元/年·体检约 400 元·中国政府奖学金·海南省政府奖学金·海甸·儋州·观澜湖·崖州 4 个校区·1958 年·2007 年合并·双一流·部省合建·211·国际学生 498 人）",
      en="Hainan University 2027–2028 graduate programmes for international students (deadline 30 June 2027 · 48 master's and 20 PhD majors · teaching language (Chinese or English) and campus vary by major · aged 18–45 · bachelor's for master's, master's for PhD · Chinese HSK Level 4 180 (Humanities master's HSK Level 6 180) · English IELTS 6.0 (each band 6.0), TOEFL 560, internet 78 · certificates obtained after May 2025 valid · 9 documents (research plan 1,000–1,500 characters · 2 recommendation letters · medical form 6 months · non-criminal record 6 months · deposit 50,000 RMB) · application fee 400 RMB · tuition master's humanities 20,700, science-engineering 23,000, PhD humanities 23,000, science-engineering 25,300 RMB a year · Chinese language training 8,050 RMB a semester, 16,100 a year · insurance 800 RMB a year · medical check about 400 RMB · Chinese Government Scholarship · Hainan Provincial Government Scholarship · Haidian, Danzhou, Guanlanhu and Yazhou campuses · 1958 · merged 2007 · Double First-Class · jointly built by ministry and province · 211 · 498 international students)",
      ko_note="<b>2027-06-30 마감</b>·<b>석사 48·박사 20개 전공</b>·전공별 수업 언어(중문·영문)·캠퍼스 다름 · 만 18~45세·<b>중문 HSK 4급 180(인문학원 석사 6급 180) / 영문 IELTS 6.0·TOEFL 560·78</b> · 학비 <b>석사 인문 20,700·이공 23,000·박사 인문 23,000·이공 25,300위안/년</b>·신청비 400위안·보험 800위안/년 · 서류 9종(연구계획 1,000~1,500자·추천서 2통·체검 6개월·예금 5만 위안) · 중국정부장학금·하이난성 정부장학금",
      zh_note="<b>2027-06-30 截止</b>·<b>硕士 48·博士 20 个专业</b>·各专业授课语言（中文·英文）和校区不同 · 年满 18~45 周岁·<b>中文 HSK 4 级 180（人文学院硕士 6 级 180）/ 英文 IELTS 6.0·TOEFL 560·78</b> · 学费 <b>硕士 人文 20,700·理工 23,000·博士 人文 23,000·理工 25,300 元/年</b>·申请费 400 元·保险 800 元/年 · 材料 9 项（研究计划 1,000~1,500 字·推荐信 2 封·体检表 6 个月·存款 5 万元） · 中国政府奖学金·海南省政府奖学金",
      en_note="<b>Deadline 30 June 2027</b> · <b>48 master's and 20 PhD majors</b> · teaching language (Chinese or English) and campus vary by major · aged 18–45 · <b>Chinese HSK Level 4 180 (Humanities master's Level 6 180) / English IELTS 6.0, TOEFL 560, 78</b> · tuition <b>master's humanities 20,700, science-engineering 23,000, PhD humanities 23,000, science-engineering 25,300 RMB a year</b> · application fee 400 RMB · insurance 800 RMB a year · 9 documents (research plan 1,000–1,500 characters · 2 recommendation letters · medical form 6 months · deposit 50,000 RMB) · Chinese Government Scholarship · Hainan Provincial Government Scholarship"),
]

U = [
 dict(slug="tyut-grad-2027", cafe=178,
      ko_rot="태원이공대 2027 대학원", zh_rot="太原理工大学 2027 研究生", en_rot="Taiyuan University of Technology 2027 Graduate",
      ko="태원이공대 2027 국제학생 석·박사(마감일 미표기 — 지원 사이트 공지·2027년 9월 입학·석사 35·박사 17개 전공·석 3년·박 4년·중문·영문 수업·만 18세 이상·석사 35·박사 40세 이하·GPA 3.2/4 이상·중문 HSK 4급 200·영문 IELTS 6.0·TOEFL 85·Duolingo 110·서류 14종(여권 1년 이상 전 페이지·공증 학력·추천서 2통·지도교수 면접평가표·수락서·학습계획·이력서·체검·무범죄 90일·자금 3만 위안/4천 달러)·등록비 400위안 위챗페이·학비 석사 12,000·박사 15,000위안/년·예과 6,000·기숙사 1인실 월 800·2인실 320~350·4인실 180위안·보험 800·체검 415·거류허가 800위안·중국정부장학금(고수평·실크로드)·산서성 정부장학금·태원이공 실크로드 장학금(A~D·석 월 2,000~0·박 2,500~0·학비·2인실 기숙사 면제)·타이위안 3캠퍼스·1902년·211·쌍일류)",
      zh="太原理工大学 2027 年国际学生硕士·博士（截止日期未标注 — 以申请系统公告为准·2027 年 9 月入学·硕士 35·博士 17 个专业·硕 3 年·博 4 年·中文·英文授课·满 18 周岁·硕士 35·博士 40 周岁以下·GPA 3.2/4 以上·中文 HSK 4 级 200·英文 IELTS 6.0·TOEFL 85·Duolingo 110·材料 14 项（护照 1 年以上全部页面·公证学历·推荐信 2 封·导师面试评价表·接收函·学习计划·履历·体检·无犯罪记录 90 天·资金 3 万元/4,000 美元）·注册费 400 元（微信支付）·学费 硕士 12,000·博士 15,000 元/年·预科 6,000·宿舍 1 人间 800·2 人间 320~350·4 人间 180 元/月·保险 800·体检 415·居留许可 800 元·中国政府奖学金（高水平·丝绸之路）·山西省政府奖学金·太原理工丝绸之路奖学金（A~D·硕 2,000~0·博 2,500~0 元·免学费和 2 人间宿舍）·太原 3 个校区·1902 年·211·双一流）",
      en="Taiyuan University of Technology 2027 international master's and PhD (deadline not stated — see the application system notices · entry September 2027 · 35 master's and 17 PhD majors · master's 3 years, PhD 4 years · Chinese and English taught · aged 18 or over · master's 35, PhD 40 or under · GPA 3.2/4 or above · Chinese HSK Level 4 200 · English IELTS 6.0, TOEFL 85, Duolingo 110 · 14 documents (passport valid 1+ year with all pages · notarised diploma · 2 recommendation letters · supervisor interview form and acceptance letter · study plan · CV · medical record · non-criminal record 90 days · financial proof 30,000 RMB / 4,000 USD) · registration fee 400 RMB (WeChat Pay) · tuition master's 12,000, PhD 15,000 RMB a year · preparatory 6,000 · dormitory single 800, double 320–350, quadruple 180 RMB a month · insurance 800 · medical check 415 · residence permit 800 RMB · Chinese Government Scholarship (High-Level, Silk Road) · Shanxi Provincial Government Scholarship · TYUT Silk Road Scholarship (A–D · master's 2,000–0, PhD 2,500–0 RMB · tuition and double room waived) · three Taiyuan campuses · 1902 · 211 · Double First-Class)",
      ko_note="<b>마감일 미표기</b>(지원 사이트 공지)·2027년 9월 입학 · <b>석사 35·박사 17개 전공</b>·석 3년·박 4년·중문·영문 수업 · 만 18세 이상·석사 35·박사 40세 이하·GPA 3.2/4 이상 · 중문 HSK 4급 200 / 영문 IELTS 6.0·TOEFL 85·Duolingo 110 · <b>지도교수 면접평가표·수락서 필수</b>·서류 14종 · 학비 <b>석사 12,000·박사 15,000위안/년</b>·등록비 400위안·보험 800·체검 415·거류허가 800위안 · 기숙사 1인실 월 800·2인실 320~350·4인실 180위안 · 중국정부장학금(고수평·실크로드)·산서성 정부장학금·태원이공 실크로드 장학금(석 월 2,000~0·박 2,500~0)",
      zh_note="<b>截止日期未标注</b>（以申请系统公告为准）·2027 年 9 月入学 · <b>硕士 35·博士 17 个专业</b>·硕 3 年·博 4 年·中文·英文授课 · 满 18 周岁·硕士 35·博士 40 周岁以下·GPA 3.2/4 以上 · 中文 HSK 4 级 200 / 英文 IELTS 6.0·TOEFL 85·Duolingo 110 · <b>导师面试评价表·接收函必备</b>·材料 14 项 · 学费 <b>硕士 12,000·博士 15,000 元/年</b>·注册费 400 元·保险 800·体检 415·居留许可 800 元 · 宿舍 1 人间 800·2 人间 320~350·4 人间 180 元/月 · 中国政府奖学金（高水平·丝绸之路）·山西省政府奖学金·太原理工丝绸之路奖学金（硕 2,000~0·博 2,500~0 元）",
      en_note="<b>Deadline not stated</b> (see the application system notices) · entry September 2027 · <b>35 master's and 17 PhD majors</b> · master's 3 years, PhD 4 years · Chinese and English taught · aged 18 or over · master's 35, PhD 40 or under · GPA 3.2/4 or above · Chinese HSK Level 4 200 / English IELTS 6.0, TOEFL 85, Duolingo 110 · <b>supervisor interview evaluation form and acceptance letter required</b> · 14 documents · tuition <b>master's 12,000, PhD 15,000 RMB a year</b> · registration fee 400 RMB · insurance 800 · medical check 415 · residence permit 800 RMB · dormitory single 800, double 320–350, quadruple 180 RMB a month · Chinese Government Scholarship (High-Level, Silk Road) · Shanxi Provincial Government Scholarship · TYUT Silk Road Scholarship (master's 2,000–0, PhD 2,500–0 RMB)"),
 dict(slug="bjut-grad-2027", cafe=179,
      ko_rot="북경공업대 2027 대학원", zh_rot="北京工业大学 2027 研究生", en_rot="Beijing University of Technology 2027 Graduate",
      ko="북경공업대 2027 국제학생 석·박사(자비 마감 미표기·중국정부장학금 B류 2026-11-01~2027-02(기관코드 10005)·베이징시 정부장학금 2026-11-01~2027-05-31·매년 9월 입학·석사 30·박사 20개 전공·석 3년·박 4년·중문·영문(석 일부·박)·석사 35·박사 40세 이하·중문 HSK 4급 이상·영문 TOEFL 85·IELTS 6.5·TOEIC 750·Duolingo 110·국제대학원 지도교수 수락서 필수·서류 13종(학습·연구계획 1,000자 이상·추천서 2통·여권 2027-09-30 이후·경제담보서·등록비 영수증)·등록비 500위안 은행 송금만·학비 석사(중문) 25,000~34,000·박사 33,000~45,000위안/년·예과 반년 10,500·1년 21,000·기숙사 1일 1인 30~75위안·중국정부장학금(생활비 석 월 3,000·박 3,500)·베이징시 정부장학금·국제중문교사 장학금·베이징 차오양구·1960년·211·쌍일류·ESI 1% 11개 학과)",
      zh="北京工业大学 2027 年国际学生硕士·博士（自费截止未标注·中国政府奖学金 B 类 2026-11-01~2027-02（机构代码 10005）·北京市政府奖学金 2026-11-01~2027-05-31·每年 9 月入学·硕士 30·博士 20 个专业·硕 3 年·博 4 年·中文·英文（硕士部分·博士）·硕士 35·博士 40 周岁以下·中文 HSK 4 级以上·英文 TOEFL 85·IELTS 6.5·TOEIC 750·Duolingo 110·国际研究生导师接收函必备·材料 13 项（学习·研究计划 1,000 字以上·推荐信 2 封·护照 2027-09-30 以后·经济担保书·注册费凭证）·注册费 500 元（银行汇款）·学费 硕士（中文）25,000~34,000·博士 33,000~45,000 元/年·预科半年 10,500·1 年 21,000·宿舍 1 天 1 人 30~75 元·中国政府奖学金（生活费 硕 3,000·博 3,500）·北京市政府奖学金·国际中文教师奖学金·北京朝阳区·1960 年·211·双一流·ESI 1% 11 个学科）",
      en="Beijing University of Technology 2027 international master's and PhD (self-funded deadline not stated · Chinese Government Scholarship type B 1 Nov 2026–Feb 2027 (institution code 10005) · Beijing municipal government scholarship 1 Nov 2026–31 May 2027 · entry every September · 30 master's and 20 PhD majors · master's 3 years, PhD 4 years · Chinese and English (some master's, PhD) · master's 35 or under, PhD 40 or under · Chinese HSK Level 4 or above · English TOEFL 85, IELTS 6.5, TOEIC 750, Duolingo 110 · Graduate School supervisor acceptance letter required · 13 documents (study/research plan 1,000+ characters · 2 recommendation letters · passport valid after 30 Sept 2027 · financial guarantee · registration fee receipt) · registration fee 500 RMB (bank transfer) · tuition master's (Chinese) 25,000–34,000, PhD 33,000–45,000 RMB a year · preparatory half year 10,500, 1 year 21,000 · dormitory 30–75 RMB a day per person · Chinese Government Scholarship (living allowance master's 3,000, PhD 3,500) · Beijing municipal scholarship · International Chinese Language Teacher Scholarship · Chaoyang District, Beijing · 1960 · 211 · Double First-Class · 11 ESI top 1% disciplines)",
      ko_note="<b>자비 마감 미표기</b>·중국정부장학금 B류 2026-11-01~2027-02(기관코드 10005)·베이징시 정부장학금 2026-11-01~2027-05-31 · <b>석사 30·박사 20개 전공</b>·매년 9월 입학·석 3년·박 4년·중문·영문 · 석사 35·박사 40세 이하·중문 HSK 4급 이상 / 영문 TOEFL 85·IELTS 6.5·TOEIC 750·Duolingo 110 · <b>지도교수 수락서 필수</b>·서류 13종 · 학비 <b>석사(중문) 25,000~34,000·박사 33,000~45,000위안/년</b>·등록비 500위안(은행 송금만)·기숙사 1일 1인 30~75위안 · 중국정부장학금(생활비 석 월 3,000·박 3,500)·베이징시 정부장학금·국제중문교사",
      zh_note="<b>自费截止未标注</b>·中国政府奖学金 B 类 2026-11-01~2027-02（机构代码 10005）·北京市政府奖学金 2026-11-01~2027-05-31 · <b>硕士 30·博士 20 个专业</b>·每年 9 月入学·硕 3 年·博 4 年·中文·英文 · 硕士 35·博士 40 周岁以下·中文 HSK 4 级以上 / 英文 TOEFL 85·IELTS 6.5·TOEIC 750·Duolingo 110 · <b>导师接收函必备</b>·材料 13 项 · 学费 <b>硕士（中文）25,000~34,000·博士 33,000~45,000 元/年</b>·注册费 500 元（银行汇款）·宿舍 1 天 1 人 30~75 元 · 中国政府奖学金（生活费 硕 3,000·博 3,500）·北京市政府奖学金·国际中文教师",
      en_note="<b>Self-funded deadline not stated</b> · Chinese Government Scholarship type B 1 Nov 2026–Feb 2027 (institution code 10005) · Beijing municipal scholarship 1 Nov 2026–31 May 2027 · <b>30 master's and 20 PhD majors</b> · entry every September · master's 3 years, PhD 4 years · Chinese and English · master's 35, PhD 40 or under · Chinese HSK Level 4 or above / English TOEFL 85, IELTS 6.5, TOEIC 750, Duolingo 110 · <b>supervisor acceptance letter required</b> · 13 documents · tuition <b>master's (Chinese) 25,000–34,000, PhD 33,000–45,000 RMB a year</b> · registration fee 500 RMB (bank transfer) · dormitory 30–75 RMB a day per person · Chinese Government Scholarship (living allowance master's 3,000, PhD 3,500) · Beijing municipal scholarship · International Chinese Language Teacher"),
]

SHORT = {
    'xidian-grad-2027': ('서안전자과기대 대학원', '西安电子科技大学 研究生', 'Xidian University Graduate'),
    'swu-grad-2027': ('서남대 대학원', '西南大学 研究生', 'Southwest University Graduate'),
    'hainanu-grad-2027': ('하이난대 대학원', '海南大学 研究生', 'Hainan University Graduate'),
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
        d['version'] = '2026-12-27d'
        d['updated'] = '2026-12-27 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
