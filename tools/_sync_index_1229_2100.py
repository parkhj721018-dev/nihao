# -*- coding: utf-8 -*-
"""2026-12-29 21:00 동기화 — 3개 언어 첫 화면에 신규 6곳(카페 V6Iw/232~237) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 6건을 더해 version 을 2026-12-29d 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="hljucm-grad-2027", cafe=232, order=232, date="2027-07-01",
      ko_rot="흑룡강중의약대 2027 대학원", zh_rot="黑龙江中医药大学 2027 研究生", en_rot="Heilongjiang University of Chinese Medicine 2027 Graduate",
      ko_date="2027년 7월 1일", zh_date="2027年7月1日", en_date="1 July 2027",
      ko="흑룡강중의약대 2027 국제학생 석사(학술 학위·전일제·3년·중문 수업·30개 전공(중의 기초·임상 10·침구·재활·간호·심리 4·중서의결합 4·약학 5·중약학 7)·3월 1일~7월 1일 국제교육학원 접수·비중국 국적·신체·정신 건강·학사 이상·HSK 4급·서류 10종(학습계획서 1,000자 이상·추천서 2통(교수·부교수)·여권 12개월 이상·체검+혈액검사 6개월·경제 보장·무범죄 6개월)·학비 31,000위안/년·등록비 800위안·기숙 1인실 12,000위안/학년·보험 800~1,200위안/년·1954년·하얼빈 샹팡구·16개 학원·12개 부속병원(직속 4)·전일제 23,378명·장학금 별도 공고)",
      zh="黑龙江中医药大学 2027 年国际学生硕士（学术学位·全日制·学制 3 年·中文授课·30 个专业（中医基础·临床 10·针灸·康复·护理·心理 4·中西医结合 4·药学 5·中药学 7）·3 月 1 日~7 月 1 日 国际教育学院申请·非中国国籍·身心健康·学士学位或同等学力·HSK 4 级·材料 10 项（学习计划书 1,000 字以上·推荐信 2 封（教授·副教授）·护照 12 个月以上·体检记录+血液检查 6 个月·经济担保·无犯罪记录 6 个月）·学费 31,000 元/年·报名费 800 元·宿舍 12,000 元/学年（单人间）·保险 800~1,200 元/年·1954 年·哈尔滨香坊区·16 个学院·12 所附属医院（直属 4 所）·全日制 23,378 人·奖学金另行公告）",
      en="Heilongjiang University of Chinese Medicine 2027 international master's (academic degree · full-time · 3 years · Chinese-taught · 30 majors (basic and clinical TCM 10, acupuncture, rehabilitation, nursing, psychology 4, integrative medicine 4, pharmacy 5, Chinese pharmacology 7) · apply 1 March – 1 July at the International Education College · non-Chinese nationality · physically and mentally healthy · bachelor's degree or equivalent · HSK Level 4 · 10 documents (study plan 1,000+ characters, 2 recommendation letters (professor or associate professor), passport valid 12+ months, medical record and blood test 6 months, financial guarantee, non-criminal record 6 months) · tuition 31,000 RMB a year · registration fee 800 RMB · dormitory 12,000 RMB a year (single room) · insurance 800–1,200 RMB a year · 1954 · Xiangfang, Harbin · 16 schools · 12 affiliated hospitals (4 direct) · 23,378 full-time students · scholarships separately announced)",
      ko_note="<b>2027-07-01 마감</b>·전일제 3년·학술 학위·중문 수업·30개 전공 · <b>HSK 4급</b>·비중국 국적·학사 이상 · 서류 10종(학습계획서 1,000자 이상·추천서 2통(교수·부교수)·여권 12개월 이상·체검+혈액검사 6개월·경제 보장·무범죄 6개월) · 학비 <b>31,000위안/년</b>·등록비 800위안·기숙 1인실 12,000위안/학년·보험 800~1,200위안/년 · 장학금 별도 공고",
      zh_note="<b>2027-07-01 截止</b>·全日制 3 年·学术学位·中文授课·30 个专业 · <b>HSK 4 级</b>·非中国国籍·学士以上 · 材料 10 项（学习计划书 1,000 字以上·推荐信 2 封（教授·副教授）·护照 12 个月以上·体检记录+血液检查 6 个月·经济担保·无犯罪记录 6 个月） · 学费 <b>31,000 元/年</b>·报名费 800 元·宿舍单人间 12,000 元/学年·保险 800~1,200 元/年 · 奖学金另行公告",
      en_note="<b>Deadline 1 July 2027</b> · full-time 3 years · academic degree · Chinese-taught · 30 majors · <b>HSK Level 4</b> · non-Chinese nationality · bachelor's or above · 10 documents (study plan 1,000+ characters · 2 recommendation letters (professor or associate professor) · passport valid 12+ months · medical record and blood test 6 months · financial guarantee · non-criminal record 6 months) · tuition <b>31,000 RMB a year</b> · registration fee 800 RMB · single-room dormitory 12,000 RMB a year · insurance 800–1,200 RMB a year · scholarships separately announced"),
 dict(slug="tjutcm-grad-2027", cafe=233, order=233, date="2027-06-30",
      ko_rot="천진중의약대 2027 대학원", zh_rot="天津中医药大学 2027 研究生", en_rot="Tianjin University of Traditional Chinese Medicine 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="천진중의약대 2027 국제학생 학부·석·박사(전일제·석 3년(국제중문교육 2년)·박 3~4년·학부 4~5년·중문·영문(별표 전공 침구추나학·중약학)·매년 6월 30일 온라인 마감·매년 9월 입학·비중국 국적·건강·중문 HSK 4급 이상/영문 영어 능력 증명·학부 CSCA 성적·석 학사 상당·박 석사 상당·서류 11종(졸업증·학위증·성적표·여권 2027-09 이후·체검·2촌 흰 배경 사진·무범죄·학술논문(석·박)·HSK·CSCA·기타)·학비 석 중문 31,000·영문 41,000(학부 25,000·37,000·박 43,000·53,000)·등록비 500위안·장학금 중국정부·톈진시정부 1등 석 47,800·2등 30,000·1958년·쌍일류(중약학)·교육부·국가중의약관리국·톈진시 공동건설·부속병원 11곳)",
      zh="天津中医药大学 2027 年国际学生本科·硕士·博士（全日制·硕士 3 年（国际中文教育 2 年）·博士 3~4 年·本科 4~5 年·中文·英文授课（标注*专业 针灸推拿学·中药学）·每年 6 月 30 日 网上申请截止·每年 9 月入学·非中国国籍·身体健康·中文 HSK 4 级以上 / 英文 英语能力证明·本科 CSCA 成绩·硕士 学士学位相当·博士 硕士学位相当·材料 11 项（毕业证·学位证·成绩单·护照 2027-09 以后·体检报告·2 寸白底彩照·无犯罪记录·学术论文（硕·博）·HSK·CSCA·其他）·学费 硕士 中文 31,000·英文 41,000（本科 25,000·37,000·博士 43,000·53,000）·报名费 500 元·奖学金 中国政府·天津市政府 一等 硕士 47,800·二等 30,000·1958 年·双一流（中药学）·教育部·国家中医药管理局·天津市共建·附属医院 11 所）",
      en="Tianjin University of Traditional Chinese Medicine 2027 international bachelor's, master's and doctorate (full-time · master's 3 years (International Chinese Language Education 2 years) · doctorate 3–4 years · bachelor's 4–5 years · Chinese and English taught (majors marked *: acupuncture and tuina, Chinese pharmacology) · online application deadline 30 June every year · September entry · non-Chinese nationality · good health · Chinese HSK Level 4+ / English proof of English ability · bachelor's CSCA · master's equivalent of a bachelor's · doctorate equivalent of a master's · 11 documents (graduation and degree certificates, transcripts, passport after September 2027, medical report, 2-inch white-background photo, non-criminal record, academic papers (master's and doctoral), HSK, CSCA, other) · tuition master's Chinese 31,000, English 41,000 (bachelor's 25,000 / 37,000 · doctorate 43,000 / 53,000) · registration fee 500 RMB · scholarships Chinese Government, Tianjin Municipal Government first class master's 47,800, second class 30,000 · 1958 · Double First-Class (Chinese pharmacology) · co-built by the Ministry of Education, the National Administration of TCM and Tianjin · 11 affiliated hospitals)",
      ko_note="<b>매년 6월 30일 마감</b>(온라인만·메일·우편 불가)·매년 9월 입학 · 석 3년(국제중문교육 2년)·박 3~4년·학부 4~5년 · <b>중문 HSK 4급 이상 / 영문 영어 능력 증명</b>·비중국 국적·건강 · 학부 2026/2027학년도부터 <b>CSCA</b> · 서류 11종(여권 2027-09 이후·체검·2촌 흰 배경 사진·무범죄·학술논문(석·박)·CSCA(학부)) · 학비 <b>석 중문 31,000·영문 41,000위안/년</b>(학부 25,000·37,000·박 43,000·53,000)·등록비 500위안 · 장학금 중국정부·톈진시정부(1등 석 47,800·2등 30,000·6월 30일 마감)",
      zh_note="<b>每年 6 月 30 日截止</b>（仅网上·不接受邮件·邮寄）·每年 9 月入学 · 硕士 3 年（国际中文教育 2 年）·博士 3~4 年·本科 4~5 年 · <b>中文 HSK 4 级以上 / 英文 英语能力证明</b>·非中国国籍·健康 · 本科 2026/2027 学年起 <b>CSCA</b> · 材料 11 项（护照 2027-09 以后·体检·2 寸白底彩照·无犯罪记录·学术论文（硕·博）·CSCA（本科）） · 学费 <b>硕士 中文 31,000·英文 41,000 元/年</b>（本科 25,000·37,000·博士 43,000·53,000）·报名费 500 元 · 奖学金 中国政府·天津市政府（一等 硕士 47,800·二等 30,000·6 月 30 日截止）",
      en_note="<b>Deadline 30 June every year</b> (online only; no email or post) · September entry · master's 3 years (International Chinese Language Education 2) · doctorate 3–4 years · bachelor's 4–5 years · <b>Chinese HSK Level 4+ / English proof of English ability</b> · non-Chinese nationality · good health · bachelor's from 2026/2027 <b>CSCA</b> · 11 documents (passport after September 2027 · medical · 2-inch white-background photo · non-criminal record · academic papers (master's and doctoral) · CSCA (bachelor's)) · tuition <b>master's Chinese 31,000, English 41,000 RMB a year</b> (bachelor's 25,000 / 37,000 · doctorate 43,000 / 53,000) · registration fee 500 RMB · scholarships Chinese Government, Tianjin Municipal Government (first class master's 47,800, second class 30,000, deadline 30 June)"),
 dict(slug="jlart-grad-2027", cafe=234, order=234, date="2027-06-30",
      ko_rot="길림예술학원 2027 대학원", zh_rot="吉林艺术学院 2027 研究生", en_rot="Jilin University of Arts 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="길림예술학원 2027 국제학생 석사(연구생·실기 계열·이론 계열·3년(학습 연한 3~5년)·공고일 2026-10-23~2027-06-30 이메일 접수·전공 1~2개·실기 HSK 4급 180·이론 HSK 6급 180(2025-08-31 이후 취득)·비중국 국적·여권 2028-12-31 이후·학사 이상·서류 12종(성적표·추천서 2통(교수·부교수)·체검 6개월·무범죄·성실 서약서·전공 지원 재료·지원서)·학비 이론 32,000·실기 36,000위안/년(납부 후 불환)·숙박비 800위안/년·식비 하루 약 30위안·지원 전형 자격 심사→종합 평가→7월 합격 통지·1946년 루쉰문예학원·둥베이 유일 종합성 고등예술학교·5개 캠퍼스·14개 교육단위·교직원 823명·장학금 정부 장학금 신청 불가)",
      zh="吉林艺术学院 2027 年国际学生硕士（研究生·实践类专业·理论类专业·学制 3 年（学习年限 3~5 年）·公告日 2026-10-23~2027-06-30 邮件提交·可报专业 1~2 个·实践类 HSK 4 级 180·理论类 HSK 6 级 180（2025-08-31 以后取得）·非中国国籍·护照 2028-12-31 以后·学士以上·材料 12 项（成绩单·推荐信 2 封（教授·副教授）·体检表 6 个月·无犯罪记录·诚信承诺书·专业申请材料·申请表）·学费 理论类 32,000·实践类 36,000 元/年（缴纳后不退）·住宿费 800 元/年·餐费每天约 30 元·初审材料后面试·7 月起录取通知·1946 年鲁迅文艺学院·东北唯一综合性高等艺术院校·五个校区·14 个教学单位·教职工 823 人·国际学生目前无法申请政府奖学金）",
      en="Jilin University of Arts 2027 international master's (graduate · practice-based and theory-based majors · 3 years (study period 3–5) · apply from the announcement date 23 October 2026 to 30 June 2027 by email · 1–2 majors · practice-based HSK Level 4 180, theory-based HSK Level 6 180 (after 31 August 2025) · non-Chinese nationality · passport after 31 December 2028 · bachelor's or above · 12 documents (transcripts, 2 recommendation letters (professor or associate professor), medical form 6 months, non-criminal record, integrity pledge, major application materials, application form) · tuition theory-based 32,000, practice-based 36,000 RMB a year (non-refundable) · accommodation 800 RMB a year · meals about 30 RMB a day · interview after document review · admission notice from July · 1946 Lu Xun Arts College · the only comprehensive higher arts institution in Northeast China · five campuses · 14 teaching units · 823 staff · international students currently cannot apply for government scholarships)",
      ko_note="<b>이메일 접수 2026-10-23~2027-06-30</b>·석사 3년(3~5년)·실기·이론 계열 · <b>실기 HSK 4급 180·이론 HSK 6급 180</b>(2025-08-31 이후 취득)·학사 이상·전공 1~2개 · 서류 12종(추천서 2통·체검 6개월·무범죄·성실 서약서·전공 지원 재료) · 학비 <b>이론 32,000·실기 36,000위안/년</b>(불환)·숙박비 800위안/년 · 장학금 정부 장학금 신청 불가",
      zh_note="<b>邮件提交 2026-10-23~2027-06-30</b>·硕士 3 年（3~5 年）·实践类·理论类 · <b>实践类 HSK 4 级 180·理论类 HSK 6 级 180</b>（2025-08-31 以后取得）·学士以上·可报 1~2 个专业 · 材料 12 项（推荐信 2 封·体检表 6 个月·无犯罪记录·诚信承诺书·专业申请材料） · 学费 <b>理论类 32,000·实践类 36,000 元/年</b>（不退）·住宿费 800 元/年 · 国际学生目前无法申请政府奖学金",
      en_note="<b>By email 23 October 2026 – 30 June 2027</b> · master's 3 years (3–5) · practice-based and theory-based · <b>practice-based HSK Level 4 180, theory-based HSK Level 6 180</b> (after 31 August 2025) · bachelor's or above · 1–2 majors · 12 documents (2 recommendation letters · medical form 6 months · non-criminal record · integrity pledge · major application materials) · tuition <b>theory-based 32,000, practice-based 36,000 RMB a year</b> (non-refundable) · accommodation 800 RMB a year · international students currently cannot apply for government scholarships"),
 dict(slug="lnutcm-grad-2027", cafe=235, order=235, date="2027-06-25",
      ko_rot="랴오닝중의약대 2027 대학원", zh_rot="辽宁中医药大学 2027 研究生", en_rot="Liaoning University of Traditional Chinese Medicine 2027 Graduate",
      ko_date="2027년 6월 25일", zh_date="2027年6月25日", en_date="25 June 2027",
      ko="랴오닝중의약대 2027 자비 유학생 석사(중문 수업·3년·2027-01-01~06-25 국제교육학원 입학 담당 사무실 이메일·비중국 국적·신체·정신 건강·학부 졸업·학사 이상(공증)·신 HSK 4급 180(2년 유효)·미달 시 중국어 연수 먼저·지원 전 지도교수 동의·접수 의향서 서명 필수·서류 13종(자비생 정보 입력 서식·입학 지원서·여권·사진 8장·공증 학력·성적표·무범죄·재정보증·학습·연구계획 800자·추천서 2통·체검 6개월·HSK·성실 서약서·지도교수 의향서)·등록비 800위안·학비 28,000위안/학년·기숙 9,600~18,000위안/학년·보험 800위안/년·1958년·선양 주캠퍼스+다롄·번시·랴오닝성 유일 중의약 고등학교·18개 학원·직속 부속병원 4곳)",
      zh="辽宁中医药大学 2027 年自费留学生硕士（中文授课·学制 3 年·2027-01-01~06-25 国际教育学院招生办公室邮箱提交·非中国国籍·身心健康·本科毕业·学士以上（公证）·新 HSK 4 级 180（2 年有效）·未达标者先申请汉语进修·申请前须取得导师同意并提交接收意向书·材料 13 项（自费生信息表·入学申请表·护照·照片 8 张·公证学历·成绩单·无犯罪记录·经济担保·学习·研究计划 800 字·推荐信 2 封·体检表 6 个月·HSK·诚信承诺书·导师接收意向书）·报名费 800 元·学费 28,000 元/学年·宿舍 9,600~18,000 元/学年·保险 800 元/年·1958 年·沈阳主校区+大连·本溪·辽宁省唯一中医药高等学校·18 个学院·直属附属医院 4 所）",
      en="Liaoning University of Traditional Chinese Medicine 2027 self-funded international master's (Chinese-taught · 3 years · apply 1 January – 25 June 2027 by email to the admissions office of the International Education College · non-Chinese nationality · physically and mentally healthy · bachelor's degree or above (notarised) · new HSK Level 4 180 (valid 2 years) · below the requirement: Chinese language programme first · supervisor's consent and acceptance letter required before applying · 13 documents (self-funded student information form, application form, passport, 8 photos, notarised degree, transcripts, non-criminal record, financial guarantee, study/research plan 800 characters, 2 recommendation letters, medical form 6 months, HSK, integrity pledge, supervisor's acceptance letter) · registration fee 800 RMB · tuition 28,000 RMB a year · dormitory 9,600–18,000 RMB a year · insurance 800 RMB a year · 1958 · Shenyang main campus + Dalian and Benxi · Liaoning's only higher TCM institution · 18 schools · 4 direct affiliated hospitals)",
      ko_note="<b>2027-01-01~06-25 접수</b>·자비 석사 3년·중문 수업 · <b>신 HSK 4급 180</b>(2년 유효)·학사 이상 · <b>지원 전 지도교수 동의·의향서 필수</b> · 서류 13종(공증 학력·성적표·재정보증·학습·연구계획 800자·추천서 2통·체검 6개월·성실 서약서·지도교수 의향서) · <b>등록비 800위안·학비 28,000위안/학년</b>·기숙 9,600~18,000위안/학년·보험 800위안/년 · 장학금: 자비 모집(정부장학 고수준은 별도 공지)",
      zh_note="<b>2027-01-01~06-25 申请</b>·自费硕士 3 年·中文授课 · <b>新 HSK 4 级 180</b>（2 年有效）·学士以上 · <b>申请前须导师同意并提交意向书</b> · 材料 13 项（公证学历·成绩单·经济担保·学习·研究计划 800 字·推荐信 2 封·体检表 6 个月·诚信承诺书·导师接收意向书） · <b>报名费 800 元·学费 28,000 元/学年</b>·宿舍 9,600~18,000 元/学年·保险 800 元/年 · 奖学金：自费招生（政府奖学金另行公告）",
      en_note="<b>Apply 1 January – 25 June 2027</b> · self-funded master's 3 years · Chinese-taught · <b>new HSK Level 4 180</b> (valid 2 years) · bachelor's or above · <b>supervisor's consent and acceptance letter required before applying</b> · 13 documents (notarised degree · transcripts · financial guarantee · study/research plan 800 characters · 2 recommendation letters · medical form 6 months · integrity pledge · supervisor's acceptance letter) · <b>registration fee 800 RMB · tuition 28,000 RMB a year</b> · dormitory 9,600–18,000 RMB a year · insurance 800 RMB a year · scholarships: self-funded intake (government scholarship separately announced)"),
 dict(slug="cjlu-grad-2027", cafe=236, order=236, date="2027-06-30",
      ko_rot="중국계량대 2027 대학원", zh_rot="中国计量大学 2027 研究生", en_rot="China Jiliang University 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="중국계량대 2027 국제학생 석·박사(석 7개·박 2개 전공·석 3년·박 4년·중문 또는 영문·2027-06-30 마감·2027년 9월 초 등록·비중국 국적·외국 일반 여권·석 학사·박 석사·중문 HSK 4급 180(국제중문교육 5급 180)/영문 IELTS 6.0·TOEFL 75·Duolingo 105·서류 15종(여권 2028-09-01 이후·졸업증·성적표·어학·체검 6개월·무범죄 3개월·2인치 흰 배경 사진·1분 자기소개 영상·추천서 2통(있는 경우)·마약 금지 서약서·재정보증)·신청비 300위안 불환·학비 석 22,000~25,000·박 30,000위안/학년·기숙 4인 2,800·3인 3,000·2인 4,500(박사만)·1978년 항저우계량학교·저장성·국가시장감독관리총국 공동건설·장학금 국제중문교사·저장성 정부 A류·교급)",
      zh="中国计量大学 2027 年国际学生硕士·博士（硕士 7 个·博士 2 个专业·硕士 3 年·博士 4 年·中文或英文·2027-06-30 截止·2027 年 9 月初注册·非中国国籍·外国普通护照·硕士 学士·博士 硕士·中文 HSK 4 级 180（国际中文教育 5 级 180）/ 英文 IELTS 6.0·TOEFL 75·Duolingo 105·材料 15 项（护照 2028-09-01 以后·毕业证·成绩单·语言·体检 6 个月·无犯罪记录 3 个月·2 寸白底照片·1 分钟自我介绍视频·推荐信 2 封（有则提交）·禁毒承诺书·经济担保）·报名费 300 元不退·学费 硕士 22,000~25,000·博士 30,000 元/学年·宿舍 4 人间 2,800·3 人间 3,000·2 人间 4,500（仅博士）·1978 年杭州计量学校·浙江省与国家市场监督管理总局共建·奖学金 国际中文教师·浙江省政府 A 类·校级）",
      en="China Jiliang University 2027 international master's and doctorate (7 master's and 2 doctoral majors · master's 3 years, doctorate 4 years · Chinese or English · deadline 30 June 2027 · registration early September 2027 · non-Chinese nationality · ordinary foreign passport · master's: bachelor's · doctorate: master's · Chinese HSK Level 4 180 (International Chinese Language Education Level 5 180) / English IELTS 6.0, TOEFL 75, Duolingo 105 · 15 documents (passport after 1 September 2028, graduation certificate, transcripts, language, medical 6 months, non-criminal record 3 months, 2-inch white-background photo, 1-minute self-introduction video, 2 recommendation letters (if available), anti-drug pledge, financial guarantee) · application fee 300 RMB non-refundable · tuition master's 22,000–25,000, doctorate 30,000 RMB a year · dormitory 4-person 2,800, 3-person 3,000, 2-person 4,500 (doctorate only) · 1978 Hangzhou Metrology School · co-built by Zhejiang Province and the State Administration for Market Regulation · scholarships International Chinese Language Teacher, Zhejiang Provincial Type A, university)",
      ko_note="<b>2027-06-30 마감</b>·2027년 9월 초 등록·석 7개·박 2개 전공·석 3년·박 4년 · <b>중문 HSK 4급 180(국제중문교육 5급 180)/영문 IELTS 6.0·TOEFL 75·Duolingo 105</b> · 서류 15종(여권 2028-09-01 이후·체검 6개월·무범죄 3개월·2인치 흰 배경 사진·1분 자기소개 영상·마약 금지 서약서·재정보증) · <b>신청비 300위안(불환)</b>·학비 <b>석 22,000~25,000·박 30,000위안/학년</b>·기숙 4인 2,800·3인 3,000·2인 4,500(박사만)위안/학년 · 장학금 국제중문교사·저장성 정부 A류·교급",
      zh_note="<b>2027-06-30 截止</b>·2027 年 9 月初注册·硕士 7 个·博士 2 个专业·硕士 3 年·博士 4 年 · <b>中文 HSK 4 级 180（国际中文教育 5 级 180）/ 英文 IELTS 6.0·TOEFL 75·Duolingo 105</b> · 材料 15 项（护照 2028-09-01 以后·体检 6 个月·无犯罪记录 3 个月·2 寸白底照片·1 分钟自我介绍视频·禁毒承诺书·经济担保） · <b>报名费 300 元（不退）</b>·学费 <b>硕士 22,000~25,000·博士 30,000 元/学年</b>·宿舍 4 人间 2,800·3 人间 3,000·2 人间 4,500（仅博士）元/学年 · 奖学金 国际中文教师·浙江省政府 A 类·校级",
      en_note="<b>Deadline 30 June 2027</b> · registration early September 2027 · 7 master's and 2 doctoral majors · master's 3 years, doctorate 4 years · <b>Chinese HSK Level 4 180 (International Chinese Language Education Level 5 180) / English IELTS 6.0, TOEFL 75, Duolingo 105</b> · 15 documents (passport after 1 September 2028 · medical 6 months · non-criminal record 3 months · 2-inch white-background photo · 1-minute self-introduction video · anti-drug pledge · financial guarantee) · <b>application fee 300 RMB (non-refundable)</b> · tuition <b>master's 22,000–25,000, doctorate 30,000 RMB a year</b> · dormitory 4-person 2,800, 3-person 3,000, 2-person 4,500 (doctorate only) RMB a year · scholarships International Chinese Language Teacher, Zhejiang Provincial Type A, university"),
 dict(slug="chd-grad-2027", cafe=237, order=237, date="2027-06-15",
      ko_rot="장안대 2027 대학원", zh_rot="长安大学 2027 研究生", en_rot="Chang'an University 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="장안대 2027 국제학생 석·박사(2027년 9월 입학·중문·영문·자비 2027-06-15 마감·CSC B류 1차 2-28·2차 3-31·CSC A류 5-31·시안시 중앙아시아 5개국 4-30·일대일로·총장 5-31·비중국 국적·유효 여권·석 35세·박 40세 이하·학사(석)·석사(박)·중문 HSK 5급 180·영문 TOEFL 80·IELTS 6.0·Duolingo 100·서류 11종(여권 2028-03-01 이후·졸업증·학위증·성적표·학습·연구계획 800자·체검 6개월·무범죄 6개월·추천서 2통·지도교수 수락서(선택)·재정보증 5만 위안·학술 성과)·지원비 400위안(CSC·국제중문교사 600)·학비 석 21,000·박 30,000위안/년·기숙 2인 7,200위안/년·1951년·2000년 합병·교육부 직속·211·985 우세학과·쌍일류·26개 학원·박사점 13·석사점 35·ESI 1% 7분야)",
      zh="长安大学 2027 年国际学生硕士·博士（2027 年 9 月入学·中文·英文·自费 2027-06-15 截止·CSC B 类 一批 2-28·二批 3-31·CSC A 类 5-31·西安市中亚五国 4-30·一带一路·校长 5-31·非中国国籍·有效护照·硕士 35 周岁·博士 40 周岁以下·学士（硕士）·硕士（博士）·中文 HSK 5 级 180·英文 TOEFL 80·IELTS 6.0·Duolingo 100·材料 11 项（护照 2028-03-01 以后·毕业证·学位证·成绩单·学习·研究计划 800 字·体检 6 个月·无犯罪记录 6 个月·推荐信 2 封·导师接收函（可选）·经济担保 5 万元·学术成果）·报名费 400 元（CSC·国际中文教师 600）·学费 硕士 21,000·博士 30,000 元/年·宿舍 2 人间 7,200 元/年·1951 年·2000 年合并·教育部直属·211·985 优势学科·双一流·26 个学院·博士点 13·硕士点 35·ESI 1% 7 个学科）",
      en="Chang'an University 2027 international master's and doctorate (September 2027 entry · Chinese and English · self-funded deadline 15 June 2027 · CSC Type B first round 28 February, second round 31 March · CSC Type A 31 May · Xi'an Central Asia Five Countries 30 April · Belt and Road and President's 31 May · non-Chinese nationality · valid passport · master's under 35, doctorate under 40 · bachelor's (master's) · master's (doctorate) · Chinese HSK Level 5 180 · English TOEFL 80, IELTS 6.0, Duolingo 100 · 11 documents (passport after 1 March 2028, graduation and degree certificates, transcripts, study/research plan 800 characters, medical 6 months, non-criminal record 6 months, 2 recommendation letters, supervisor's acceptance letter (optional), financial guarantee 50,000 RMB, academic achievements) · application fee 400 RMB (CSC and International Chinese Language Teacher 600) · tuition master's 21,000, doctorate 30,000 RMB a year · dormitory 2-person 7,200 RMB a year · 1951 · merged 2000 · directly under the Ministry of Education · 211 · 985 advantaged disciplines · Double First-Class · 26 schools · 13 doctoral and 35 master's disciplines · 7 ESI top 1% disciplines)",
      ko_note="<b>자비 2027-06-15 마감</b>·2027년 9월 입학 · <b>CSC B류 1차 2-28·2차 3-31</b>(A류 5-31·시안시 중앙아시아 4-30·일대일로·총장 5-31) · 석 35세·박 40세 이하·학사(석)·석사(박) · <b>중문 HSK 5급 180·영문 TOEFL 80·IELTS 6.0·Duolingo 100</b> · 서류 11종(여권 2028-03-01 이후·학습·연구계획 800자·체검 6개월·무범죄 6개월·추천서 2통·재정보증 5만 위안) · <b>지원비 400위안(CSC·국제중문교사 600)·학비 석 21,000·박 30,000위안/년</b>·기숙 2인 7,200위안/년 · 장학금 중국정부(A·B)·국제중문교사·시안시·총장",
      zh_note="<b>自费 2027-06-15 截止</b>·2027 年 9 月入学 · <b>CSC B 类 一批 2-28·二批 3-31</b>（A 类 5-31·西安市中亚五国 4-30·一带一路·校长 5-31） · 硕士 35 周岁·博士 40 周岁以下·学士（硕士）·硕士（博士） · <b>中文 HSK 5 级 180·英文 TOEFL 80·IELTS 6.0·Duolingo 100</b> · 材料 11 项（护照 2028-03-01 以后·学习·研究计划 800 字·体检 6 个月·无犯罪记录 6 个月·推荐信 2 封·经济担保 5 万元） · <b>报名费 400 元（CSC·国际中文教师 600）·学费 硕士 21,000·博士 30,000 元/年</b>·宿舍 2 人间 7,200 元/年 · 奖学金 中国政府（A·B）·国际中文教师·西安市·校长",
      en_note="<b>Self-funded deadline 15 June 2027</b> · September 2027 entry · <b>CSC Type B first round 28 February, second round 31 March</b> (Type A 31 May · Xi'an Central Asia Five Countries 30 April · Belt and Road and President's 31 May) · master's under 35, doctorate under 40 · bachelor's (master's) · master's (doctorate) · <b>Chinese HSK Level 5 180 · English TOEFL 80, IELTS 6.0, Duolingo 100</b> · 11 documents (passport after 1 March 2028 · study/research plan 800 characters · medical 6 months · non-criminal record 6 months · 2 recommendation letters · financial guarantee 50,000 RMB) · <b>application fee 400 RMB (CSC and International Chinese Language Teacher 600) · tuition master's 21,000, doctorate 30,000 RMB a year</b> · dormitory 2-person 7,200 RMB a year · scholarships Chinese Government (A, B), International Chinese Language Teacher, Xi'an municipal, President's"),
]

U = []

SHORT = {
    'hljucm-grad-2027': ('흑룡강중의약대 석사', '黑龙江中医药大学 硕士', 'Heilongjiang University of Chinese Medicine Master'),
    'tjutcm-grad-2027': ('천진중의약대 대학원', '天津中医药大学 研究生', 'Tianjin University of TCM Graduate'),
    'jlart-grad-2027': ('길림예술학원 석사', '吉林艺术学院 硕士', 'Jilin University of Arts Master'),
    'lnutcm-grad-2027': ('랴오닝중의약대 석사', '辽宁中医药大学 硕士', 'Liaoning University of TCM Master'),
    'cjlu-grad-2027': ('중국계량대 대학원', '中国计量大学 研究生', 'China Jiliang University Graduate'),
    'chd-grad-2027': ('장안대 대학원', '长安大学 研究生', "Chang'an University Graduate"),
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
    TODAY = '2026-12-29'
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
        d['version'] = '2026-12-29d'
        d['updated'] = '2026-12-29 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
