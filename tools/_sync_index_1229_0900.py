# -*- coding: utf-8 -*-
"""2026-12-29 09:00 동기화 — 3개 언어 첫 화면에 신규 12곳(카페 V6Iw/210~218·220~222) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
V6Iw/212(호북대)·V6Iw/218(신강대)는 카페 글에 마감일이 없어
rot·마감 배너에서는 빼고 표 행은 '마감일 미정'으로 넣는다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="ctbu-grad-2027", cafe=210, order=210, date="2027-05-30",
      ko_rot="충칭공상대 2027 대학원", zh_rot="重庆工商大学 2027 研究生", en_rot="Chongqing Technology and Business University 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="충칭공상대 2027 국제학생 학부·석·박사(2027-03-01~05-30·2027년 9월 입학·학부 4년·석 2~3년(MBA 2년)·박 3~4년·중문(MBA 영문)·박사 중·영문·석 학사·자비 40세·시장장학 35세 이하·박 석사·자비 45세·시장장학 40세 이하·중문 HSK 5급 180·영문 IELTS 6.0·TOEFL 80·박사 연구계획·일부 지도교수 수락·학부 CSCA 필수·서류 11종(학습·연구계획 1,000자·추천서 2통·체검 6개월·무범죄 6개월)·등록비 300위안 불환·학비 학부 15,000·석 25,000·MBA 30,000·한어연수 12,000위안/년·기숙 1인 5,000·2인 2,500위안/년·보험 800·충칭시 시장장학금 학부 25,000·석 30,000·박 34,000위안/년·교장장학금 전액/반액/1/3·1952년·시립 유일 공립 재경류·2024년 박사학위 수여 단위)",
      zh="重庆工商大学 2027 年国际学生本科·硕士·博士（2027-03-01~05-30·2027 年 9 月入学·本科 4 年·硕士 2~3 年（MBA 2 年）·博士 3~4 年·中文（MBA 英文）·博士中英文·硕士 学士·自费 40 岁/市长奖学金 35 岁以下·博士 硕士·自费 45 岁/市长奖学金 40 岁以下·中文 HSK 5 级 180·英文 IELTS 6.0·TOEFL 80·博士研究计划·部分专业导师接收·本科 CSCA 必备·材料 11 项（学习·研究计划 1,000 字·推荐信 2 封·体检表 6 个月·无犯罪记录 6 个月）·注册费 300 元不退·学费 本科 15,000·硕士 25,000·MBA 30,000·汉语进修 12,000 元/年·宿舍 1 人间 5,000·2 人间 2,500 元/年·保险 800·重庆市市长奖学金 本科 25,000·硕士 30,000·博士 34,000 元/年·校长奖学金 全免/半免/1/3·1952 年·市属唯一公办财经类·2024 年博士学位授予单位）",
      en="Chongqing Technology and Business University 2027 international bachelor's, master's and PhD (application 1 March – 30 May 2027 · entry September 2027 · bachelor's 4 years · master's 2–3 years (MBA 2) · PhD 3–4 years · Chinese-taught (MBA English) · PhD Chinese and English · master's: bachelor's, self-funded under 40, Mayor Scholarship under 35 · PhD: master's, self-funded under 45, Mayor Scholarship under 40 · Chinese HSK Level 5 180 · English IELTS 6.0, TOEFL 80 · PhD research plan, some majors need supervisor acceptance · CSCA required for bachelor's · 11 documents (study and research plan 1,000 characters, 2 recommendation letters, medical form 6 months, non-criminal record 6 months) · registration fee 300 RMB non-refundable · tuition bachelor's 15,000, master's 25,000, MBA 30,000, Chinese language 12,000 RMB a year · dormitory single 5,000, double 2,500 RMB a year · insurance 800 · Chongqing Mayor Scholarship bachelor's 25,000, master's 30,000, PhD 34,000 RMB a year · President Scholarship full, half or one-third · 1952 · the only municipal public finance-and-economics university · doctoral degree award unit 2024)",
      ko_note="<b>2027-03-01~05-30 마감</b>·2027년 9월 입학 · <b>석 2~3년(MBA 2년)·박 3~4년</b>·중문(MBA 영문)·박사 중·영문 · <b>중문 HSK 5급 180 / 영문 IELTS 6.0·TOEFL 80</b>·석 자비 40세·시장장학 35세·박 자비 45세·시장장학 40세 이하 · 서류 11종(연구계획 1,000자·추천서 2통·체검 6개월·무범죄 6개월)·<b>학부 CSCA 필수</b> · 등록비 300위안(불환)·학비 <b>석 25,000·MBA 30,000위안/년</b>·기숙 2인 2,500위안/년 · 충칭시 시장장학금 <b>석 30,000·박 34,000위안/년</b>·교장장학금 전액/반액/1/3",
      zh_note="<b>2027-03-01~05-30 截止</b>·2027 年 9 月入学 · <b>硕士 2~3 年（MBA 2 年）·博士 3~4 年</b>·中文（MBA 英文）·博士中英文 · <b>中文 HSK 5 级 180 / 英文 IELTS 6.0·TOEFL 80</b>·硕士 自费 40 岁·市长奖学金 35 岁·博士 自费 45 岁·市长奖学金 40 岁以下 · 材料 11 项（研究计划 1,000 字·推荐信 2 封·体检表 6 个月·无犯罪记录 6 个月）·<b>本科 CSCA 必备</b> · 注册费 300 元（不退）·学费 <b>硕士 25,000·MBA 30,000 元/年</b>·宿舍 2 人间 2,500 元/年 · 重庆市市长奖学金 <b>硕士 30,000·博士 34,000 元/年</b>·校长奖学金 全免/半免/1/3",
      en_note="<b>Deadline 30 May 2027 (application from 1 March)</b> · entry September 2027 · <b>master's 2–3 years (MBA 2), PhD 3–4</b> · Chinese-taught (MBA English), PhD Chinese and English · <b>Chinese HSK Level 5 180 / English IELTS 6.0, TOEFL 80</b> · master's self-funded under 40, Mayor Scholarship under 35; PhD self-funded under 45, Mayor Scholarship under 40 · 11 documents (research plan 1,000 characters, 2 recommendation letters, medical form 6 months, non-criminal record 6 months) · <b>CSCA required for bachelor's</b> · registration fee 300 RMB (non-refundable) · tuition <b>master's 25,000, MBA 30,000 RMB a year</b> · dormitory double 2,500 RMB a year · Chongqing Mayor Scholarship <b>master's 30,000, PhD 34,000 RMB a year</b> · President Scholarship full, half or one-third"),
 dict(slug="cqupt-grad-2027", cafe=211, order=211, date="2027-05-30",
      ko_rot="충칭우전대 2027 대학원", zh_rot="重庆邮电大学 2027 研究生", en_rot="Chongqing University of Posts and Telecommunications 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="충칭우전대 2027-2028 국제학생 석·박사(자비 2027-05-30·CSC 고수평 2027-02-15 기관코드 10617·기타 CSC B류 2027-03-30·시장·교장장학금 2027-04-30·2027년 9월 입학·석 3년·박 4년·전일제·중문·영문·석 학사 35세·박 석사 40세 이하·중문 HSK 5급·영문 IELTS 6.0·TOEFL 75·연구계획 석 1,000자·박 1,500자·서류 11종(체검 6개월·무범죄·경제 보증)·등록비 400위안·학비 석 20,000·박 30,000위안/년·기숙 공동실 약 5,000·2인 스위트 약 6,700·1인 약 10,000위안/년·CSC 고수평 생활비 석 월 3,000·박 월 3,500·충칭시 시장장학금 석 30,000·박 35,000위안/년·교장장학금 1등 10,000·2등 8,000위안/년·1950년·중국 4대 우전·공업정보화부·충칭시 공동건설·ESI 1% 4개)",
      zh="重庆邮电大学 2027-2028 年国际学生硕士·博士（自费 2027-05-30·CSC 高水平 2027-02-15 机构代码 10617·其他 CSC B 类 2027-03-30·市长·校长奖学金 2027-04-30·2027 年 9 月入学·硕士 3 年·博士 4 年·全日制·中文·英文·硕士 学士 35 岁·博士 硕士 40 岁以下·中文 HSK 5 级·英文 IELTS 6.0·TOEFL 75·研究计划 硕士 1,000 字·博士 1,500 字·材料 11 项（体检表 6 个月·无犯罪·经济担保）·注册费 400 元·学费 硕士 20,000·博士 30,000 元/年·宿舍 普通房间约 5,000·2 人间套房约 6,700·单人 约 10,000 元/年·CSC 高水平生活费 硕士 月 3,000·博士 月 3,500·重庆市市长奖学金 硕士 30,000·博士 35,000 元/年·校长奖学金 一等 10,000·二等 8,000 元/年·1950 年·中国四大邮电高校·工信部·重庆市共建·ESI 前 1% 4 个）",
      en="Chongqing University of Posts and Telecommunications 2027-2028 international master's and PhD (self-funded 30 May 2027 · CSC High-Level 15 February 2027 agency code 10617 · other CSC Type B 30 March 2027 · Mayor and President scholarships 30 April 2027 · entry September 2027 · master's 3 years · PhD 4 years · full-time · Chinese and English · master's: bachelor's under 35, PhD: master's under 40 · Chinese HSK Level 5 · English IELTS 6.0, TOEFL 75 · research plan master's 1,000 characters, PhD 1,500 · 11 documents (medical form 6 months, non-criminal record, financial guarantee) · registration fee 400 RMB · tuition master's 20,000, PhD 30,000 RMB a year · dormitory shared about 5,000, twin suite about 6,700, single about 10,000 RMB a year · CSC High-Level stipend master's 3,000, PhD 3,500 RMB a month · Chongqing Mayor Scholarship master's 30,000, PhD 35,000 RMB a year · President Scholarship first class 10,000, second 8,000 RMB a year · 1950 · one of China's four great posts and telecom universities · co-built by MIIT and Chongqing · 4 ESI top 1% disciplines)",
      ko_note="<b>자비 2027-05-30 마감</b>·<b>CSC 고수평 2027-02-15 마감(10617)</b>·기타 CSC B류 3-30·시장·교장장학금 4-30·2027년 9월 입학 · <b>석 3년·박 4년</b>·전일제·중문·영문 · <b>중문 HSK 5급 / 영문 IELTS 6.0·TOEFL 75</b>·석 35세·박 40세 이하 · <b>연구계획 硕士 1,000자·博士 1,500자</b>·서류 11종(체검 6개월·무범죄·경제 보증) · 등록비 400위안·학비 <b>석 20,000·박 30,000위안/년</b>·기숙 2인 스위트 약 6,700위안/년 · CSC 고수평 <b>석 월 3,000·박 월 3,500</b>·충칭시 시장장학금 <b>석 30,000·박 35,000위안/년</b>·교장장학금 1등 10,000·2등 8,000",
      zh_note="<b>自费 2027-05-30 截止</b>·<b>CSC 高水平 2027-02-15 截止（10617）</b>·其他 CSC B 类 3-30·市长·校长奖学金 4-30·2027 年 9 月入学 · <b>硕士 3 年·博士 4 年</b>·全日制·中文·英文 · <b>中文 HSK 5 级 / 英文 IELTS 6.0·TOEFL 75</b>·硕士 35 岁·博士 40 岁以下 · <b>研究计划 硕士 1,000 字·博士 1,500 字</b>·材料 11 项（体检表 6 个月·无犯罪·经济担保） · 注册费 400 元·学费 <b>硕士 20,000·博士 30,000 元/年</b>·宿舍 2 人间套房约 6,700 元/年 · CSC 高水平 <b>硕士 月 3,000·博士 月 3,500</b>·重庆市市长奖学金 <b>硕士 30,000·博士 35,000 元/年</b>·校长奖学金 一等 10,000·二等 8,000",
      en_note="<b>Self-funded deadline 30 May 2027</b> · <b>CSC High-Level 15 February 2027 (10617)</b> · other CSC Type B 30 March · Mayor and President scholarships 30 April · entry September 2027 · <b>master's 3 years, PhD 4 years</b> · full-time · Chinese and English · <b>Chinese HSK Level 5 / English IELTS 6.0, TOEFL 75</b> · master's under 35, PhD under 40 · <b>research plan master's 1,000 characters, PhD 1,500</b> · 11 documents (medical form 6 months, non-criminal record, financial guarantee) · registration fee 400 RMB · tuition <b>master's 20,000, PhD 30,000 RMB a year</b> · dormitory twin suite about 6,700 RMB a year · CSC High-Level <b>master's 3,000, PhD 3,500 RMB a month</b> · Chongqing Mayor Scholarship <b>master's 30,000, PhD 35,000 RMB a year</b> · President Scholarship first 10,000, second 8,000"),
 dict(slug="gxnu-grad-2027", cafe=213, order=213, date="2027-06-15",
      ko_rot="광시사범대 2027 대학원", zh_rot="广西师范大学 2027 研究生", en_rot="Guangxi Normal University 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="광시사범대 2027-2028 국제학생 석·박사(2027-02-20~06-15 23:59·2027년 가을 입학·석 33개·박 17개 전공·석 3년(중국언어문학·국제중문교육 2년)·박 3년(소프트웨어공학·체육학 4년)·중문·영문(석 물리학·인공지능·박 화학·물리학)·석 학사 35세·박 석사 40세 이하·중문 HSK 4급·학부 18~30세·HSK 4급·CSCA(전문중문+수학)·국적 특례(여권 4년·최근 4년 해외 24개월)·서류 8종(연구계획 중·영문·추천서 2통 부교수 이상·체검·무범죄·HSK 4급)·등록비 400위안 불환·학비 석 인문사회·상과 18,000·이공 20,000·예술 27,000·박 22,000·25,000·33,000위안/년·기숙 1호동 3인 3,700·2인 5,000·2호동 2인 8,400위안/학년(교내만)·거류허가 400·보험 800·체육검사 300·1932년 구이린·왕성 캠퍼스 명 정강왕성 자리·국제학생 1,600여 명)",
      zh="广西师范大学 2027-2028 年国际学生硕士·博士（2027-02-20~06-15 23:59·2027 年秋季入学·硕士 33 个·博士 17 个专业·硕士 3 年（中国语言文学·国际中文教育 2 年）·博士 3 年（软件工程·体育学 4 年）·中文·英文（硕士 物理学·人工智能·博士 化学·物理学）·硕士 学士 35 岁·博士 硕士 40 岁以下·中文 HSK 4 级·本科 18~30 岁·HSK 4 级·CSCA（专业中文+数学）·国籍认定：护照 4 年·近 4 年境外 24 个月·材料 8 项（研究计划中英文·推荐信 2 封副教授以上·体检表·无犯罪记录·HSK 4 级）·注册费 400 元不退·学费 硕士 人文社科·商科 18,000·理工 20,000·艺术 27,000·博士 22,000·25,000·33,000 元/年·宿舍 1 号楼 3 人间 3,700·2 人间 5,000·2 号楼 2 人间 8,400 元/学年（仅校内）·居留许可 400·保险 800·体检 300·1932 年桂林·王城校区 明靖江王府旧址·国际学生 1,600 余人）",
      en="Guangxi Normal University 2027-2028 international master's and PhD (application 20 February – 15 June 2027, 23:59 · entry autumn 2027 · 33 master's and 17 PhD majors · master's 3 years (Chinese language and literature, international Chinese education 2 years) · PhD 3 years (software engineering, sport science 4 years) · Chinese and English (master's physics, AI; PhD chemistry, physics) · master's: bachelor's under 35, PhD: master's under 40 · Chinese HSK Level 4 · bachelor's aged 18–30, HSK Level 4, CSCA (major Chinese and mathematics) · nationality rule: passport 4 years, 24 months abroad in the last 4 years · 8 documents (research plan in Chinese and English, 2 recommendation letters from associate professors or above, medical form, non-criminal record, HSK Level 4) · registration fee 400 RMB non-refundable · tuition master's humanities and business 18,000, science and engineering 20,000, arts 27,000; PhD 22,000, 25,000, 33,000 RMB a year · dormitory building 1 triple 3,700, double 5,000; building 2 double 8,400 RMB a year (on campus only) · residence permit 400 · insurance 800 · medical check 300 · 1932 Guilin · Wangcheng campus on the Ming Jingjiang Prince's Palace site · 1,600+ international students)",
      ko_note="<b>2027-02-20~06-15 23:59 마감</b>·2027년 가을 입학 · <b>석 33개·박 17개 전공</b>·석 3년(중국언어문학·국제중문교육 2년)·박 3년(소프트웨어공학·체육학 4년) · <b>중문 HSK 4급</b>·영문 석 물리학·인공지능·박 화학·물리학 · <b>석 35세·박 40세 이하</b>·서류 8종(연구계획 중·영문·추천서 2통 부교수 이상·체검·무범죄·HSK 4급) · 등록비 400위안(불환)·학비 <b>석 18,000~27,000·박 22,000~33,000위안/년</b>·기숙 3,700~8,400위안/학년(교내만·외숙 불가)·거류허가 400·보험 800·체육검사 300 · 1932년 구이린·왕성 캠퍼스 명 정강왕성 자리·국제학생 1,600여 명 · 장학금은 별도 공지",
      zh_note="<b>2027-02-20~06-15 23:59 截止</b>·2027 年秋季入学 · <b>硕士 33 个·博士 17 个专业</b>·硕士 3 年（中国语言文学·国际中文教育 2 年）·博士 3 年（软件工程·体育学 4 年） · <b>中文 HSK 4 级</b>·英文 硕士 物理学·人工智能·博士 化学·物理学 · <b>硕士 35 岁·博士 40 岁以下</b>·材料 8 项（研究计划中英文·推荐信 2 封副教授以上·体检表·无犯罪记录·HSK 4 级） · 注册费 400 元（不退）·学费 <b>硕士 18,000~27,000·博士 22,000~33,000 元/年</b>·宿舍 3,700~8,400 元/学年（仅校内·不可外宿）·居留许可 400·保险 800·体检 300 · 1932 年桂林·王城校区 明靖江王府旧址·国际学生 1,600 余人 · 奖学金另行通知",
      en_note="<b>Deadline 15 June 2027, 23:59 (application from 20 February)</b> · entry autumn 2027 · <b>33 master's and 17 PhD majors</b> · master's 3 years (Chinese language and literature, international Chinese education 2 years), PhD 3 years (software engineering, sport science 4 years) · <b>Chinese HSK Level 4</b> · English: master's physics and AI, PhD chemistry and physics · <b>master's under 35, PhD under 40</b> · 8 documents (research plan in Chinese and English, 2 recommendation letters from associate professors or above, medical form, non-criminal record, HSK Level 4) · registration fee 400 RMB (non-refundable) · tuition <b>master's 18,000–27,000, PhD 22,000–33,000 RMB a year</b> · dormitory 3,700–8,400 RMB a year (on campus only, no off-campus) · residence permit 400 · insurance 800 · medical check 300 · 1932 Guilin · Wangcheng campus on the Ming Jingjiang Prince's Palace site · 1,600+ international students · scholarships per separate notice"),
 dict(slug="kmmu-grad-2027", cafe=214, order=214, date="2027-07-31",
      ko_rot="곤명의과대 2027 대학원", zh_rot="昆明医科大学 2027 研究生", en_rot="Kunming Medical University 2027 Graduate",
      ko_date="2027년 7월 31일", zh_date="2027年7月31日", en_date="31 July 2027",
      ko="곤명의과대 2027 국제학생 석·박사(자비 2027-01-01~07-31·비학력 연중·CSC 고수평 2026-11-25~2027-01-03 기관코드 10678·윈난성 정부장학금 2026-12-01~2027-01-31·2027년 9월 입학(영문 MBBS 10월)·석 91개·박 57개 전형 항목·박사 4년·중문 HSK 4급·영문 IELTS 6.0(소항목 5.0)·TOEFL 76(15)·전문석사 HSK 4급 필수·석 학사 18~35세·박 석사 20~45세·학부 CSCA(수학·화학)·서류 10종(체검+혈액·공증 학력·학습계획 1,000자·추천서 2통·경제 담보·무범죄 6개월)·등록비 500위안·학비 석 40,000·박 45,000·학부 중문 24,000·MBBS 35,000위안/년·기숙 2인 2,400·4인 1,200위안/년·보험 800·체검 500·거류허가 400·CSC 생활비 석 월 3,000·박 월 3,500·윈난성 장학금 1,400·1,700·2,000·자비 신입 장학금 최대 10개월·학업 장학금 70%·1933년·윈난성 성속 중점·ESI 1% 8개·부속병원 4)·",
      zh="昆明医科大学 2027 年国际学生硕士·博士（自费 2027-01-01~07-31·非学历全年·CSC 高水平 2026-11-25~2027-01-03 机构代码 10678·云南省政府奖学金 2026-12-01~2027-01-31·2027 年 9 月入学（英文 MBBS 10 月）·硕士 91 个·博士 57 个目录条目·博士 4 年·中文 HSK 4 级·英文 IELTS 6.0（单项 5.0）·TOEFL 76（15）·专业硕士 HSK 4 级必备·硕士 学士 18~35 岁·博士 硕士 20~45 岁·本科 CSCA（数学·化学）·材料 10 项（体检表+血液检查·公证学历·学习计划 1,000 字·推荐信 2 封·经济担保·无犯罪记录 6 个月）·注册费 500 元·学费 硕士 40,000·博士 45,000·本科 中文 24,000·MBBS 35,000 元/年·宿舍 2 人间 2,400·4 人间 1,200 元/年·保险 800·体检 500·居留许可 400·CSC 生活费 硕士 月 3,000·博士 月 3,500·云南省政府奖学金 1,400·1,700·2,000·自费新生奖学金 最多 10 个月·学业奖学金 70%·1933 年·云南省属重点·ESI 前 1% 8 个·附属医院 4 所）",
      en="Kunming Medical University 2027 international master's and PhD (self-funded 1 January – 31 July 2027 · non-degree year-round · CSC High-Level 25 November 2026 – 3 January 2027 agency code 10678 · Yunnan Provincial Government Scholarship 1 December 2026 – 31 January 2027 · entry September 2027 (English MBBS October) · 91 master's and 57 PhD catalogue items · PhD 4 years · Chinese HSK Level 4 · English IELTS 6.0 (each 5.0), TOEFL 76 (15) · professional master's requires HSK Level 4 · master's: bachelor's aged 18–35, PhD: master's aged 20–45 · bachelor's CSCA (mathematics and chemistry) · 10 documents (medical form and blood test, notarised degrees, study plan 1,000 characters, 2 recommendation letters, financial guarantee, non-criminal record 6 months) · registration fee 500 RMB · tuition master's 40,000, PhD 45,000, bachelor's Chinese 24,000, MBBS 35,000 RMB a year · dormitory double 2,400, four-bed 1,200 RMB a year · insurance 800 · medical check 500 · residence permit 400 · CSC stipend master's 3,000, PhD 3,500 RMB a month · Yunnan Provincial Government Scholarship 1,400, 1,700, 2,000 · self-funded freshman scholarship up to 10 months · academic scholarship 70% · 1933 · Yunnan provincial key university · 8 ESI top 1% disciplines · 4 affiliated hospitals)",
      ko_note="<b>자비 2027-01-01~07-31 마감</b>·<b>CSC 고수평 2027-01-03 마감(10678)</b>·윈난성 정부장학금 2027-01-31·2027년 9월 입학 · <b>석 91·박 57개 전형 항목</b>·박사 4년 · <b>중문 HSK 4급 / 영문 IELTS 6.0(5.0)·TOEFL 76(15)</b>·전문석사 HSK 4급 필수 · <b>석 18~35세·박 20~45세</b>·서류 10종(체검+혈액·공증 학력·학습계획 1,000자·추천서 2통·경제 담보·무범죄 6개월) · 등록비 500위안·학비 <b>석 40,000·박 45,000위안/년</b>·기숙 2인 2,400·4인 1,200위안/년 · CSC <b>석 월 3,000·박 월 3,500</b>·윈난성 1,400·1,700·2,000·자비 신입 장학금 최대 10개월·학업 장학금 70%",
      zh_note="<b>自费 2027-01-01~07-31 截止</b>·<b>CSC 高水平 2027-01-03 截止（10678）</b>·云南省政府奖学金 2027-01-31·2027 年 9 月入学 · <b>硕士 91·博士 57 个目录条目</b>·博士 4 年 · <b>中文 HSK 4 级 / 英文 IELTS 6.0（5.0）·TOEFL 76（15）</b>·专业硕士 HSK 4 级必备 · <b>硕士 18~35 岁·博士 20~45 岁</b>·材料 10 项（体检表+血液检查·公证学历·学习计划 1,000 字·推荐信 2 封·经济担保·无犯罪记录 6 个月） · 注册费 500 元·学费 <b>硕士 40,000·博士 45,000 元/年</b>·宿舍 2 人间 2,400·4 人间 1,200 元/年 · CSC <b>硕士 月 3,000·博士 月 3,500</b>·云南省政府奖学金 1,400·1,700·2,000·自费新生奖学金 最多 10 个月·学业奖学金 70%",
      en_note="<b>Self-funded deadline 31 July 2027 (from 1 January)</b> · <b>CSC High-Level 3 January 2027 (10678)</b> · Yunnan Provincial Government Scholarship 31 January · entry September 2027 · <b>91 master's and 57 PhD catalogue items</b> · PhD 4 years · <b>Chinese HSK Level 4 / English IELTS 6.0 (5.0), TOEFL 76 (15)</b> · professional master's requires HSK Level 4 · <b>master's aged 18–35, PhD aged 20–45</b> · 10 documents (medical form and blood test, notarised degrees, study plan 1,000 characters, 2 recommendation letters, financial guarantee, non-criminal record 6 months) · registration fee 500 RMB · tuition <b>master's 40,000, PhD 45,000 RMB a year</b> · dormitory double 2,400, four-bed 1,200 RMB a year · CSC <b>master's 3,000, PhD 3,500 RMB a month</b> · Yunnan 1,400, 1,700, 2,000 · self-funded freshman scholarship up to 10 months · academic scholarship 70%"),
 dict(slug="sdutcm-grad-2027", cafe=215, order=215, date="2027-06-30",
      ko_rot="산둥중의약대 2027 대학원", zh_rot="山东中医药大学 2027 研究生", en_rot="Shandong University of Traditional Chinese Medicine 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="산둥중의약대 2027 국제학생 석·박사(매년 6-30 전 접수·예과 가을 3-1~6-15·봄 10-15~12-31·특색·방청 연중·석 32개(중문 25·영문 7)·박 20개(중문 18·영문 2)·모두 3년·중문 HSK 5급 180·영문 IELTS 6.0·TOEFL 80(MyBest 80·Essentials 8·Duolingo 90·CEFR B2)·석 학사·박 석사·학습계획 학부 500·석 1,500·박 2,500자·추천서 2통·체검(3개월 이상·60세 이상)·무범죄 6개월·온라인 면접+필기(석·박)·등록 시 원본 확인·학비 학부 23,000·석 30,000·박 38,000·예과 15,000·방청 10,000위안/년·기숙 장칭 2인 4,000·1인 8,000·국제의학센터 2인 1,500위안(침대·학년)·보험 800위안/년 필수·1958년·국가중점학과 3·박사 일급 4·ESI 1% 4과목(약리·독리 2‰)·산둥성 정부·교장·편작 장학금(매년 9~10월))",
      zh="山东中医药大学 2027 年国际学生硕士·博士（每年 6-30 前申请·预科 秋季 3-1~6-15·春季 10-15~12-31·特色·旁听全年·硕士 32 个（中文 25·英文 7）·博士 20 个（中文 18·英文 2）·均 3 年·中文 HSK 5 级 180·英文 IELTS 6.0·TOEFL 80（MyBest 80·Essentials 8·Duolingo 90·CEFR B2）·硕士 学士·博士 硕士·学习计划 本科 500·硕士 1,500·博士 2,500 字·推荐信 2 封·体检表（3 个月以上·60 岁以上）·无犯罪记录 6 个月·在线面试+笔试（硕·博）·注册时核验原件·学费 本科 23,000·硕士 30,000·博士 38,000·预科 15,000·旁听 10,000 元/年·宿舍 长清 2 人间 4,000·1 人间 8,000·国际医学中心 2 人间 1,500 元（床位·学年）·保险 800 元/年 必交·1958 年·国家重点学科 3·一级学科博士点 4·ESI 前 1% 4 科（药理·毒理 2‰）·山东省政府·校长·扁鹊奖学金（每年 9~10 月））",
      en="Shandong University of Traditional Chinese Medicine 2027 international master's and PhD (apply by 30 June each year · preparatory autumn 1 March–15 June, spring 15 October–31 December · special and visiting year-round · 32 master's (25 Chinese, 7 English) and 20 PhD (18 Chinese, 2 English) majors · all 3 years · Chinese HSK Level 5 180 · English IELTS 6.0, TOEFL 80 (MyBest 80, Essentials 8, Duolingo 90, CEFR B2) · master's: bachelor's, PhD: master's · study plan bachelor's 500, master's 1,500, PhD 2,500 characters · 2 recommendation letters · medical form (stays over 3 months, age 60+) · non-criminal record 6 months · online interview and written test (master's, PhD) · originals checked at registration · tuition bachelor's 23,000, master's 30,000, PhD 38,000, preparatory 15,000, visiting 10,000 RMB a year · dormitory Changqing double 4,000, single 8,000; International Medical Centre double 1,500 RMB (bed, academic year) · insurance 800 RMB a year compulsory · 1958 · 3 national key disciplines · 4 first-level doctoral disciplines · 4 ESI top 1% subjects (pharmacology and toxicology 2‰) · Shandong provincial, President and Bian Que scholarships (September–October each year))",
      ko_note="<b>매년 6-30 전 마감</b>·예과 가을 3-1~6-15·봄 10-15~12-31·특색·방청 연중 · <b>석 32개(중문 25·영문 7)·박 20개(중문 18·영문 2)</b>·모두 3년 · <b>중문 HSK 5급 180 / 영문 IELTS 6.0·TOEFL 80</b>(Duolingo 90·CEFR B2) · 석 학사·박 석사·<b>학습계획 학부 500·석 1,500·박 2,500자</b>·추천서 2통·체검(3개월 이상·60세 이상)·무범죄 6개월 · 온라인 면접+필기(석·박)·등록 시 원본 확인 · 학비 <b>석 30,000·박 38,000위안/년</b>·기숙 장칭 2인 4,000·1인 8,000·국제의학센터 2인 1,500위안(침대·학년)·보험 800위안/년 필수 · 산둥성 정부·교장·편작 장학금(매년 9~10월)",
      zh_note="<b>每年 6-30 前截止</b>·预科 秋季 3-1~6-15·春季 10-15~12-31·特色·旁听全年 · <b>硕士 32 个（中文 25·英文 7）·博士 20 个（中文 18·英文 2）</b>·均 3 年 · <b>中文 HSK 5 级 180 / 英文 IELTS 6.0·TOEFL 80</b>（Duolingo 90·CEFR B2） · 硕士 学士·博士 硕士·<b>学习计划 本科 500·硕士 1,500·博士 2,500 字</b>·推荐信 2 封·体检表（3 个月以上·60 岁以上）·无犯罪记录 6 个月 · 在线面试+笔试（硕·博）·注册时核验原件 · 学费 <b>硕士 30,000·博士 38,000 元/年</b>·宿舍 长清 2 人间 4,000·1 人间 8,000·国际医学中心 2 人间 1,500 元（床位·学年）·保险 800 元/年 必交 · 山东省政府·校长·扁鹊奖学金（每年 9~10 月）",
      en_note="<b>Deadline 30 June each year</b> · preparatory autumn 1 March–15 June, spring 15 October–31 December · special and visiting year-round · <b>32 master's (25 Chinese, 7 English) and 20 PhD (18 Chinese, 2 English) majors</b> · all 3 years · <b>Chinese HSK Level 5 180 / English IELTS 6.0, TOEFL 80</b> (Duolingo 90, CEFR B2) · master's: bachelor's, PhD: master's · <b>study plan bachelor's 500, master's 1,500, PhD 2,500 characters</b> · 2 recommendation letters · medical form (stays over 3 months, age 60+) · non-criminal record 6 months · online interview and written test (master's, PhD) · originals checked at registration · tuition <b>master's 30,000, PhD 38,000 RMB a year</b> · dormitory Changqing double 4,000, single 8,000; International Medical Centre double 1,500 RMB (bed, academic year) · insurance 800 RMB a year compulsory · Shandong provincial, President and Bian Que scholarships (September–October each year)"),
 dict(slug="ysu-grad-2027", cafe=216, order=216, date="2027-06-15",
      ko_rot="연산대 2027 대학원", zh_rot="燕山大学 2027 研究生", en_rot="Yanshan University 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="연산대 2027 국제학생 석·박사(자비 2027-06-15·봄학기 어학연수만 12-25·총장장학금 2027-05-30·CSC 고수평 B유형 10216 5-30 석·박 5명·2027년 9월 입학·석 30개(영 6·중영 12·중 12)·박 16개(영 5·중영 9·중 2)·석 3년·박 4년·18세 이상(2009-09-01 이전 출생)·석 학사 35세·박 석사 40세 이하·중문 신HSK 4급(졸업 시 5급·국제중문교육 석사 6급)·영문 IELTS 6.0(5.5)·TOEFL 85(20)·GRE 300·Duolingo 95·입학 후 영어 테스트·석·박 지도교수 영수서·연구계획·이력서·서류 12종(체검 6개월·무범죄 6개월·자금 5,000달러·추천서 2통·여권 2028-03-01 이후)·지원비 석·박 800위안·학비 석 중문 19,800·영문 24,800·박 23,100·28,100위안/년·기숙 2인 10,600·3인 7,066위안/년·보험 12개월 1,000~1,200·CSC·국제중문교사·허베이성·총장장학금(학비·기숙+석 월 1,000·박 월 2,000×12개월)·1920년 하얼빈공업대 기원·전국 중점·ESI 1% 6개(공학 1‰))",
      zh="燕山大学 2027 年国际学生硕士·博士（自费 2027-06-15·春季汉语进修 12-25·校长奖学金 2027-05-30·CSC 高水平 B 类 10216 5-30 硕士·博士 5 名·2027 年 9 月入学·硕士 30 个（英文 6·中英 12·中文 12）·博士 16 个（英文 5·中英 9·中文 2）·硕士 3 年·博士 4 年·18 岁以上（2009-09-01 前出生）·硕士 学士 35 岁·博士 硕士 40 岁以下·中文 新 HSK 4 级（毕业时 5 级·国际中文教育硕士 6 级）·英文 IELTS 6.0（5.5）·TOEFL 85（20）·GRE 300·Duolingo 95·入学后英语测试·硕士·博士 导师同意书·研究计划·简历·材料 12 项（体检 6 个月·无犯罪记录 6 个月·资金 5,000 美元·推荐信 2 封·护照 2028-03-01 以后）·申请费 硕士·博士 800 元·学费 硕士 中文 19,800·英文 24,800·博士 23,100·28,100 元/年·宿舍 2 人间 10,600·3 人间 7,066 元/年·保险 12 个月 1,000~1,200·CSC·国际中文教师·河北省·校长奖学金（学费·宿舍+硕士 月 1,000·博士 月 2,000×12 个月）·1920 年哈工大源起·全国重点·ESI 前 1% 6 个（工程 前 1‰））",
      en="Yanshan University 2027 international master's and PhD (self-funded 15 June 2027 · spring Chinese language only 25 December · President Scholarship 30 May 2027 · CSC High-Level Type B 10216, 30 May, 5 master's and PhD places · entry September 2027 · 30 master's (6 English, 12 bilingual, 12 Chinese) and 16 PhD (5 English, 9 bilingual, 2 Chinese) majors · master's 3 years, PhD 4 · aged 18+ (born before 1 September 2009) · master's: bachelor's under 35, PhD: master's under 40 · Chinese New HSK Level 4 (Level 5 at graduation, international Chinese education master's Level 6) · English IELTS 6.0 (5.5), TOEFL 85 (20), GRE 300, Duolingo 95 · English test after entry · master's and PhD: supervisor acceptance letter, research plan, CV · 12 documents (medical form 6 months, non-criminal record 6 months, proof of funds 5,000 USD, 2 recommendation letters, passport valid after 1 March 2028) · application fee master's and PhD 800 RMB · tuition master's Chinese 19,800, English 24,800; PhD 23,100, 28,100 RMB a year · dormitory double 10,600, triple 7,066 RMB a year · insurance 12 months 1,000–1,200 · CSC, International Chinese Language Teacher, Hebei provincial and President scholarships (tuition and dormitory plus master's 1,000, PhD 2,000 RMB a month × 12) · origin 1920 Harbin Institute of Technology · national key university · 6 ESI top 1% disciplines (Engineering top 1‰))",
      ko_note="<b>자비 2027-06-15 마감</b>·<b>총장장학금 2027-05-30</b>·CSC 고수평 B유형 10216 5-30(석·박 5명)·봄학기 어학연수 12-25·2027년 9월 입학 · <b>석 30개(영 6·중영 12·중 12)·박 16개</b>·석 3년·박 4년 · <b>중문 신HSK 4급 / 영문 IELTS 6.0(5.5)·TOEFL 85(20)·GRE 300·Duolingo 95</b>·석 35세·박 40세 이하 · <b>석·박 지도교수 영수서·연구계획·이력서</b>·서류 12종(체검 6개월·무범죄 6개월·자금 5,000달러·추천서 2통·여권 2028-03-01 이후) · 지원비 석·박 800위안·학비 <b>석 중문 19,800·영문 24,800·박 23,100·28,100위안/년</b>·기숙 2인 10,600·3인 7,066위안/년 · 총장장학금 <b>학비·기숙+석 월 1,000·박 월 2,000×12개월</b>",
      zh_note="<b>自费 2027-06-15 截止</b>·<b>校长奖学金 2027-05-30</b>·CSC 高水平 B 类 10216 5-30（硕士·博士 5 名）·春季汉语进修 12-25·2027 年 9 月入学 · <b>硕士 30 个（英文 6·中英 12·中文 12）·博士 16 个</b>·硕士 3 年·博士 4 年 · <b>中文 新 HSK 4 级 / 英文 IELTS 6.0（5.5）·TOEFL 85（20）·GRE 300·Duolingo 95</b>·硕士 35 岁·博士 40 岁以下 · <b>硕士·博士 导师同意书·研究计划·简历</b>·材料 12 项（体检 6 个月·无犯罪记录 6 个月·资金 5,000 美元·推荐信 2 封·护照 2028-03-01 以后） · 申请费 硕士·博士 800 元·学费 <b>硕士 中文 19,800·英文 24,800·博士 23,100·28,100 元/年</b>·宿舍 2 人间 10,600·3 人间 7,066 元/年 · 校长奖学金 <b>学费·宿舍+硕士 月 1,000·博士 月 2,000×12 个月</b>",
      en_note="<b>Self-funded deadline 15 June 2027</b> · <b>President Scholarship 30 May 2027</b> · CSC High-Level Type B 10216, 30 May (5 master's and PhD places) · spring Chinese language 25 December · entry September 2027 · <b>30 master's (6 English, 12 bilingual, 12 Chinese) and 16 PhD majors</b> · master's 3 years, PhD 4 · <b>Chinese New HSK Level 4 / English IELTS 6.0 (5.5), TOEFL 85 (20), GRE 300, Duolingo 95</b> · master's under 35, PhD under 40 · <b>master's and PhD: supervisor acceptance letter, research plan, CV</b> · 12 documents (medical form 6 months, non-criminal record 6 months, proof of funds 5,000 USD, 2 recommendation letters, passport valid after 1 March 2028) · application fee master's and PhD 800 RMB · tuition <b>master's Chinese 19,800, English 24,800; PhD 23,100, 28,100 RMB a year</b> · dormitory double 10,600, triple 7,066 RMB a year · President Scholarship <b>tuition and dormitory plus master's 1,000, PhD 2,000 RMB a month × 12</b>"),
 dict(slug="nefu-grad-2027", cafe=217, order=217, date="2027-06-30",
      ko_rot="동북임업대 2027 대학원", zh_rot="东北林业大学 2027 研究生", en_rot="Northeast Forestry University 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="동북임업대 2027 국제학생 석·박사(자비 2027-06-30·CSC B류 10225 11월~이듬해 2월·동림 총장장학금 4월 30일 전·2027년 9월 입학·석 29개·박 10개 전공·석 3년·박 4년·중문·영문(병행 포함)·석 학사·박 석사·여권 2027-12 이후·중문 HSK 4급 180(문학·법학 5급 180)·영문 IELTS 6.5·TOEFL 95·추천서 2통·연수계획 1,000자·서류 8종(체검·경제 담보·성적표 봉인)·지원비 400위안·학비 석 중문 25,000·영문 30,000·박 32,000·38,000위안/년·기숙 2인 500·1인 1,000위안/월·보험 800위안/년·CSC 생활비 석 월 3,000·박 월 3,500·국제중문교사·유라시아 국가유학생 장학금·총장장학금(1등 학비+기숙·2등 학비·3등 50%)·1952년·교육부 직속·211·쌍일류(임업공학·임학)·식물·동물 ESI 1‰)",
      zh="东北林业大学 2027 年国际学生硕士·博士（自费 2027-06-30·CSC B 类 10225 11 月~次年 2 月·东林校长奖学金 4 月 30 日前·2027 年 9 月入学·硕士 29 个·博士 10 个专业·硕士 3 年·博士 4 年·中文·英文（含并行）·硕士 学士·博士 硕士·护照 2027-12 以后·中文 HSK 4 级 180（文学·法学 5 级 180）·英文 IELTS 6.5·TOEFL 95·推荐信 2 封·研修计划 1,000 字·材料 8 项（体检表·经济担保·成绩单密封）·报名费 400 元·学费 硕士 中文 25,000·英文 30,000·博士 32,000·38,000 元/年·宿舍 2 人间 500·1 人间 1,000 元/月·保险 800 元/年·CSC 生活费 硕士 月 3,000·博士 月 3,500·国际中文教师·欧亚国家留学生奖学金·校长奖学金（1 等 学费+宿舍·2 等 学费·3 等 50%）·1952 年·教育部直属·211·双一流（林业工程·林学）·植物·动物 ESI 1‰）",
      en="Northeast Forestry University 2027 international master's and PhD (self-funded 30 June 2027 · CSC Type B 10225 November–February · NEFU President Scholarship before 30 April · entry September 2027 · 29 master's and 10 PhD majors · master's 3 years, PhD 4 · Chinese and English (including bilingual) · master's: bachelor's, PhD: master's · passport valid after December 2027 · Chinese HSK Level 4 180 (literature and law Level 5 180) · English IELTS 6.5, TOEFL 95 · 2 recommendation letters · study plan 1,000 characters · 8 documents (medical form, financial guarantee, sealed transcripts) · application fee 400 RMB · tuition master's Chinese 25,000, English 30,000; PhD 32,000, 38,000 RMB a year · dormitory double 500, single 1,000 RMB a month · insurance 800 RMB a year · CSC stipend master's 3,000, PhD 3,500 RMB a month · International Chinese Language Teacher, Eurasia and President scholarships (first class tuition and dormitory, second tuition, third 50%) · 1952 · under the Ministry of Education · Project 211 · Double First-Class (Forestry Engineering, Forestry) · Plant and Animal Science ESI top 1‰)",
      ko_note="<b>자비 2027-06-30 마감</b>·CSC B류 10225 11월~이듬해 2월·동림 총장장학금 4월 30일 전·2027년 9월 입학 · <b>석 29개·박 10개 전공</b>·석 3년·박 4년·중문·영문 · <b>중문 HSK 4급 180(문학·법학 5급) / 영문 IELTS 6.5·TOEFL 95</b>·석 학사·박 석사·<b>여권 2027-12 이후</b> · <b>추천서 2통·연수계획 1,000자</b>·서류 8종(체검·경제 담보·성적표 봉인) · 지원비 400위안·학비 <b>석 중문 25,000·영문 30,000·박 32,000·38,000위안/년</b>·기숙 2인 500·1인 1,000위안/월 · CSC <b>석 월 3,000·박 월 3,500</b>·국제중문교사·유라시아 장학금·총장장학금(1등 학비+기숙·2등 학비·3등 50%)",
      zh_note="<b>自费 2027-06-30 截止</b>·CSC B 类 10225 11 月~次年 2 月·东林校长奖学金 4 月 30 日前·2027 年 9 月入学 · <b>硕士 29 个·博士 10 个专业</b>·硕士 3 年·博士 4 年·中文·英文 · <b>中文 HSK 4 级 180（文学·法学 5 级）/ 英文 IELTS 6.5·TOEFL 95</b>·硕士 学士·博士 硕士·<b>护照 2027-12 以后</b> · <b>推荐信 2 封·研修计划 1,000 字</b>·材料 8 项（体检表·经济担保·成绩单密封） · 报名费 400 元·学费 <b>硕士 中文 25,000·英文 30,000·博士 32,000·38,000 元/年</b>·宿舍 2 人间 500·1 人间 1,000 元/月 · CSC <b>硕士 月 3,000·博士 月 3,500</b>·国际中文教师·欧亚国家留学生奖学金·校长奖学金（1 等 学费+宿舍·2 等 学费·3 等 50%）",
      en_note="<b>Self-funded deadline 30 June 2027</b> · CSC Type B 10225 November–February · NEFU President Scholarship before 30 April · entry September 2027 · <b>29 master's and 10 PhD majors</b> · master's 3 years, PhD 4 · Chinese and English · <b>Chinese HSK Level 4 180 (literature and law Level 5) / English IELTS 6.5, TOEFL 95</b> · master's: bachelor's, PhD: master's · <b>passport valid after December 2027</b> · <b>2 recommendation letters, study plan 1,000 characters</b> · 8 documents (medical form, financial guarantee, sealed transcripts) · application fee 400 RMB · tuition <b>master's Chinese 25,000, English 30,000; PhD 32,000, 38,000 RMB a year</b> · dormitory double 500, single 1,000 RMB a month · CSC <b>master's 3,000, PhD 3,500 RMB a month</b> · International Chinese Language Teacher, Eurasia and President scholarships (first tuition and dormitory, second tuition, third 50%)"),
 dict(slug="zuel-grad-2027", cafe=220, order=220, date="2027-07-01",
      ko_rot="중남재경정법대 2027 대학원", zh_rot="中南财经政法大学 2027 研究生", en_rot="Zhongnan University of Economics and Law 2027 Graduate",
      ko_date="2027년 7월 1일", zh_date="2027年7月1日", en_date="1 July 2027",
      ko="중남재경정법대 2027 국제학생 석·박사(학위 2026-10-15~2027-07-01·비학위 1년 6-30·봄 1-10·석 30개(중문 19·영문 11)·박 19개(중문 9·영문 10)·석 중문 2~3년·영문 2년·박 4년·중문 HSK 5급·영문 TOEFL 80·IELTS 6.0 또는 전 단계 영문 수업 증명·여권 2028-03-01 이후·추천서 2통(교수)·학습계획 1,000자·체검·무범죄 6개월·자기소개 영상 180초 50MB·CSCA는 학부만·지원비 500위안·학비 석 중문 20,000·영문 30,000·박 24,000·34,000위안/년·기숙 4인 400·2인 750·1인 1,350위안/월·보험 800위안/년(45세 미만)·CSC 고수평 B류 10520 학교 2027-02-28·CSC 2027-03-12·생활비 석 월 3,000·박 월 3,500·1948년·교육부 직속·211·985 플랫폼·쌍일류·AMBA·AACSB·2026 ARWU 중국 재경류 4위)",
      zh="中南财经政法大学 2027 年国际学生硕士·博士（学位 2026-10-15~2027-07-01·非学位 1 年 6-30·春季 1-10·硕士 30 个（中文 19·英文 11）·博士 19 个（中文 9·英文 10）·硕士 中文 2~3 年·英文 2 年·博士 4 年·中文 HSK 5 级·英文 TOEFL 80·IELTS 6.0 或全阶段英文授课证明·护照 2028-03-01 以后·推荐信 2 封（教授）·学习计划 1,000 字·体检表·无犯罪记录 6 个月内·自我介绍视频 180 秒 50MB·CSCA 仅本科·申请费 500 元·学费 硕士 中文 20,000·英文 30,000·博士 24,000·34,000 元/年·宿舍 4 人间 400·2 人间 750·1 人间 1,350 元/月·保险 800 元/年（45 岁以下）·CSC 高水平 B 类 10520 学校 2027-02-28·CSC 2027-03-12·生活费 硕士 月 3,000·博士 月 3,500·1948 年·教育部直属·211·985 平台·双一流·AMBA·AACSB·2026 ARWU 中国财经类第 4 位）",
      en="Zhongnan University of Economics and Law 2027 international master's and PhD (degree programmes 15 October 2026 – 1 July 2027 · non-degree one-year 30 June, spring 10 January · 30 master's (19 Chinese, 11 English) and 19 PhD (9 Chinese, 10 English) majors · master's Chinese 2–3 years, English 2 years; PhD 4 years · Chinese HSK Level 5 · English TOEFL 80, IELTS 6.0 or English-taught degree at every stage · passport valid after 1 March 2028 · 2 professor recommendation letters · study plan 1,000 characters · medical form · non-criminal record within 6 months · self-introduction video 180 seconds, 50MB · CSCA only for bachelor's · application fee 500 RMB · tuition master's Chinese 20,000, English 30,000; PhD 24,000, 34,000 RMB a year · dormitory four-bed 400, double 750, single 1,350 RMB a month · insurance 800 RMB a year (under 45) · CSC High-Level Type B 10520, university 28 February 2027, CSC 12 March 2027 · stipend master's 3,000, PhD 3,500 RMB a month · 1948 · under the Ministry of Education · Project 211 · 985 platform · Double First-Class · AMBA and AACSB · 4th in the 2026 ARWU finance-and-economics ranking)",
      ko_note="<b>학위 2026-10-15~2027-07-01 마감</b>·비학위 1년 6-30·봄 1-10 · <b>석 30개(중문 19·영문 11)·박 19개(중문 9·영문 10)</b>·석 중문 2~3년·영문 2년·박 4년 · <b>중문 HSK 5급 / 영문 TOEFL 80·IELTS 6.0</b>·여권 2028-03-01 이후 · 추천서 2통·<b>학습계획 1,000자</b>·체검·무범죄 6개월·<b>자기소개 영상 180초·50MB</b>·CSCA는 학부만 · 지원비 500위안·학비 <b>석 중문 20,000·영문 30,000·박 24,000·34,000위안/년</b>·기숙 4인 400·2인 750·1인 1,350위안/월 · <b>CSC 고수평 B류 10520 학교 2027-02-28·CSC 2027-03-12</b>·생활비 석 월 3,000·박 월 3,500",
      zh_note="<b>学位 2026-10-15~2027-07-01 截止</b>·非学位 1 年 6-30·春季 1-10 · <b>硕士 30 个（中文 19·英文 11）·博士 19 个（中文 9·英文 10）</b>·硕士 中文 2~3 年·英文 2 年·博士 4 年 · <b>中文 HSK 5 级 / 英文 TOEFL 80·IELTS 6.0</b>·护照 2028-03-01 以后 · 推荐信 2 封·<b>学习计划 1,000 字</b>·体检表·无犯罪记录 6 个月内·<b>自我介绍视频 180 秒·50MB</b>·CSCA 仅本科 · 申请费 500 元·学费 <b>硕士 中文 20,000·英文 30,000·博士 24,000·34,000 元/年</b>·宿舍 4 人间 400·2 人间 750·1 人间 1,350 元/月 · <b>CSC 高水平 B 类 10520 学校 2027-02-28·CSC 2027-03-12</b>·生活费 硕士 月 3,000·博士 月 3,500",
      en_note="<b>Degree programmes 15 October 2026 – 1 July 2027</b> · non-degree one-year 30 June, spring 10 January · <b>30 master's (19 Chinese, 11 English) and 19 PhD (9 Chinese, 10 English) majors</b> · master's Chinese 2–3 years, English 2 years; PhD 4 years · <b>Chinese HSK Level 5 / English TOEFL 80, IELTS 6.0</b> · passport valid after 1 March 2028 · 2 recommendation letters · <b>study plan 1,000 characters</b> · medical form · non-criminal record within 6 months · <b>self-introduction video 180 seconds, 50MB</b> · CSCA only for bachelor's · application fee 500 RMB · tuition <b>master's Chinese 20,000, English 30,000; PhD 24,000, 34,000 RMB a year</b> · dormitory four-bed 400, double 750, single 1,350 RMB a month · <b>CSC High-Level Type B 10520, university 28 February 2027, CSC 12 March 2027</b> · stipend master's 3,000, PhD 3,500 RMB a month"),
 dict(slug="btbu-grad-2027", cafe=221, order=221, date="2027-06-15",
      ko_rot="북경공상대 2027 대학원", zh_rot="北京工商大学 2027 研究生", en_rot="Beijing Technology and Business University 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="북경공상대 2027 국제학생 석·박사(자비 봄 2027-01-15·가을 2027-06-15·CSC 고수평 2027-02-28 기관코드 10011·실크로드 4-15·베이징시 정부장학금 6-15·석 35개(영어 13·중국어 22)·박 4개(영어 3·중국어 1)·석 2~3년·박 4년·중국어 HSK 4급·영어 TOEFL 80·IELTS 5.5(영어 모국어 면제)·석 35세·박 40세 이하·서류 10종(공증 학력·성적·체검 6개월·이력서·자기소개·학습계획·연구계획·추천서 2통·무범죄) 박사 개제보고·지원비 420위안 불환·학비 석 25,000·29,000·34,000·박 33,000·38,000·45,000위안/년·기숙 량향 2인 40위안/일·보험 6개월 이상 800·미만 400위안·거류허가 400·1999년 합병·상학·경공·식품 특색·ESI 1% 9개)",
      zh="北京工商大学 2027 年国际学生硕士·博士（自费 春季 2027-01-15·秋季 2027-06-15·CSC 高水平 2027-02-28 机构代码 10011·丝绸之路 4-15·北京市政府奖学金 6-15·硕士 35 个（英文 13·中文 22）·博士 4 个（英文 3·中文 1）·硕士 2~3 年·博士 4 年·中文 HSK 4 级·英文 TOEFL 80·IELTS 5.5（英语母语免）·硕士 35 岁·博士 40 岁以下·材料 10 类（公证学历·成绩·体检表 6 个月·简历·自我介绍·学习计划·研究计划·推荐信 2 封·无犯罪记录）博士开题报告·申请费 420 元不退·学费 硕士 25,000·29,000·34,000·博士 33,000·38,000·45,000 元/年·宿舍 良乡 2 人间 40 元/天·保险 6 个月以上 800·未满 400 元·居留许可 400·1999 年合并·商科·轻工·食品特色·ESI 前 1% 9 个）",
      en="Beijing Technology and Business University 2027 international master's and PhD (self-funded spring 15 January 2027, autumn 15 June 2027 · CSC High-Level 28 February 2027 agency code 10011 · Silk Road 15 April · Beijing municipal scholarship 15 June · 35 master's (13 English, 22 Chinese) and 4 PhD (3 English, 1 Chinese) majors · master's 2–3 years, PhD 4 · Chinese HSK Level 4 · English TOEFL 80, IELTS 5.5 (native English exempt) · master's under 35, PhD under 40 · 10 required document groups (notarised degree, transcripts, medical form 6 months, CV, self-introduction, study plan, research plan, 2 recommendation letters, non-criminal record), PhD adds proposal report · application fee 420 RMB non-refundable · tuition master's 25,000, 29,000, 34,000; PhD 33,000, 38,000, 45,000 RMB a year · dormitory Liangxiang double 40 RMB a day · insurance 800 for 6 months or more, 400 under · residence permit 400 · 1999 merger · business, light industry and food · 9 ESI top 1% disciplines)",
      ko_note="<b>자비 가을 2027-06-15·봄 2027-01-15 마감</b>·<b>CSC 고수평 2027-02-28(10011)</b>·실크로드 4-15·베이징시 정부장학금 6-15 · <b>석 35개(영어 13·중국어 22)·박 4개</b>·석 2~3년·박 4년 · <b>중국어 HSK 4급 / 영어 TOEFL 80·IELTS 5.5</b>·석 35세·박 40세 이하 · <b>서류 10종</b>(공증 학력·성적·체검 6개월·이력서·자기소개·학습계획·연구계획·추천서 2통·무범죄)·박사 개제보고 · 지원비 420위안(불환)·학비 <b>석 25,000·29,000·34,000·박 33,000·38,000·45,000위안/년</b>·기숙 량향 2인 40위안/일·보험 800/400위안",
      zh_note="<b>自费 秋季 2027-06-15·春季 2027-01-15 截止</b>·<b>CSC 高水平 2027-02-28（10011）</b>·丝绸之路 4-15·北京市政府奖学金 6-15 · <b>硕士 35 个（英文 13·中文 22）·博士 4 个</b>·硕士 2~3 年·博士 4 年 · <b>中文 HSK 4 级 / 英文 TOEFL 80·IELTS 5.5</b>·硕士 35 岁·博士 40 岁以下 · <b>材料 10 类</b>（公证学历·成绩·体检表 6 个月·简历·自我介绍·学习计划·研究计划·推荐信 2 封·无犯罪记录）·博士开题报告 · 申请费 420 元（不退）·学费 <b>硕士 25,000·29,000·34,000·博士 33,000·38,000·45,000 元/年</b>·宿舍 良乡 2 人间 40 元/天·保险 800/400 元",
      en_note="<b>Self-funded autumn 15 June 2027, spring 15 January 2027</b> · <b>CSC High-Level 28 February 2027 (10011)</b> · Silk Road 15 April · Beijing municipal scholarship 15 June · <b>35 master's (13 English, 22 Chinese) and 4 PhD majors</b> · master's 2–3 years, PhD 4 · <b>Chinese HSK Level 4 / English TOEFL 80, IELTS 5.5</b> · master's under 35, PhD under 40 · <b>10 required document groups</b> (notarised degree, transcripts, medical form 6 months, CV, self-introduction, study plan, research plan, 2 recommendation letters, non-criminal record), PhD adds proposal report · application fee 420 RMB (non-refundable) · tuition <b>master's 25,000, 29,000, 34,000; PhD 33,000, 38,000, 45,000 RMB a year</b> · dormitory Liangxiang double 40 RMB a day · insurance 800/400 RMB"),
 dict(slug="neau-grad-2027", cafe=222, order=222, date="2027-06-15",
      ko_rot="동북농업대 2027 대학원", zh_rot="东北农业大学 2027 研究生", en_rot="Northeast Agricultural University 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="동북농업대 2027 국제학생 석·박사(2026-11-01~2027-06-15·CSC 고수평 B류 2027-03-15 기관번호 10224·석 51개(14개 학원·중문·3년)·박 43개(중·영 6·중문 37·4년)·비중국 국적·석 학사 35세·박 석사 40세 이하·중문 HSK 4급·영문 TOEFL iBT 95·IELTS 6.5(영어 모국어·공용어 면제)·학비 석 20,000·박 25,000위안/년·기숙 2인 6,000·1인 12,000위안/인·학년·보험 800위안/년·비자·거류 800~1,000위안·1948년 당이 세운 첫 보통 고등농업학교·211·쌍일류·축목학 세계일류·ESI 1% 10개·1‰ 2개)",
      zh="东北农业大学 2027 年国际学生硕士·博士（2026-11-01~2027-06-15·CSC 高水平 B 类 2027-03-15 机构编号 10224·硕士 51 个（14 学院·中文·3 年）·博士 43 个（中英文 6·中文 37·4 年）·非中国国籍·硕士 学士 35 岁·博士 硕士 40 岁以下·中文 HSK 4 级·英文 TOEFL iBT 95·IELTS 6.5（英语母语·官方语免）·学费 硕士 20,000·博士 25,000 元/年·宿舍 2 人间 6,000·1 人间 12,000 元/人·学年·保险 800 元/年·签证·居留 800~1,000 元·1948 年党创办的第一所普通高等农业学校·211·双一流·畜牧学 世界一流·ESI 前 1% 10 个·1‰ 2 个）",
      en="Northeast Agricultural University 2027 international master's and PhD (application 1 November 2026 – 15 June 2027 · CSC High-Level Type B 15 March 2027 agency number 10224 · 51 master's (14 schools, Chinese, 3 years) and 43 PhD (6 Chinese or English, 37 Chinese, 4 years) majors · non-Chinese nationality · master's bachelor's under 35, PhD master's under 40 · Chinese HSK Level 4 · English TOEFL iBT 95, IELTS 6.5 (native or official English exempt) · tuition master's 20,000, PhD 25,000 RMB a year · dormitory double 6,000, single 12,000 RMB per person per academic year · insurance 800 RMB a year · visa and residence 800–1,000 RMB · 1948 first ordinary higher agricultural school founded by the CPC · Project 211 · Double First-Class · Animal Science world first-class · 10 ESI top 1% disciplines, 2 top 1‰)",
      ko_note="<b>2026-11-01~2027-06-15 마감</b>·<b>CSC 고수평 B류 2027-03-15(10224)</b> · <b>석 51개(14개 학원·중문·3년)·박 43개(중·영 6·중문 37·4년)</b> · <b>중문 HSK 4급 / 영문 TOEFL iBT 95·IELTS 6.5</b>·석 35세·박 40세 이하 · 학비 <b>석 20,000·박 25,000위안/년</b>·기숙 2인 6,000·1인 12,000위안/인·학년·보험 800위안/년·비자·거류 800~1,000위안 · 1948년 당이 세운 첫 보통 고등농업학교·211·쌍일류·축목학 세계일류·ESI 1% 10개·1‰ 2개",
      zh_note="<b>2026-11-01~2027-06-15 截止</b>·<b>CSC 高水平 B 类 2027-03-15（10224）</b> · <b>硕士 51 个（14 学院·中文·3 年）·博士 43 个（中英文 6·中文 37·4 年）</b> · <b>中文 HSK 4 级 / 英文 TOEFL iBT 95·IELTS 6.5</b>·硕士 35 岁·博士 40 岁以下 · 学费 <b>硕士 20,000·博士 25,000 元/年</b>·宿舍 2 人间 6,000·1 人间 12,000 元/人·学年·保险 800 元/年·签证·居留 800~1,000 元 · 1948 年党创办的第一所普通高等农业学校·211·双一流·畜牧学 世界一流·ESI 前 1% 10 个·1‰ 2 个",
      en_note="<b>Application 1 November 2026 – 15 June 2027</b> · <b>CSC High-Level Type B 15 March 2027 (10224)</b> · <b>51 master's (14 schools, Chinese, 3 years) and 43 PhD (6 Chinese or English, 37 Chinese, 4 years) majors</b> · <b>Chinese HSK Level 4 / English TOEFL iBT 95, IELTS 6.5</b> · master's under 35, PhD under 40 · tuition <b>master's 20,000, PhD 25,000 RMB a year</b> · dormitory double 6,000, single 12,000 RMB per person per academic year · insurance 800 RMB a year · visa and residence 800–1,000 RMB · 1948 first ordinary higher agricultural school founded by the CPC · Project 211 · Double First-Class · Animal Science world first-class · 10 ESI top 1% disciplines, 2 top 1‰"),
]

# 자비 마감일이 카페 글에 없는 2곳 (V6Iw/212 호북대, V6Iw/218 신강대)
U = [
 dict(slug="hubu-grad-2027", cafe=212, order=212,
      ko_rot="호북대 2027 대학원", zh_rot="湖北大学 2027 研究生", en_rot="Hubei University 2027 Graduate",
      ko="호북대 2027 국제학생 석·박사(모집요강에 마감일 미표기·온라인 신청 시스템 공지·2027년 9월 입학·석 52개·박 13개 전공·석 3년·박 3년(관리철학·라틴아메리카 지역국별학 4년)·중문·영문·중영 병행·석 학사 35세·박 석사 40세 이하·중문 HSK 4급·영문 IELTS 6.0·TOEFL 80·本科 30세 이하·CSCA·서류 8종(연구계획·추천서·체검·무범죄)·등록비 400위안·학비 석 문사·경관 20,000·이공 22,000·박 24,000·28,000위안/년·기숙 A 1,000·B 800·C 600위안/월·보험 400/800위안·1931년·성부 공동건설·ESI 1% 8개·중국정부·국제중문교사·후베이성·교내 장학금)",
      zh="湖北大学 2027 年国际学生硕士·博士（招生简章未列申请截止日·以网上申请系统公告为准·2027 年 9 月入学·硕士 52 个·博士 13 个专业·硕士 3 年·博士 3 年（管理哲学·拉丁美洲区域国别学 4 年）·中文·英文·中英双语·硕士 学士 35 岁·博士 硕士 40 岁以下·中文 HSK 4 级·英文 IELTS 6.0·TOEFL 80·本科 30 岁以下·CSCA·材料 8 项（研究计划·推荐信·体检表·无犯罪记录）·注册费 400 元·学费 硕士 文史·经管 20,000·理工 22,000·博士 24,000·28,000 元/年·宿舍 A 1,000·B 800·C 600 元/月·保险 400/800 元·1931 年·省部共建·ESI 前 1% 8 个·中国政府·国际中文教师·湖北省·校内奖学金）",
      en="Hubei University 2027 international master's and PhD (no application deadline stated in the guide, follow the online application system · entry September 2027 · 52 master's and 13 PhD majors · master's 3 years, PhD 3 years (management philosophy, Latin American area studies 4 years) · Chinese, English or bilingual · master's: bachelor's under 35, PhD: master's under 40 · Chinese HSK Level 4 · English IELTS 6.0, TOEFL 80 · bachelor's under 30 with CSCA · 8 documents (research plan, recommendation letter, medical form, non-criminal record) · registration fee 400 RMB · tuition master's humanities and management 20,000, science and engineering 22,000; PhD 24,000, 28,000 RMB a year · dormitory A 1,000, B 800, C 600 RMB a month · insurance 400/800 RMB · 1931 · co-built by province and ministry · 8 ESI top 1% disciplines · Chinese Government, International Chinese Language Teacher, Hubei provincial and university scholarships)",
      ko_note="<b>마감일 미표기</b>(온라인 신청 시스템 공지)·2027년 9월 입학 · <b>석 52개·박 13개 전공</b>·석 3년·박 3년(관리철학·라틴아메리카 지역국별학 4년) · <b>중문 HSK 4급 / 영문 IELTS 6.0·TOEFL 80</b>·석 35세·박 40세 이하 · 서류 8종(연구계획·추천서·체검·무범죄) · 등록비 400위안·학비 <b>석 문사·경관 20,000·이공 22,000·박 24,000·28,000위안/년</b>·기숙 A 1,000·B 800·C 600위안/월·보험 800위안/년 · 중국정부·국제중문교사·후베이성·교내 장학금",
      zh_note="<b>截止日期未标注</b>（以网上申请系统公告为准）·2027 年 9 月入学 · <b>硕士 52 个·博士 13 个专业</b>·硕士 3 年·博士 3 年（管理哲学·拉丁美洲区域国别学 4 年） · <b>中文 HSK 4 级 / 英文 IELTS 6.0·TOEFL 80</b>·硕士 35 岁·博士 40 岁以下 · 材料 8 项（研究计划·推荐信·体检表·无犯罪记录） · 注册费 400 元·学费 <b>硕士 文史·经管 20,000·理工 22,000·博士 24,000·28,000 元/年</b>·宿舍 A 1,000·B 800·C 600 元/月·保险 800 元/年 · 中国政府·国际中文教师·湖北省·校内奖学金",
      en_note="<b>Deadline not stated</b> (follow the online application system) · entry September 2027 · <b>52 master's and 13 PhD majors</b> · master's 3 years, PhD 3 years (management philosophy and Latin American area studies 4 years) · <b>Chinese HSK Level 4 / English IELTS 6.0, TOEFL 80</b> · master's under 35, PhD under 40 · 8 documents (research plan, recommendation letter, medical form, non-criminal record) · registration fee 400 RMB · tuition <b>master's humanities and management 20,000, science and engineering 22,000; PhD 24,000, 28,000 RMB a year</b> · dormitory A 1,000, B 800, C 600 RMB a month · insurance 800 RMB a year · Chinese Government, International Chinese Language Teacher, Hubei provincial and university scholarships"),
 dict(slug="xju-grad-2027", cafe=218, order=218,
      ko_rot="신강대 2027 대학원", zh_rot="新疆大学 2027 研究生", en_rot="Xinjiang University 2027 Graduate",
      ko="신강대 2027 국제학생 석·박사(자비 연중 모집·CSC B류 2027-02-22 기관번호 10755·국제중문교사 5-15·자치구 정부장학금 5-30·2027년 24개 학원 81개 전공·석 2~3년·박 4년·중문 HSK 5급·영문 IELTS·TOEFL·등록비 400위안/회·학비 석 중문 25,000~28,000·영문 27,000~30,000·박 중문 30,000~33,000·영문 32,000~35,000위안/년·기숙 1인 900·2인 600위안/월·보험 400위안/반년·교재 약 300·생활비 약 1,000위안/월·1984년부터 국제학생·40년 20여 국 8,800여 명·쌍일류 3학과·ESI 1% 10개·상하이협력기구 대학 프로젝트)",
      zh="新疆大学 2027 年国际学生硕士·博士（自费全年招生·CSC B 类 2027-02-22 机构编号 10755·国际中文教师 5-15·自治区人民政府奖学金 5-30·2027 年 24 个学院 81 个专业·硕士 2~3 年·博士 4 年·中文 HSK 5 级·英文 IELTS·TOEFL·注册费 400 元/次·学费 硕士 中文 25,000~28,000·英文 27,000~30,000·博士 中文 30,000~33,000·英文 32,000~35,000 元/年·宿舍 1 人间 900·2 人间 600 元/月·保险 400 元/半年·教材约 300·生活费约 1,000 元/月·1984 年起招收国际学生·40 年 20 余国 8,800 余人·双一流 3 学科·ESI 前 1% 10 个·上海合作组织大学项目）",
      en="Xinjiang University 2027 international master's and PhD (self-funded year-round · CSC Type B 22 February 2027 agency number 10755 · International Chinese Language Teacher 15 May · autonomous region government scholarship 30 May · 2027: 24 schools, 81 majors · master's 2–3 years, PhD 4 · Chinese HSK Level 5 · English IELTS, TOEFL · registration fee 400 RMB per time · tuition master's Chinese 25,000–28,000, English 27,000–30,000; PhD Chinese 30,000–33,000, English 32,000–35,000 RMB a year · dormitory single 900, double 600 RMB a month · insurance 400 RMB a half year · textbooks about 300 · living costs about 1,000 RMB a month · international students since 1984 · 40 years, 20+ countries, 8,800+ · 3 Double First-Class disciplines · 10 ESI top 1% · SCO University Project)",
      ko_note="<b>자비 연중 모집</b>(마감일 미표기)·<b>CSC B류 2027-02-22(10755)</b>·국제중문교사 5-15·자치구 정부장학금 5-30 · <b>24개 학원 81개 전공</b>·석 2~3년·박 4년 · <b>중문 HSK 5급 / 영문 IELTS·TOEFL</b> · 등록비 400위안/회·학비 <b>석 중문 25,000~28,000·영문 27,000~30,000·박 중문 30,000~33,000·영문 32,000~35,000위안/년</b>·기숙 1인 900·2인 600위안/월·보험 400위안/반년·생활비 약 1,000위안/월 · 쌍일류 3학과·ESI 1% 10개·상하이협력기구 대학 프로젝트",
      zh_note="<b>自费全年招生</b>（未标截止日）·<b>CSC B 类 2027-02-22（10755）</b>·国际中文教师 5-15·自治区人民政府奖学金 5-30 · <b>24 个学院 81 个专业</b>·硕士 2~3 年·博士 4 年 · <b>中文 HSK 5 级 / 英文 IELTS·TOEFL</b> · 注册费 400 元/次·学费 <b>硕士 中文 25,000~28,000·英文 27,000~30,000·博士 中文 30,000~33,000·英文 32,000~35,000 元/年</b>·宿舍 1 人间 900·2 人间 600 元/月·保险 400 元/半年·生活费约 1,000 元/月 · 双一流 3 学科·ESI 前 1% 10 个·上海合作组织大学项目",
      en_note="<b>Self-funded year-round</b> (no deadline stated) · <b>CSC Type B 22 February 2027 (10755)</b> · International Chinese Language Teacher 15 May · autonomous region government scholarship 30 May · <b>24 schools, 81 majors</b> · master's 2–3 years, PhD 4 · <b>Chinese HSK Level 5 / English IELTS, TOEFL</b> · registration fee 400 RMB per time · tuition <b>master's Chinese 25,000–28,000, English 27,000–30,000; PhD Chinese 30,000–33,000, English 32,000–35,000 RMB a year</b> · dormitory single 900, double 600 RMB a month · insurance 400 RMB a half year · living costs about 1,000 RMB a month · 3 Double First-Class disciplines · 10 ESI top 1% · SCO University Project"),
]

SHORT = {
    'ctbu-grad-2027': ('충칭공상대 대학원', '重庆工商大学 研究生', 'Chongqing Technology and Business University Graduate'),
    'cqupt-grad-2027': ('충칭우전대 대학원', '重庆邮电大学 研究生', 'Chongqing University of Posts and Telecommunications Graduate'),
    'gxnu-grad-2027': ('광시사범대 대학원', '广西师范大学 研究生', 'Guangxi Normal University Graduate'),
    'kmmu-grad-2027': ('곤명의과대 대학원', '昆明医科大学 研究生', 'Kunming Medical University Graduate'),
    'sdutcm-grad-2027': ('산둥중의약대 대학원', '山东中医药大学 研究生', 'Shandong University of Traditional Chinese Medicine Graduate'),
    'ysu-grad-2027': ('연산대 대학원', '燕山大学 研究生', 'Yanshan University Graduate'),
    'nefu-grad-2027': ('동북임업대 대학원', '东北林业大学 研究生', 'Northeast Forestry University Graduate'),
    'zuel-grad-2027': ('중남재경정법대 대학원', '中南财经政法大学 研究生', 'Zhongnan University of Economics and Law Graduate'),
    'btbu-grad-2027': ('북경공상대 대학원', '北京工商大学 研究生', 'Beijing Technology and Business University Graduate'),
    'neau-grad-2027': ('동북농업대 대학원', '东北农业大学 研究生', 'Northeast Agricultural University Graduate'),
}

DATED = sorted(S, key=lambda x: x['order'])
ALL = sorted(S + U, key=lambda x: x['order'])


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
        d['version'] = '2026-12-29a'
        d['updated'] = '2026-12-29 09:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
