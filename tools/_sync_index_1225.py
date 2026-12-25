# -*- coding: utf-8 -*-
"""2026-12-25 09:00 동기화 — 3개 언어 첫 화면에 신규 16곳(카페 V6Iw/86~101) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(장학금 카드), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import io, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="tjfsu-csc-2027", cafe=86, date="2027-02-21",
      ko_rot="천진외국어대 2027-2028 CSC 고수평", zh_rot="天津外国语大学 2027-2028 CSC 高水平", en_rot="Tianjin Foreign Studies University 2027-2028 CSC High-Level",
      ko_date="2027년 2월 21일", zh_date="2027年2月21日", en_date="21 February 2027",
      ko="천진외국어대 2027-2028 중국정부장학금 고수평(2027-02-21 마감·기관 10068·B류·학교 플랫폼 tfsu.at0086.cn 먼저 → 필기·면접 → 예비입학 → CSC 시스템·중문 석사 HSK 5급 180·박사 HSK 6급 180 / IELTS 6.0·TOEFL 80·Duolingo 110·학비·교내 숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·여권 2028-10-31 이후)",
      zh="天津外国语大学 2027-2028 年中国政府奖学金高水平研究生（2027-02-21 截止·机构代码 10068·B 类·先在学校平台 tfsu.at0086.cn 申请→笔试面试→预录取→CSC 系统·中文硕士 HSK 5 级 180·博士 HSK 6 级 180 / IELTS 6.0·TOEFL 80·Duolingo 110·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·护照 2028-10-31 之后）",
      en="Tianjin Foreign Studies University 2027-2028 Chinese Government Scholarship High-Level Graduate Programme (deadline 21 February 2027 · agency code 10068 · Type B · university platform tfsu.at0086.cn first, written test and interview, pre-admission, then CSC system · Chinese-taught master's HSK 5 at 180, PhD HSK 6 at 180 / IELTS 6.0, TOEFL 80, Duolingo 110 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · passport beyond 31 October 2028)",
      ko_note="CSC 고수평(B) <b>2027-02-21 截止</b> · 기관 <b>10068</b> · <b>학교 플랫폼 tfsu.at0086.cn 먼저 → 필기·면접 → 예비입학 → CSC</b> · 중문 석 HSK 5급 180·박 HSK 6급 180 / IELTS 6.0·TOEFL 80·Duolingo 110 · 학비·교내 숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통 · 여권 2028-10-31 이후",
      zh_note="CSC 高水平（B 类）<b>2027-02-21 截止</b> · 机构 <b>10068</b> · <b>先在学校平台 tfsu.at0086.cn 申请 → 笔试面试 → 预录取 → CSC 系统</b> · 中文硕士 HSK 5 级 180·博士 HSK 6 级 180 / IELTS 6.0·TOEFL 80·Duolingo 110 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封 · 护照 2028-10-31 之后",
      en_note="CSC High-Level (Type B) <b>deadline 21 February 2027</b> · agency <b>10068</b> · <b>university platform tfsu.at0086.cn first → written test and interview → pre-admission → CSC system</b> · Chinese-taught master's HSK 5 at 180, PhD HSK 6 at 180 / IELTS 6.0, TOEFL 80, Duolingo 110 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters · passport beyond 31 October 2028"),
 dict(slug="neu-csc-2027", cafe=87, date="2027-01-31",
      ko_rot="동북대 2027 CSC 고수평", zh_rot="东北大学 2027 CSC 高水平", en_rot="Northeastern University (Shenyang) 2027 CSC High-Level",
      ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
      ko="동북대 2027 중국정부장학금 고수평·실크로드(2026-11-01~2027-01-31·기관 10145·B류·CSC 시스템 + 학교 시스템 studyinneu.neu.edu.cn 두 곳 모두·석 2~3년·박 4년·HSK 4급 180 / IELTS 5.5·TOEFL 80·Duolingo 100·학비·교내 숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·박사 지도교사 수락서·여권 2027-12-01 이후)",
      zh="东北大学 2027 年中国政府奖学金高水平研究生和丝绸之路项目（2026-11-01~2027-01-31·机构代码 10145·B 类·CSC 系统 + 学校系统 studyinneu.neu.edu.cn 两处均须提交·硕士 2~3 年·博士 4 年·HSK 4 级 180 / IELTS 5.5·TOEFL 80·Duolingo 100·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·博士须导师接收函·护照 2027-12-01 之后）",
      en="Northeastern University (Shenyang) 2027 Chinese Government Scholarship High-Level Graduate and Silk Road Programmes (1 November 2026 to 31 January 2027 · agency code 10145 · Type B · submit in both the CSC system and the NEU system studyinneu.neu.edu.cn · master's 2-3 years, PhD 4 years · HSK 4 at 180 / IELTS 5.5, TOEFL 80, Duolingo 100 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · PhD supervisor acceptance letter · passport beyond 1 December 2027)",
      ko_note="CSC 고수평+실크로드(B) <b>2026-11-01~2027-01-31</b> · 기관 <b>10145</b> · <b>CSC + 학교 시스템 studyinneu.neu.edu.cn 두 곳 모두</b> · HSK 4급 180 / IELTS 5.5·TOEFL 80·Duolingo 100 · 석 2~3년·박 4년 · 학비·교내 숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통·<b>박사 지도교사 수락서</b> · 여권 2027-12-01 이후",
      zh_note="CSC 高水平＋丝绸之路（B 类）<b>2026-11-01~2027-01-31</b> · 机构 <b>10145</b> · <b>CSC 系统 + 学校系统 studyinneu.neu.edu.cn 两处均须提交</b> · HSK 4 级 180 / IELTS 5.5·TOEFL 80·Duolingo 100 · 硕士 2~3 年·博士 4 年 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封·<b>博士须导师接收函</b> · 护照 2027-12-01 之后",
      en_note="CSC High-Level and Silk Road (Type B) <b>1 November 2026 to 31 January 2027</b> · agency <b>10145</b> · <b>submit in both the CSC system and the NEU system studyinneu.neu.edu.cn</b> · HSK 4 at 180 / IELTS 5.5, TOEFL 80, Duolingo 100 · master's 2-3 years, PhD 4 years · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters, <b>PhD supervisor acceptance letter</b> · passport beyond 1 December 2027"),
 dict(slug="cumtb-csc-2027", cafe=88, date="2027-02-28",
      ko_rot="중국광업대(베이징) 2027 CSC 고수평", zh_rot="中国矿业大学（北京） 2027 CSC 高水平", en_rot="CUMTB 2027 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="중국광업대(베이징) 2027 중국정부장학금 고수평(2027-02-28 마감·기관 11413·B류·CSC 시스템만·처음에는 예비입학·지도교사 수락서 불요·중문 HSK 4급 / 영문 영어 능력 또는 2년 영어 수강 증명·학비·교내 숙소·월 3,000/3,500위안·보험·10종 서류·면접 이메일 안내·중문招生简章은 HSK 5급 별도)",
      zh="中国矿业大学（北京） 2027 年中国政府奖学金高水平研究生（2027-02-28 截止·机构代码 11413·B 类·只在 CSC 系统申请，初次无需预录取通知书或导师接收函·中文 HSK 4 级 / 英文英语能力证明或 2 年英语授课证明·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·10 项材料·面试邮件通知；中文招生简章另列 HSK 5 级）",
      en="China University of Mining and Technology (Beijing) 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 28 February 2027 · agency code 11413 · Type B · CSC system only, no pre-admission or supervisor letter at first · Chinese HSK 4 / English proficiency proof or two years of English-medium study · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · 10 documents · interview by email; the Chinese brochure lists HSK 5)",
      ko_note="CSC 고수평(B) <b>2027-02-28 截止</b> · 기관 <b>11413</b> · <b>CSC 시스템만</b>·처음엔 예비입학·지도교사 수락서 불요 · 중문 HSK 4급 / 영문 영어 능력 또는 2년 영어 수강 증명 · 학비·교내 숙소·월 3,000/3,500위안·보험 · 10종 서류·면접 이메일 안내 · <b>중문 招生简章은 HSK 5급</b>",
      zh_note="CSC 高水平（B 类）<b>2027-02-28 截止</b> · 机构 <b>11413</b> · <b>只在 CSC 系统申请</b>，初次无需预录取通知书或导师接收函 · 中文 HSK 4 级 / 英文英语能力证明或 2 年英语授课证明 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 10 项材料·面试邮件通知 · <b>中文招生简章另列 HSK 5 级</b>",
      en_note="CSC High-Level (Type B) <b>deadline 28 February 2027</b> · agency <b>11413</b> · <b>CSC system only</b>, no pre-admission or supervisor letter at first · Chinese HSK 4 / English proficiency proof or two years of English-medium study · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · 10 documents, interview by email · <b>the Chinese brochure lists HSK 5</b>"),
 dict(slug="njucm-csc-2027", cafe=89, date="2027-03-10",
      ko_rot="남경중의약대 2027 CSC 고수평", zh_rot="南京中医药大学 2027 CSC 高水平", en_rot="Nanjing University of Chinese Medicine 2027 CSC High-Level",
      ko_date="2027년 3월 10일", zh_date="2027年3月10日", en_date="10 March 2027",
      ko="남경중의약대 2027 중국정부장학금 고수평(2027-01-01~03-10 12:00·기관 10315·B류·중문 HSK 5급·석 3년·박 4년·석사 19·박사 8개 전공·학비·무료 숙소 또는 숙박 보조·월 3,000/3,500위안·보험 800위안/년·예비입학 통지서·학습연구계획 1,000자·추천서 2통·여권 2027-09 이후)",
      zh="南京中医药大学 2027 年中国政府奖学金高水平研究生（2027-01-01~03-10 12:00·机构代码 10315·B 类·中文 HSK 5 级·硕士 3 年·博士 4 年·硕士 19 个、博士 8 个专业·学费·免费宿舍或住宿补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年·预录取通知书·学习研究计划 1,000 字·推荐信 2 封·护照 2027-09 之后）",
      en="Nanjing University of Chinese Medicine 2027 Chinese Government Scholarship High-Level Graduate Programme (1 January to 10 March 2027 12:00 · agency code 10315 · Type B · Chinese HSK Level 5 · master's 3 years, PhD 4 years · 19 master's and 8 PhD programmes · tuition, free dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · pre-admission notice · study or research plan 1,000+ characters · two recommendation letters · passport after September 2027)",
      ko_note="CSC 고수평(B) <b>2027-01-01~03-10 12:00</b> · 기관 <b>10315</b> · <b>중문 HSK 5급</b> · 석 3년·박 4년 · 석 19·박 8개 전공 · 학비·무료 숙소 또는 보조·월 3,000/3,500위안·보험 800위안/년 · <b>예비입학 통지서</b>·학습연구계획 1,000자·추천서 2통 · 여권 2027-09 이후",
      zh_note="CSC 高水平（B 类）<b>2027-01-01~03-10 12:00</b> · 机构 <b>10315</b> · <b>中文 HSK 5 级</b> · 硕士 3 年·博士 4 年 · 硕士 19·博士 8 个专业 · 学费·免费宿舍或补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年 · <b>预录取通知书</b>·学习研究计划 1,000 字·推荐信 2 封 · 护照 2027-09 之后",
      en_note="CSC High-Level (Type B) <b>1 January to 10 March 2027 12:00</b> · agency <b>10315</b> · <b>Chinese HSK Level 5</b> · master's 3 years, PhD 4 years · 19 master's and 8 PhD programmes · tuition, free dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · <b>pre-admission notice</b>, study plan 1,000+ characters, two recommendation letters · passport after September 2027"),
 dict(slug="swjtu-csc-2027", cafe=90, date="2027-03-08",
      ko_rot="서남교통대 2027/2028 CSC 고수평", zh_rot="西南交通大学 2027/2028 CSC 高水平", en_rot="Southwest Jiaotong University 2027/2028 CSC High-Level",
      ko_date="2027년 3월 8일", zh_date="2027年3月8日", en_date="8 March 2027",
      ko="서남교통대 2027/2028 중국정부장학금 프로젝트 Type B(1차 2027-03-08 마감·2차 5월 중순 5개 전공·기관 10613·CSC 시스템 + 학교 시스템 admission.swjtu.edu.cn 두 곳 모두·신청비 400위안·석 3년·박 4년·HSK 4급 180 / IELTS 6.0·TOEFL 80·학비·교내 숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통)",
      zh="西南交通大学 2027/2028 学年中国政府奖学金项目 Type B（第一批 2027-03-08 截止·第二批 5 月中旬仅 5 个专业·机构代码 10613·CSC 系统 + 学校系统 admission.swjtu.edu.cn 两处提交·申请费 400 元·硕士 3 年·博士 4 年·HSK 4 级 180 / IELTS 6.0·TOEFL 80·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封）",
      en="Southwest Jiaotong University 2027/2028 Chinese Government Scholarship Programme Type B (first round closes 8 March 2027 · second round mid-May, five majors only · agency code 10613 · submit in both the CSC system and admission.swjtu.edu.cn · 400 RMB application fee · master's 3 years, PhD 4 years · HSK 4 at 180 / IELTS 6.0, TOEFL 80 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters)",
      ko_note="CSC Type B <b>1차 2027-03-08 截止</b>·2차 5월 중순(5개 전공) · 기관 <b>10613</b> · <b>CSC + admission.swjtu.edu.cn 두 곳 모두</b> · <b>신청비 400위안(불환)</b> · 석 3년·박 4년 · HSK 4급 180 / IELTS 6.0·TOEFL 80 · 학비·교내 숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통",
      zh_note="CSC Type B <b>第一批 2027-03-08 截止</b>·第二批 5 月中旬（仅 5 个专业）· 机构 <b>10613</b> · <b>CSC 系统 + admission.swjtu.edu.cn 两处提交</b> · <b>申请费 400 元（不退）</b> · 硕士 3 年·博士 4 年 · HSK 4 级 180 / IELTS 6.0·TOEFL 80 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封",
      en_note="CSC Type B <b>first round closes 8 March 2027</b>, second round mid-May (five majors) · agency <b>10613</b> · <b>submit in both the CSC system and admission.swjtu.edu.cn</b> · <b>400 RMB fee (non-refundable)</b> · master's 3 years, PhD 4 years · HSK 4 at 180 / IELTS 6.0, TOEFL 80 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters"),
 dict(slug="fjnu-csc-2027", cafe=91, date="2027-01-08",
      ko_rot="복건사범대 2027 CSC 고수평", zh_rot="福建师范大学 2027 CSC 高水平", en_rot="Fujian Normal University 2027 CSC High-Level",
      ko_date="2027년 1월 8일", zh_date="2027年1月8日", en_date="8 January 2027",
      ko="복건사범대 2027 중국정부장학금 고수평(2027-01-08 마감·기관 10394·B류·CSC 시스템 제출 후 같은 전자 서류를 학교 지정 이메일로도 발송·중문 HSK 5급 180 / IELTS·TOEFL·학비·교내 숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·지도교사 예비수락서 필수(국제중문교육 석사 제외)·11종 서류)",
      zh="福建师范大学 2027 年中国政府奖学金高水平研究生（2027-01-08 截止·机构代码 10394·B 类·CSC 系统提交后再将同一套电子材料发到学校指定邮箱·中文 HSK 5 级 180 / IELTS·TOEFL·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·导师预接收函必交（国际中文教育硕士除外）·11 项材料）",
      en="Fujian Normal University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 8 January 2027 · agency code 10394 · Type B · after the CSC system, email the same documents to the university · Chinese HSK Level 5 at 180 / IELTS, TOEFL · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · supervisor pre-acceptance letter required except Master's in International Chinese Education · 11 documents)",
      ko_note="CSC 고수평(B) <b>2027-01-08 截止</b> · 기관 <b>10394</b> · <b>CSC 시스템 후 학교 지정 이메일로 같은 서류 발송</b> · 중문 HSK 5급 180 / IELTS·TOEFL · 학비·교내 숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통·<b>지도교사 예비수락서 필수</b>(국제중문교육 석사 제외) · 11종 서류",
      zh_note="CSC 高水平（B 类）<b>2027-01-08 截止</b> · 机构 <b>10394</b> · <b>CSC 系统提交后再将同一套电子材料发到学校指定邮箱</b> · 中文 HSK 5 级 180 / IELTS·TOEFL · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封·<b>导师预接收函必交</b>（国际中文教育硕士除外）· 11 项材料",
      en_note="CSC High-Level (Type B) <b>deadline 8 January 2027</b> · agency <b>10394</b> · <b>after the CSC system, email the same documents to the university</b> · Chinese HSK Level 5 at 180 / IELTS, TOEFL · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters, <b>supervisor pre-acceptance letter required</b> (except Master's in International Chinese Education) · 11 documents"),
 dict(slug="xtu-csc-2027", cafe=92, date="2027-03-01",
      ko_rot="상담대 2027 CSC 고수평", zh_rot="湘潭大学 2027 CSC 高水平", en_rot="Xiangtan University 2027 CSC High-Level",
      ko_date="2027년 3월 1일", zh_date="2027年3月1日", en_date="1 March 2027",
      ko="상담대 2027 중국정부장학금 고수평(2027-03-01 마감·기관 10530·B류·학교 국제학생 플랫폼 xtu.at0086.cn + CSC 시스템 두 곳 모두·HSK 4급 / IELTS 6.0·TOEFL 80·학비·교내 숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통(2026-10-01 이후)·자기소개 영상 50MB 이하·18세 이상)",
      zh="湘潭大学 2027 年中国政府奖学金高水平研究生（2027-03-01 截止·机构代码 10530·B 类·学校国际学生服务平台 xtu.at0086.cn + CSC 系统两处均须提交·HSK 4 级 / IELTS 6.0·TOEFL 80·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封（2026-10-01 后）·自我介绍视频 50MB 以内·18 周岁以上）",
      en="Xiangtan University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 March 2027 · agency code 10530 · Type B · submit in both the XTU platform xtu.at0086.cn and the CSC system · HSK Level 4 / IELTS 6.0, TOEFL 80 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters (after 1 October 2026) · self-introduction video under 50MB · aged 18+)",
      ko_note="CSC 고수평(B) <b>2027-03-01 截止</b> · 기관 <b>10530</b> · <b>xtu.at0086.cn + CSC 시스템 두 곳 모두</b> · HSK 4급 / IELTS 6.0·TOEFL 80 · 학비·교내 숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통(2026-10-01 후)·<b>자기소개 영상 50MB 이하</b> · 18세 이상",
      zh_note="CSC 高水平（B 类）<b>2027-03-01 截止</b> · 机构 <b>10530</b> · <b>xtu.at0086.cn + CSC 系统两处均须提交</b> · HSK 4 级 / IELTS 6.0·TOEFL 80 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封（2026-10-01 后）·<b>自我介绍视频 50MB 以内</b> · 18 周岁以上",
      en_note="CSC High-Level (Type B) <b>deadline 1 March 2027</b> · agency <b>10530</b> · <b>submit in both xtu.at0086.cn and the CSC system</b> · HSK Level 4 / IELTS 6.0, TOEFL 80 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters (after 1 October 2026), <b>self-introduction video under 50MB</b> · aged 18+"),
 dict(slug="xidian-csc-2027", cafe=93, date="2027-03-05",
      ko_rot="서안전자과기대 2027 CSC 고수평", zh_rot="西安电子科技大学 2027 CSC 高水平", en_rot="Xidian University 2027 CSC High-Level",
      ko_date="2027년 3월 5일", zh_date="2027年3月5日", en_date="5 March 2027",
      ko="서안전자과기대 2027 중국정부장학금 고수평(1차 2026-12-14~2027-03-05만 접수·기관 10701·B류·학교 온라인 시스템 + CSC 시스템 두 곳 모두·중문 HSK 4급 210 / IELTS 6.0(각 5.5)·TOEFL 80·Duolingo 110·학비·숙소·월 3,000/3,500위안·보험·학습계획 800자·경제담보 3만 위안·AI 면접·여권 2년 이상)",
      zh="西安电子科技大学 2027 年中国政府奖学金高水平研究生（仅第一批 2026-12-14~2027-03-05·机构代码 10701·B 类·学校在线系统 + CSC 系统两处提交·中文 HSK 4 级 210 / IELTS 6.0（各项 5.5）·TOEFL 80·Duolingo 110·学费·住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 800 字·经济担保 3 万元·AI 面试·护照 2 年以上）",
      en="Xidian University 2027 Chinese Government Scholarship High-Level Graduate Programme (first round only, 14 December 2026 to 5 March 2027 · agency code 10701 · Type B · submit in both the university portal and the CSC system · Chinese HSK Level 4 at 210 / IELTS 6.0 (5.5 each), TOEFL 80, Duolingo 110 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 800+ characters · 30,000 RMB bank statement · AI interview · passport valid 2+ years)",
      ko_note="CSC 고수평(B) <b>1차 2026-12-14~2027-03-05만</b> · 기관 <b>10701</b> · <b>학교 시스템 + CSC 두 곳 모두</b> · 중문 HSK 4급 210 / IELTS 6.0(각 5.5)·TOEFL 80·Duolingo 110 · 학비·숙소·월 3,000/3,500위안·보험 · 학습계획 800자·<b>경제담보 3만 위안</b>·AI 면접·여권 2년 이상",
      zh_note="CSC 高水平（B 类）<b>仅第一批 2026-12-14~2027-03-05</b> · 机构 <b>10701</b> · <b>学校系统 + CSC 系统两处提交</b> · 中文 HSK 4 级 210 / IELTS 6.0（各项 5.5）·TOEFL 80·Duolingo 110 · 学费·住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 800 字·<b>经济担保 3 万元</b>·AI 面试·护照 2 年以上",
      en_note="CSC High-Level (Type B) <b>first round only, 14 December 2026 to 5 March 2027</b> · agency <b>10701</b> · <b>submit in both the university portal and the CSC system</b> · Chinese HSK Level 4 at 210 / IELTS 6.0 (5.5 each), TOEFL 80, Duolingo 110 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 800+ characters, <b>30,000 RMB bank statement</b>, AI interview, passport valid 2+ years"),
 dict(slug="hqu-csc-2027", cafe=94, date="2027-03-05",
      ko_rot="화교대 2027 CSC 고수평", zh_rot="华侨大学 2027 CSC 高水平", en_rot="Huaqiao University 2027 CSC High-Level",
      ko_date="2027년 3월 5일", zh_date="2027年3月5日", en_date="5 March 2027",
      ko="화교대 2027 중국정부장학금 고수평(2차 2027-02-01~03-05·기관 10385·B류·추천 10명·학교 연구생报考系统 → 학술 심사(3월 상순) → 예비입학 → CSC 시스템·중문 HSK 4급 180·학비·교내 숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·여권 2027-09-01 이후·10종 서류)",
      zh="华侨大学 2027 年中国政府奖学金高水平研究生（第二批 2027-02-01~03-05·机构代码 10385·B 类·推荐 10 名·学校研究生报考系统→学术审核（3 月上旬）→预录取→CSC 系统·中文 HSK 4 级 180·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·护照 2027-09-01 之后·10 项材料）",
      en="Huaqiao University 2027 Chinese Government Scholarship High-Level Graduate Programme (second round 1 February to 5 March 2027 · agency code 10385 · Type B · 10 recommendation places · university graduate system → academic assessment (early March) → pre-admission → CSC system · Chinese HSK Level 4 at 180 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · passport after 1 September 2027 · 10 documents)",
      ko_note="CSC 고수평(B) <b>2차 2027-02-01~03-05</b> · 기관 <b>10385</b> · <b>추천 10명</b> · 학교 연구생报考系统 → 학술 심사(3월 상순) → 예비입학 → CSC · 중문 HSK 4급 180 · 학비·교내 숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통·여권 2027-09-01 이후 · 10종 서류",
      zh_note="CSC 高水平（B 类）<b>第二批 2027-02-01~03-05</b> · 机构 <b>10385</b> · <b>推荐 10 名</b> · 学校研究生报考系统 → 学术审核（3 月上旬）→ 预录取 → CSC · 中文 HSK 4 级 180 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封·护照 2027-09-01 之后 · 10 项材料",
      en_note="CSC High-Level (Type B) <b>second round 1 February to 5 March 2027</b> · agency <b>10385</b> · <b>10 recommendation places</b> · university graduate system → academic assessment (early March) → pre-admission → CSC · Chinese HSK Level 4 at 180 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters, passport after 1 September 2027 · 10 documents"),
 dict(slug="zjut-csc-2027", cafe=95, date="2027-01-10",
      ko_rot="절강공업대 2027 CSC 고수평", zh_rot="浙江工业大学 2027 CSC 高水平", en_rot="Zhejiang University of Technology 2027 CSC High-Level",
      ko_date="2027년 1월 10일", zh_date="2027年1月10日", en_date="10 January 2027",
      ko="절강공업대 2027 중국정부장학금 고수평(2027-01-10 마감·기관 10337·B류·학교 시스템 → 면접 → 예비입학 → CSC 시스템·석 2.5~3년·박 4년·중문 HSK 5급 180 / IELTS 6.0·TOEFL 75(석)·6.5·85(박)·학비·무료 기숙사 또는 보조·월 3,000/3,500위안·보험 800위안/년·학습계획 1,000자·추천서 2통·이공계 지도교사 수락서)",
      zh="浙江工业大学 2027 年中国政府奖学金高水平研究生（2027-01-10 截止·机构代码 10337·B 类·学校系统→面试→预录取→CSC 系统·硕士 2.5~3 年·博士 4 年·中文 HSK 5 级 180 / IELTS 6.0·TOEFL 75（硕士）·6.5·85（博士）·学费·免费宿舍或补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年·学习计划 1,000 字·推荐信 2 封·理工科导师接收函）",
      en="Zhejiang University of Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 10 January 2027 · agency code 10337 · Type B · university system → interview → pre-admission → CSC system · master's 2.5-3 years, PhD 4 years · Chinese HSK Level 5 at 180 / IELTS 6.0, TOEFL 75 (master's), 6.5, 85 (PhD) · tuition, free dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · study plan 1,000+ characters · two recommendation letters · STEM supervisor acceptance letter)",
      ko_note="CSC 고수평(B) <b>2027-01-10 截止</b>(학교 시스템) · 기관 <b>10337</b> · <b>학교 시스템 → 면접 → 예비입학 → CSC</b> · 석 2.5~3년·박 4년 · 중문 HSK 5급 180 / IELTS 6.0·TOEFL 75(석)·6.5·85(박) · 학비·무료 기숙사 또는 보조·월 3,000/3,500위안·보험 800위안/년 · 학습계획 1,000자·추천서 2통·<b>이공계 지도교사 수락서</b>",
      zh_note="CSC 高水平（B 类）<b>2027-01-10 截止</b>（学校系统）· 机构 <b>10337</b> · <b>学校系统 → 面试 → 预录取 → CSC</b> · 硕士 2.5~3 年·博士 4 年 · 中文 HSK 5 级 180 / IELTS 6.0·TOEFL 75（硕士）·6.5·85（博士）· 学费·免费宿舍或补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年 · 学习计划 1,000 字·推荐信 2 封·<b>理工科导师接收函</b>",
      en_note="CSC High-Level (Type B) <b>deadline 10 January 2027</b> (university system) · agency <b>10337</b> · <b>university system → interview → pre-admission → CSC</b> · master's 2.5-3 years, PhD 4 years · Chinese HSK Level 5 at 180 / IELTS 6.0, TOEFL 75 (master's), 6.5, 85 (PhD) · tuition, free dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · study plan 1,000+ characters, two recommendation letters, <b>STEM supervisor acceptance letter</b>"),
 dict(slug="zjnu-csc-2027", cafe=96, date="2027-02-20",
      ko_rot="절강사범대 2027 CSC 고수평", zh_rot="浙江师范大学 2027 CSC 高水平", en_rot="Zhejiang Normal University 2027 CSC High-Level",
      ko_date="2027년 2월 20일", zh_date="2027年2月20日", en_date="20 February 2027",
      ko="절강사범대 2027 중국정부장학금 고수평(2027-02-20 마감·기관 10345·B류·CSC 시스템 먼저 → 학교 초심 → 학교 사이트 admission.zjnu.edu.cn·중문 HSK 5급 180(일부 210·220) / IELTS 5.5~6.5·TOEFL 80~90·Duolingo 100~120·학비·校内 숙소·월 3,000/3,500위안·보험 800위안/년·제3자 책임보험 200위안/년·지도교사 수락서·학습계획 1,000자(지도교사 서명)·여권 2028-02-28 이후)",
      zh="浙江师范大学 2027 年中国政府奖学金高水平研究生（2027-02-20 截止·机构代码 10345·B 类·先 CSC 系统→学校初审→学校网站 admission.zjnu.edu.cn·中文 HSK 5 级 180（部分 210·220）/ IELTS 5.5~6.5·TOEFL 80~90·Duolingo 100~120·学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 800 元/年·第三方责任险 200 元/年·导师接收函·学习计划 1,000 字（导师签字）·护照 2028-02-28 之后）",
      en="Zhejiang Normal University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 20 February 2027 · agency code 10345 · Type B · CSC system first → preliminary review → university website admission.zjnu.edu.cn · Chinese HSK Level 5 at 180 (some 210/220) / IELTS 5.5-6.5, TOEFL 80-90, Duolingo 100-120 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year, third-party liability insurance 200 RMB a year · supervisor acceptance letter · study plan 1,000+ characters (supervisor-signed) · passport after 28 February 2028)",
      ko_note="CSC 고수평(B) <b>2027-02-20 截止</b> · 기관 <b>10345</b> · <b>CSC 시스템 먼저 → 학교 초심 → admission.zjnu.edu.cn</b> · 중문 HSK 5급 180(일부 210·220) / IELTS 5.5~6.5·TOEFL 80~90·Duolingo 100~120 · 학비·교내 숙소·월 3,000/3,500위안·보험 800위안/년·<b>제3자 책임보험 200위안/년</b> · <b>지도교사 수락서</b>·학습계획 1,000자(지도교사 서명)·여권 2028-02-28 이후",
      zh_note="CSC 高水平（B 类）<b>2027-02-20 截止</b> · 机构 <b>10345</b> · <b>先 CSC 系统 → 学校初审 → admission.zjnu.edu.cn</b> · 中文 HSK 5 级 180（部分 210·220）/ IELTS 5.5~6.5·TOEFL 80~90·Duolingo 100~120 · 学费·校内住宿·硕士 3,000·博士 3,500 元/月·保险 800 元/年·<b>第三方责任险 200 元/年</b> · <b>导师接收函</b>·学习计划 1,000 字（导师签字）·护照 2028-02-28 之后",
      en_note="CSC High-Level (Type B) <b>deadline 20 February 2027</b> · agency <b>10345</b> · <b>CSC system first → preliminary review → admission.zjnu.edu.cn</b> · Chinese HSK Level 5 at 180 (some 210/220) / IELTS 5.5-6.5, TOEFL 80-90, Duolingo 100-120 · tuition, on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year, <b>third-party liability insurance 200 RMB a year</b> · <b>supervisor acceptance letter</b>, study plan 1,000+ characters (supervisor-signed), passport after 28 February 2028"),
 dict(slug="njau-csc-2027", cafe=97, date="2027-01-31",
      ko_rot="남경농업대 2027-2028 CSC 고수평", zh_rot="南京农业大学 2027-2028 CSC 高水平", en_rot="Nanjing Agricultural University 2027-2028 CSC High-Level",
      ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
      ko="남경농업대 2027-2028 중국정부장학금 고수평(2027-01-31 마감·기관 10307·B류·CSC 시스템 + 학교 시스템 njau.at0086.cn 두 곳 모두·신청비 500위안/80달러(불환)·중문 HSK 5급 / IELTS 6.0·TOEFL 80·학비·무료 표준 2인실 또는 보조(석 700·박 1,000위안/월)·월 3,000/3,500위안·보험·교수 예비수락서 필수·연구계획서)",
      zh="南京农业大学 2027-2028 年中国政府奖学金高水平研究生（2027-01-31 截止·机构代码 10307·B 类·CSC 系统 + 学校系统 njau.at0086.cn 两处提交·申请费 500 元/80 美元（不退）·中文 HSK 5 级 / IELTS 6.0·TOEFL 80·学费·免费标准双人间或补贴（硕士 700·博士 1,000 元/月）·硕士 3,000·博士 3,500 元/月·保险·教授预接收函必交·研究计划书）",
      en="Nanjing Agricultural University 2027-2028 Chinese Government Scholarship High-Level Graduate Programme (deadline 31 January 2027 · agency code 10307 · Type B · submit in both the CSC system and the NAU system njau.at0086.cn · 500 RMB / 80 USD application fee (non-refundable) · Chinese HSK Level 5 / IELTS 6.0, TOEFL 80 · tuition, free standard twin room or subsidy (master's 700, PhD 1,000 RMB a month), stipend 3,000 / 3,500 RMB a month, insurance · professor provisional acceptance letter required · research proposal)",
      ko_note="CSC 고수평(B) <b>2027-01-31 截止</b> · 기관 <b>10307</b> · <b>CSC + njau.at0086.cn 두 곳 모두</b> · <b>신청비 500위안/80달러(불환)</b> · 중문 HSK 5급 / IELTS 6.0·TOEFL 80 · 학비·무료 표준 2인실 또는 보조(석 700·박 1,000위안/월)·월 3,000/3,500위안·보험 · <b>교수 예비수락서 필수</b>·연구계획서",
      zh_note="CSC 高水平（B 类）<b>2027-01-31 截止</b> · 机构 <b>10307</b> · <b>CSC 系统 + njau.at0086.cn 两处提交</b> · <b>申请费 500 元/80 美元（不退）</b> · 中文 HSK 5 级 / IELTS 6.0·TOEFL 80 · 学费·免费标准双人间或补贴（硕士 700·博士 1,000 元/月）·硕士 3,000·博士 3,500 元/月·保险 · <b>教授预接收函必交</b>·研究计划书",
      en_note="CSC High-Level (Type B) <b>deadline 31 January 2027</b> · agency <b>10307</b> · <b>submit in both the CSC system and njau.at0086.cn</b> · <b>500 RMB / 80 USD application fee (non-refundable)</b> · Chinese HSK Level 5 / IELTS 6.0, TOEFL 80 · tuition, free standard twin room or subsidy (master's 700, PhD 1,000 RMB a month), stipend 3,000 / 3,500 RMB a month, insurance · <b>professor provisional acceptance letter required</b>, research proposal"),
 dict(slug="cumt-csc-2027", cafe=98, date="2027-03-01",
      ko_rot="중국광업대(쉬저우) 2027-2028 CSC 고수평", zh_rot="中国矿业大学（徐州） 2027-2028 CSC 高水平", en_rot="CUMT (Xuzhou) 2027-2028 CSC High-Level",
      ko_date="2027년 3월 1일", zh_date="2027年3月1日", en_date="1 March 2027",
      ko="중국광업대(쉬저우) 2027-2028 중국정부장학금 고수평(2027-03-01 마감·기관 10290·B류·CSC 시스템만(지금은 학교 시스템 불요)·중문 HSK 4급 / IELTS 6.0·TOEFL 85·Duolingo 110·학비·숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·지도교사 수락서 권장·여권 2027-09 이후)",
      zh="中国矿业大学（徐州） 2027-2028 年中国政府奖学金高水平研究生（2027-03-01 截止·机构代码 10290·B 类·只在 CSC 系统申请（现在无需学校系统）·中文 HSK 4 级 / IELTS 6.0·TOEFL 85·Duolingo 110·学费·住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·导师接收函（建议）·护照 2027-09 之后）",
      en="China University of Mining and Technology (Xuzhou) 2027-2028 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 March 2027 · agency code 10290 · Type B · CSC system only, no university system now · Chinese HSK Level 4 / IELTS 6.0, TOEFL 85, Duolingo 110 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · supervisor acceptance letter (recommended) · passport after September 2027)",
      ko_note="CSC 고수평(B) <b>2027-03-01 截止</b> · 기관 <b>10290</b> · <b>CSC 시스템만</b>(지금은 학교 시스템 불요) · 중문 HSK 4급 / IELTS 6.0·TOEFL 85·Duolingo 110 · 학비·숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통·지도교사 수락서 권장 · 여권 2027-09 이후",
      zh_note="CSC 高水平（B 类）<b>2027-03-01 截止</b> · 机构 <b>10290</b> · <b>只在 CSC 系统申请</b>（现在无需学校系统）· 中文 HSK 4 级 / IELTS 6.0·TOEFL 85·Duolingo 110 · 学费·住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封·导师接收函（建议）·护照 2027-09 之后",
      en_note="CSC High-Level (Type B) <b>deadline 1 March 2027</b> · agency <b>10290</b> · <b>CSC system only</b> (no university system now) · Chinese HSK Level 4 / IELTS 6.0, TOEFL 85, Duolingo 110 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters, supervisor acceptance letter (recommended) · passport after September 2027"),
 dict(slug="ustc-csc-2027", cafe=99, date="2027-01-20",
      ko_rot="중국과학기술대 2027 CSC 고수평", zh_rot="中国科学技术大学 2027 CSC 高水平", en_rot="USTC 2027 CSC High-Level",
      ko_date="2027년 1월 20일", zh_date="2027年1月20日", en_date="20 January 2027",
      ko="중국과학기술대 2027 중국정부장학금 고수평(2026-10-25~2027-01-20·기관 10358·B류·무료·CSC 시스템 먼저 → 학교 시스템 ic.ustc.edu.cn·석 2~3년·박 4년·중문 HSK 4급 / IELTS·TOEFL·학비·보험·월 생활비·무료 기숙사 또는 보조·연구계획서 1,000자·CV·추천서 2통·여권 2028-09 이후·온라인 평가 1~4월)",
      zh="中国科学技术大学 2027 年中国政府奖学金高水平研究生（2026-10-25~2027-01-20·机构代码 10358·B 类·无申请费·先 CSC 系统→学校系统 ic.ustc.edu.cn·硕士 2~3 年·博士 4 年·中文 HSK 4 级 / IELTS·TOEFL·学费·保险·生活费·免费宿舍或补贴·研究计划 1,000 字·CV·推荐信 2 封·护照 2028-09 之后·在线评估 1~4 月）",
      en="University of Science and Technology of China 2027 Chinese Government Scholarship High-Level Graduate Programme (25 October 2026 to 20 January 2027 · agency code 10358 · Type B · no application fee · CSC system first, then the university system ic.ustc.edu.cn · master's 2-3 years, PhD 4 years · Chinese HSK Level 4 / IELTS, TOEFL · tuition, insurance, stipend, free dormitory or subsidy · research proposal 1,000+ characters, CV, two recommendation letters · passport after September 2028 · online assessment January-April)",
      ko_note="CSC 고수평(B) <b>2026-10-25~2027-01-20</b> · 기관 <b>10358</b> · <b>무료</b> · <b>CSC 먼저 → ic.ustc.edu.cn</b> · 석 2~3년·박 4년 · 중문 HSK 4급 / IELTS·TOEFL · 학비·보험·생활비·무료 기숙사 또는 보조 · 연구계획서 1,000자·CV·추천서 2통·여권 2028-09 이후·온라인 평가 1~4월",
      zh_note="CSC 高水平（B 类）<b>2026-10-25~2027-01-20</b> · 机构 <b>10358</b> · <b>无申请费</b> · <b>先 CSC 系统 → ic.ustc.edu.cn</b> · 硕士 2~3 年·博士 4 年 · 中文 HSK 4 级 / IELTS·TOEFL · 学费·保险·生活费·免费宿舍或补贴 · 研究计划 1,000 字·CV·推荐信 2 封·护照 2028-09 之后·在线评估 1~4 月",
      en_note="CSC High-Level (Type B) <b>25 October 2026 to 20 January 2027</b> · agency <b>10358</b> · <b>no application fee</b> · <b>CSC system first → ic.ustc.edu.cn</b> · master's 2-3 years, PhD 4 years · Chinese HSK Level 4 / IELTS, TOEFL · tuition, insurance, stipend, free dormitory or subsidy · research proposal 1,000+ characters, CV, two recommendation letters, passport after September 2028, online assessment January-April"),
 dict(slug="qust-csc-2027", cafe=100, date="2027-01-31",
      ko_rot="칭다오과기대 2027-2028 CSC 고수평", zh_rot="青岛科技大学 2027-2028 CSC 高水平", en_rot="Qingdao University of Science and Technology 2027-2028 CSC High-Level",
      ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
      ko="칭다오과기대 2027-2028 중국정부장학금 고수평(2027-01-31 마감·기관 10426·B류·모든 석·박 전공·CSC 시스템 + 학교 온라인 시스템 qust.at0086.cn·석사 HSK 4급 이상·학비·무료 기숙사·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·2월 상순 复审 결과 이메일·연차 심사)",
      zh="青岛科技大学 2027-2028 年中国政府奖学金高水平研究生（2027-01-31 截止·机构代码 10426·B 类·所有硕博专业·CSC 系统 + 学校在线系统 qust.at0086.cn·硕士 HSK 4 级及以上·学费·免费宿舍·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·2 月上旬复审结果邮件·年度评审）",
      en="Qingdao University of Science and Technology 2027-2028 Chinese Government Scholarship High-Level Graduate Programme (deadline 31 January 2027 · agency code 10426 · Type B · all master's and PhD majors · CSC system + university online system qust.at0086.cn · HSK Level 4 or above for master's · tuition, free dormitory, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · re-review result by email early February · annual review)",
      ko_note="CSC 고수평(B) <b>2027-01-31 截止</b> · 기관 <b>10426</b> · <b>모든 석·박 전공</b> · <b>CSC + qust.at0086.cn 두 곳 모두</b> · 석사 HSK 4급 이상 · 학비·무료 기숙사·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통·2월 상순 复审 결과 이메일·연차 심사",
      zh_note="CSC 高水平（B 类）<b>2027-01-31 截止</b> · 机构 <b>10426</b> · <b>所有硕博专业</b> · <b>CSC 系统 + qust.at0086.cn 两处提交</b> · 硕士 HSK 4 级及以上 · 学费·免费宿舍·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封·2 月上旬复审结果邮件·年度评审",
      en_note="CSC High-Level (Type B) <b>deadline 31 January 2027</b> · agency <b>10426</b> · <b>all master's and PhD majors</b> · <b>submit in both the CSC system and qust.at0086.cn</b> · HSK Level 4 or above for master's · tuition, free dormitory, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters, re-review result by email early February, annual review"),
 dict(slug="cupb-csc-2027", cafe=101, date="2027-03-01",
      ko_rot="중국석유대(베이징) 2027 CSC 고수평", zh_rot="中国石油大学（北京） 2027 CSC 高水平", en_rot="China University of Petroleum (Beijing) 2027 CSC High-Level",
      ko_date="2027년 3월 1일", zh_date="2027年3月1日", en_date="1 March 2027",
      ko="중국석유대(베이징) 2027 중국정부장학금 고수평(2027-03-01 마감·기관 11414·B류·CSC 시스템 + 학교 시스템 cie-registration.cup.edu.cn 두 곳 모두·신청비 400위안·석 2~3년·박 4년·중문 HSK 5급 180 / IELTS 6.5(각 6.0)·TOEFL 80(각 20)·PTE 65·학비·기숙 또는 보조·월 3,000/3,500위안·보험 800위안/년·학습계획 1,000자·추천서 2통·박사 지도교사 수락서)",
      zh="中国石油大学（北京） 2027 年中国政府奖学金高水平研究生（2027-03-01 截止·机构代码 11414·B 类·CSC 系统 + 学校系统 cie-registration.cup.edu.cn 两处提交·申请费 400 元·硕士 2~3 年·博士 4 年·中文 HSK 5 级 180 / IELTS 6.5（各项 6.0）·TOEFL 80（各项 20）·PTE 65·学费·宿舍或补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年·学习计划 1,000 字·推荐信 2 封·博士须导师接收函）",
      en="China University of Petroleum (Beijing) 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 March 2027 · agency code 11414 · Type B · submit in both the CSC system and cie-registration.cup.edu.cn · 400 RMB application fee · master's 2-3 years, PhD 4 years · Chinese HSK Level 5 at 180 / IELTS 6.5 (6.0 each), TOEFL 80 (20 each), PTE 65 · tuition, dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · study plan 1,000+ characters · two recommendation letters · PhD supervisor acceptance letter)",
      ko_note="CSC 고수평(B) <b>2027-03-01 截止</b> · 기관 <b>11414</b> · <b>CSC + cie-registration.cup.edu.cn 두 곳 모두</b> · <b>신청비 400위안</b> · 중문 HSK 5급 180 / IELTS 6.5(각 6.0)·TOEFL 80(각 20)·PTE 65 · 학비·기숙 또는 보조·월 3,000/3,500위안·보험 800위안/년 · 학습계획 1,000자·추천서 2통·<b>박사 지도교사 수락서</b>",
      zh_note="CSC 高水平（B 类）<b>2027-03-01 截止</b> · 机构 <b>11414</b> · <b>CSC 系统 + cie-registration.cup.edu.cn 两处提交</b> · <b>申请费 400 元</b> · 中文 HSK 5 级 180 / IELTS 6.5（各项 6.0）·TOEFL 80（各项 20）·PTE 65 · 学费·宿舍或补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年 · 学习计划 1,000 字·推荐信 2 封·<b>博士须导师接收函</b>",
      en_note="CSC High-Level (Type B) <b>deadline 1 March 2027</b> · agency <b>11414</b> · <b>submit in both the CSC system and cie-registration.cup.edu.cn</b> · <b>400 RMB application fee</b> · Chinese HSK Level 5 at 180 / IELTS 6.5 (6.0 each), TOEFL 80 (20 each), PTE 65 · tuition, dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · study plan 1,000+ characters, two recommendation letters, <b>PhD supervisor acceptance letter</b>"),
]


def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def esc_text(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def insert_after_last_anchor(lines, needle, block):
    idx = None
    for i, ln in enumerate(lines):
        if needle in ln:
            idx = i
    if idx is None:
        raise SystemExit('anchor not found: ' + needle)
    j = idx + 1
    while j < len(lines) and lines[j].strip() != '</a>':
        j += 1
    if j >= len(lines):
        raise SystemExit('anchor close not found: ' + needle)
    lines[j+1:j+1] = block


def insert_after_last_line_with(lines, needle, block):
    idx = None
    for i, ln in enumerate(lines):
        if needle in ln:
            idx = i
    if idx is None:
        raise SystemExit('anchor not found: ' + needle)
    lines[idx+1:idx+1] = block


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    have = {s['slug'] for s in S if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) in '\n'.join(lines)}
    todo = [s for s in S if s['slug'] not in have]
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
        # eyebrow: after last eyebrow-light link to V6Iw
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        # cc-link: last cc-link-ext to V6Iw before disabled
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        # table rows before </tbody>
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
                '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
                '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- zh ----------
    path = os.path.join(ROOT, 'zh', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in '\n'.join(lines)]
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
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
                '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
                '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- en ----------
    path = os.path.join(ROOT, 'en', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in '\n'.join(lines)]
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
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
                '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
                '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))
    print('done')


if __name__ == '__main__':
    main()
