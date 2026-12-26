# -*- coding: utf-8 -*-
"""2026-12-26 09:00 동기화 — 3개 언어 첫 화면에 신규 18곳(카페 V6Iw/118~135) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="scnu-phd-2027", cafe=118, date="2027-06-10",
      ko_rot="화남사범대 2027 국제학생 박사", zh_rot="华南师范大学 2027 国际学生博士", en_rot="South China Normal University 2027 International PhD",
      ko_date="2027년 6월 10일", zh_date="2027年6月10日", en_date="10 June 2027",
      ko="화남사범대 2027 국제학생 박사(2027-01-01~06-10·istudy.scnu.edu.cn·중문 수업·학제 4년·HSK 6급 180·만 18~45세·석사 이상·학습계획 중문 1,000자·추천서 2통·지원비 420위안(불환)·학비 34,000/40,000위안·기숙사 2인실 월 1,000위안·보험 800~1,200위안/년·CSC Type A·국제중문교사·광둥성 장학금 30,000)",
      zh="华南师范大学 2027 年国际学生博士（2027-01-01~06-10·istudy.scnu.edu.cn·中文授课·学制 4 年·HSK 6 级 180·18~45 岁·硕士或以上·学习计划 中文 1,000 字·推荐信 2 封·报名费 420 元（不退）·学费 34,000/40,000 元·双人间 1,000 元/月/人·保险 800~1,200 元/年·CSC Type A·国际中文教师·广东省奖学金 30,000）",
      en="South China Normal University 2027 international PhD programmes (1 January to 10 June 2027 · istudy.scnu.edu.cn · Chinese-taught · 4 years · HSK Level 6 at 180 · age 18-45 · master's or above · study plan in Chinese 1,000+ characters · two recommendation letters · 420 RMB application fee (non-refundable) · tuition 34,000/40,000 RMB · double room 1,000 RMB a month per person · insurance 800-1,200 RMB a year · CSC Type A, International Chinese Language Teachers and Guangdong 30,000 scholarships)",
      ko_note="자비 박사 <b>2027-01-01~06-10 报名</b> · <b>istudy.scnu.edu.cn</b> · 중문 수업·학제 4년 · HSK 6급 180·18~45세·석사 이상 · <b>지원비 420위안(불환)</b> · 학비 人文·社会 34,000·理工 40,000·艺术 40,000 · 기숙 双人间 월 1,000위안·보험 800~1,200 · 학습계획 중문 1,000자·추천서 2통 · 장학: CSC Type A·국제중문교사·광둥성 30,000",
      zh_note="自费博士 <b>2027-01-01~06-10 报名</b> · <b>istudy.scnu.edu.cn</b> · 中文授课·学制 4 年 · HSK 6 级 180·18~45 岁·硕士以上 · <b>报名费 420 元（不退）</b> · 学费 人文社科 34,000·理工 40,000·艺术 40,000 · 双人间 1,000 元/月/人·保险 800~1,200 · 学习计划 中文 1,000 字·推荐信 2 封 · 奖学金：CSC Type A·国际中文教师·广东省 30,000",
      en_note="Self-funded PhD <b>application 1 January to 10 June 2027</b> · <b>istudy.scnu.edu.cn</b> · Chinese-taught, 4 years · HSK Level 6 at 180, age 18-45, master's or above · <b>420 RMB application fee (non-refundable)</b> · tuition humanities/social sciences 34,000, science/engineering 40,000, arts 40,000 · double room 1,000 RMB a month per person, insurance 800-1,200 · study plan in Chinese 1,000+ characters, two recommendation letters · scholarships: CSC Type A, International Chinese Language Teachers, Guangdong 30,000"),
 dict(slug="cqu-csc-2027", cafe=119, date="2027-01-08",
      ko_rot="충칭대 2027 CSC 고수평", zh_rot="重庆大学 2027 CSC 高水平", en_rot="Chongqing University 2027 CSC High-Level",
      ko_date="2027년 1월 8일(1차)", zh_date="2027年1月8日(第一批)", en_date="8 January 2027 (round 1)",
      ko="충칭대 2027 중국정부장학금 고수평(1차 2027-01-08·2차 02-17 마감·기관 10611·B류·CSC 시스템 + 충칭대 온라인 지원 시스템·신청비 600위안(불환)·석 2~3년·박 4년·중문 HSK 5급 180 / 영문 IELTS 6.0·TOEFL iBT 80·GPA 3.0/4.0 또는 평균 80·석 35·박 40세 이하·학비·기숙사·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·자격 심사·면접)",
      zh="重庆大学 2027 年中国政府奖学金高水平研究生（第一批 2027-01-08·第二批 02-17 截止·机构代码 10611·B 类·CSC 系统 + 重庆大学在线申请系统·报名费 600 元（不退）·硕士 2~3 年·博士 4 年·中文 HSK 5 级 180 / 英文 IELTS 6.0·TOEFL iBT 80·GPA 3.0/4.0 或均分 80·硕士 35·博士 40 周岁以下·学费·宿舍·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·资格审核·面试）",
      en="Chongqing University 2027 Chinese Government Scholarship High-Level Graduate Programme (round 1 deadline 8 January 2027 · round 2 17 February · agency code 10611 · Type B · CSC system plus the CQU online application system · 600 RMB application fee (non-refundable) · master's 2-3 years, PhD 4 years · Chinese HSK Level 5 at 180 / English IELTS 6.0, TOEFL iBT 80 · GPA 3.0/4.0 or average 80 · master's under 35, PhD under 40 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters · two recommendation letters · review and interview)",
      ko_note="CSC 고수평(B) <b>1차 2027-01-08·2차 02-17 截止</b> · 기관 <b>10611</b> · <b>CSC 시스템 + 충칭대 시스템 두 곳</b> · <b>신청비 600위안(불환)</b> · 석 2~3년·박 4년 · HSK 5급 180 / IELTS 6.0·TOEFL 80 · GPA 3.0 또는 80/100 · 석 35·박 40세 이하 · 학비·기숙사·월 3,000/3,500위안·보험 · <b>신청비 납부 시점으로 회차 배정</b>",
      zh_note="CSC 高水平（B 类）<b>第一批 2027-01-08·第二批 02-17 截止</b> · 机构 <b>10611</b> · <b>CSC 系统 + 重庆大学系统两处</b> · <b>报名费 600 元（不退）</b> · 硕士 2~3 年·博士 4 年 · HSK 5 级 180 / IELTS 6.0·TOEFL 80 · GPA 3.0 或 80/100 · 硕士 35·博士 40 周岁以下 · 学费·宿舍·硕士 3,000·博士 3,500 元/月·保险 · <b>按报名费缴纳时间分批</b>",
      en_note="CSC High-Level (Type B) <b>round 1 deadline 8 January 2027, round 2 17 February</b> · agency <b>10611</b> · <b>CSC system plus the CQU system</b> · <b>600 RMB application fee (non-refundable)</b> · master's 2-3 years, PhD 4 years · HSK Level 5 at 180 / IELTS 6.0, TOEFL 80 · GPA 3.0 or 80/100 · master's under 35, PhD under 40 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · <b>round set by the fee payment date</b>"),
 dict(slug="cqu-grad-2027", cafe=120, date="2027-05-31",
      ko_rot="충칭대 2027 국제학생 연구생", zh_rot="重庆大学 2027 国际学生研究生", en_rot="Chongqing University 2027 International Postgraduate",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="충칭대 2027 국제학생 연구생(자비 2027-05-31 마감·신청비 600위안·석 2~3년·박 4년·중문·영문·HSK 5급 180 / IELTS 6.0·TOEFL iBT 80·자비 석 40·박 45세 이하·장학 석 35·박 40세 이하·학비 석 중문 22,000~30,000·석 영문 30,000~49,000·박 28,000~40,000·영문 34,000~38,000·기숙 5,000~9,000·보험 800·학습계획 1,000자·추천서 2통·재정 4만 위안)",
      zh="重庆大学 2027 年来华留学生研究生（自费 2027-05-31 截止·报名费 600 元·硕士 2~3 年·博士 4 年·中文·英文·HSK 5 级 180 / IELTS 6.0·TOEFL iBT 80·自费 硕士 40·博士 45 周岁以下·奖学金 硕士 35·博士 40 周岁以下·学费 硕士中文 22,000~30,000·硕士英文 30,000~49,000·博士 28,000~40,000·英文 34,000~38,000·宿舍 5,000~9,000·保险 800·学习研究计划 1,000 字·推荐信 2 封·财力证明 4 万元）",
      en="Chongqing University 2027 international postgraduate programmes (self-funded deadline 31 May 2027 · 600 RMB application fee · master's 2-3 years, PhD 4 years · Chinese and English · HSK Level 5 at 180 / IELTS 6.0, TOEFL iBT 80 · self-funded master's under 40, PhD under 45 · scholarship master's under 35, PhD under 40 · tuition master's Chinese 22,000-30,000, English 30,000-49,000; PhD 28,000-40,000, English 34,000-38,000 · dormitory 5,000-9,000 · insurance 800 · study and research plan 1,000 characters · two recommendation letters · financial proof 40,000 RMB)",
      ko_note="자비 <b>2027-05-31 截止</b> · <b>신청비 600위안(불환)</b> · 석 2~3년·박 4년 · 중문·영문 · HSK 5급 180 / IELTS 6.0·TOEFL 80 · 자비 석 40·박 45세 이하 · 장학 석 35·박 40세 이하 · 학비 석 중문 22,000~30,000·영문 30,000~49,000·박 28,000~40,000·영문 34,000~38,000 · 기숙 5,000~9,000·보험 800 · 학습계획 1,000자·추천서 2통·<b>재정 4만 위안</b>",
      zh_note="自费 <b>2027-05-31 截止</b> · <b>报名费 600 元（不退）</b> · 硕士 2~3 年·博士 4 年 · 中文·英文 · HSK 5 级 180 / IELTS 6.0·TOEFL 80 · 自费 硕士 40·博士 45 周岁以下 · 奖学金 硕士 35·博士 40 周岁以下 · 学费 硕士中文 22,000~30,000·英文 30,000~49,000·博士 28,000~40,000·英文 34,000~38,000 · 宿舍 5,000~9,000·保险 800 · 学习计划 1,000 字·推荐信 2 封·<b>财力证明 4 万元</b>",
      en_note="Self-funded <b>deadline 31 May 2027</b> · <b>600 RMB application fee (non-refundable)</b> · master's 2-3 years, PhD 4 years · Chinese and English · HSK Level 5 at 180 / IELTS 6.0, TOEFL 80 · self-funded master's under 40, PhD under 45 · scholarship master's under 35, PhD under 40 · tuition master's Chinese 22,000-30,000, English 30,000-49,000, PhD 28,000-40,000, English 34,000-38,000 · dormitory 5,000-9,000, insurance 800 · study plan 1,000 characters, two recommendation letters, <b>financial proof 40,000 RMB</b>"),
 dict(slug="njfu-master-2027", cafe=121, date="2027-05-31",
      ko_rot="남경임업대 2027 국제학생 석사", zh_rot="南京林业大学 2027 国际学生硕士", en_rot="Nanjing Forestry University 2027 International Master's",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="남경임업대 2027 국제학생 석사(2027-03-01~05-31·njfu.17gz.org·17개 학원·학제 3~4년·중문 HSK 4급 180 / 영문 TOEFL 80·IELTS 6.0·Duolingo 120·학사·35세 이하·학습계획 2,000자·추천서 2통·지원비 400위안(불환)·학비 27,000위안/년·보험 600·기숙사 1인실(4인 1세대) 월 450~540위안)",
      zh="南京林业大学 2027 年来华留学硕士（2027-03-01~05-31·njfu.17gz.org·17 个学院·学制 3~4 年·中文 HSK 4 级 180 / 英文 TOEFL 80·IELTS 6.0·Duolingo 120·学士·35 周岁以下·学习计划 2,000 字·推荐信 2 封·报名费 400 元（不退）·学费 27,000 元/年·保险 600·单人间（4 人一套）450~540 元/月）",
      en="Nanjing Forestry University 2027 master's programmes for international students (apply 1-31 May 2027 · njfu.17gz.org · 17 schools · 3-4 years · Chinese HSK Level 4 at 180 / English TOEFL 80, IELTS 6.0, Duolingo 120 · bachelor's, under 35 · study plan 2,000 characters · two recommendation letters · 400 RMB application fee (non-refundable) · tuition 27,000 RMB a year · insurance 600 · single room in a four-person apartment 450-540 RMB a month)",
      ko_note="자비 석사 <b>2027-03-01~05-31 报名</b> · <b>njfu.17gz.org</b> · 17 个学院·学制 3~4년 · <b>HSK 4급 180</b> / TOEFL 80·IELTS 6.0·Duolingo 120 · 학사·≤35세 · <b>지원비 400위안(불환)</b> · 학비 27,000위안/년·보험 600 · 单人间(4인 1세대) 450~540위안/월 · 학습계획 2,000자·추천서 2통",
      zh_note="自费硕士 <b>2027-03-01~05-31 报名</b> · <b>njfu.17gz.org</b> · 17 个学院·学制 3~4 年 · <b>HSK 4 级 180</b> / TOEFL 80·IELTS 6.0·Duolingo 120 · 学士·35 周岁以下 · <b>报名费 400 元（不退）</b> · 学费 27,000 元/年·保险 600 · 单人间（4 人一套）450~540 元/月 · 学习计划 2,000 字·推荐信 2 封",
      en_note="Self-funded master's <b>application 1-31 May 2027</b> · <b>njfu.17gz.org</b> · 17 schools, 3-4 years · <b>HSK Level 4 at 180</b> / TOEFL 80, IELTS 6.0, Duolingo 120 · bachelor's, under 35 · <b>400 RMB application fee (non-refundable)</b> · tuition 27,000 RMB a year, insurance 600 · single room in a four-person apartment 450-540 RMB a month · study plan 2,000 characters, two recommendation letters"),
 dict(slug="njfu-csc-2027", cafe=122, date="2027-02-21",
      ko_rot="남경임업대 2027-2028 CSC 고수평", zh_rot="南京林业大学 2027-2028 CSC 高水平", en_rot="Nanjing Forestry University 2027-2028 CSC High-Level",
      ko_date="2027년 2월 21일", zh_date="2027年2月21日", en_date="21 February 2027",
      ko="남경임업대 2027-2028 중국정부장학금 고수평(2027-02-21 마감·기관 10298·B류·njfu.17gz.org + CSC 시스템 두 곳·지원비 400위안·석·박·중문 HSK 4급 200(각 60) / 영문 IELTS 6.0·TOEFL 80·석 35·박 40세 이하·학비면제·기숙사무료(교외 700/1,000위안)·월 3,000/3,500위안·보험 800·지도교원 수락서 필수·학습계획 3,000자)",
      zh="南京林业大学 2027-2028 年中国政府奖学金高水平研究生（2027-02-21 截止·机构代码 10298·B 类·njfu.17gz.org + CSC 系统两处·报名费 400 元·硕士·博士·中文 HSK 4 级 200（各部分 60）/ 英文 IELTS 6.0·TOEFL 80·硕士 35·博士 40 周岁以下·免学费·免费宿舍（校外 700/1,000 元）·硕士 3,000·博士 3,500 元/月·保险 800·导师接收函必交·学习计划 3,000 字）",
      en="Nanjing Forestry University 2027-2028 Chinese Government Scholarship High-Level Postgraduate Programme (deadline 21 February 2027 · agency code 10298 · Type B · njfu.17gz.org plus the CSC system · 400 RMB application fee · master's and PhD · Chinese HSK Level 4 at 200 (60+ in each part) / English IELTS 6.0, TOEFL 80 · master's under 35, PhD under 40 · tuition waived, free dormitory (off-campus 700/1,000 RMB) · stipend 3,000 / 3,500 RMB a month · insurance 800 · supervisor acceptance letter required · study plan 3,000 characters)",
      ko_note="CSC 고수평(B) <b>2027-02-21 截止</b> · 기관 <b>10298</b> · <b>njfu.17gz.org + CSC 두 곳</b> · <b>지원비 400위안</b> · 석·박 · HSK 4급 200 / IELTS 6.0·TOEFL 80 · 석 35·박 40세 이하 · 학비 면제·기숙사 무료(교외 700/1,000위안)·월 3,000/3,500위안·보험 800 · <b>지도교원 수락서 필수</b>·학습계획 3,000자",
      zh_note="CSC 高水平（B 类）<b>2027-02-21 截止</b> · 机构 <b>10298</b> · <b>njfu.17gz.org + CSC 系统两处</b> · <b>报名费 400 元</b> · 硕士·博士 · HSK 4 级 200 / IELTS 6.0·TOEFL 80 · 硕士 35·博士 40 周岁以下 · 免学费·免费宿舍（校外 700/1,000 元）·硕士 3,000·博士 3,500 元/月·保险 800 · <b>导师接收函必交</b>·学习计划 3,000 字",
      en_note="CSC High-Level (Type B) <b>deadline 21 February 2027</b> · agency <b>10298</b> · <b>njfu.17gz.org plus the CSC system</b> · <b>400 RMB application fee</b> · master's and PhD · HSK Level 4 at 200 / IELTS 6.0, TOEFL 80 · master's under 35, PhD under 40 · tuition waived, free dormitory (off-campus 700/1,000 RMB), stipend 3,000 / 3,500 RMB a month, insurance 800 · <b>supervisor acceptance letter required</b>, study plan 3,000 characters"),
 dict(slug="nnu-grad-2027", cafe=123, date="2027-05-01",
      ko_rot="남경사범대 2027 국제학생 석·박사", zh_rot="南京师范大学 2027 国际学生硕博", en_rot="Nanjing Normal University 2027 International Master's and PhD",
      ko_date="2027년 5월 1일", zh_date="2027年5月1日", en_date="1 May 2027",
      ko="남경사범대 2027 국제학생 석·박사(자비 2026-12-01~2027-05-01·석 86·박 59개 전공·석 3년·박 4년·석 HSK 5급 180·박 HSK 6급 180·영문 IELTS·TOEFL·학비 석 18,200/22,000/27,000·박 24,000/30,000/33,000·보험 800·기숙사 3,500~6,000위안/학기·추천서 2통·연구계획·지도교원 수락서·체격검사·무범죄·자금보증)",
      zh="南京师范大学 2027 年国际学生硕士·博士（自费 2026-12-01~2027-05-01·硕士 86·博士 59 个专业·硕士 3 年·博士 4 年·硕士 HSK 5 级 180·博士 HSK 6 级 180·英文 IELTS·TOEFL·学费 硕士 18,200/22,000/27,000·博士 24,000/30,000/33,000·保险 800·宿舍 3,500~6,000 元/学期·推荐信 2 封·研究计划·导师接收函·体格检查·无犯罪·资金证明）",
      en="Nanjing Normal University 2027 international master's and PhD (self-funded application 1 December 2026 to 1 May 2027 · 86 master's and 59 PhD majors · master's 3 years, PhD 4 years · master's HSK Level 5 at 180, PhD HSK Level 6 at 180 · English IELTS/TOEFL · tuition master's 18,200/22,000/27,000, PhD 24,000/30,000/33,000 · insurance 800 · accommodation 3,500-6,000 RMB a semester · two recommendation letters, research plan, supervisor acceptance letter, physical examination, non-criminal record, financial guarantee)",
      ko_note="자비 <b>2026-12-01~2027-05-01 报名</b> · 석 86·박 59개 전공·석 3년·박 4년 · <b>석 HSK 5급 180·박 HSK 6급 180</b> · 학비 석 18,200/22,000/27,000·박 24,000/30,000/33,000 · 보험 800·기숙사 3,500~6,000위안/학기 · 추천서 2통·연구계획·<b>지도교원 수락서</b>·체격검사·무범죄·자금보증 · 9월 초 입학",
      zh_note="自费 <b>2026-12-01~2027-05-01 报名</b> · 硕士 86·博士 59 个专业·硕士 3 年·博士 4 年 · <b>硕士 HSK 5 级 180·博士 HSK 6 级 180</b> · 学费 硕士 18,200/22,000/27,000·博士 24,000/30,000/33,000 · 保险 800·宿舍 3,500~6,000 元/学期 · 推荐信 2 封·研究计划·<b>导师接收函</b>·体格检查·无犯罪·资金证明 · 9 月初入学",
      en_note="Self-funded <b>application 1 December 2026 to 1 May 2027</b> · 86 master's and 59 PhD majors, master's 3 years, PhD 4 years · <b>master's HSK Level 5 at 180, PhD HSK Level 6 at 180</b> · tuition master's 18,200/22,000/27,000, PhD 24,000/30,000/33,000 · insurance 800, accommodation 3,500-6,000 RMB a semester · two recommendation letters, research plan, <b>supervisor acceptance letter</b>, physical examination, non-criminal record, financial guarantee · entry early September"),
 dict(slug="nnu-csc-2027", cafe=124, date="2027-02-20",
      ko_rot="남경사범대 2027 CSC 고수평", zh_rot="南京师范大学 2027 CSC 高水平", en_rot="Nanjing Normal University 2027 CSC High-Level",
      ko_date="2027년 2월 20일", zh_date="2027年2月20日", en_date="20 February 2027",
      ko="남경사범대 2027/2028 중국정부장학금 고수평(2026-11-23~2027-02-20·기관 10319·B류·먼저 학교 시스템 → CSC 시스템 3/26~29·석 3년·박 4년·석 HSK 5급 180·박 HSK 6급 180·영문 IELTS 6.5·TOEFL 85·석 35·박 40세 이하·학비·기숙사·월 3,000/3,500위안·보험 800·지도교원 수락서(친필 서명)·학습계획 1,000자·추천서 2통)",
      zh="南京师范大学 2027/2028 年中国政府奖学金高水平研究生（2026-11-23~2027-02-20·机构代码 10319·B 类·先学校系统 → CSC 系统 3/26~29·硕士 3 年·博士 4 年·硕士 HSK 5 级 180·博士 HSK 6 级 180·英文 IELTS 6.5·TOEFL 85·硕士 35·博士 40 周岁以下·学费·宿舍·硕士 3,000·博士 3,500 元/月·保险 800·导师接收函（亲笔签名）·学习计划 1,000 字·推荐信 2 封）",
      en="Nanjing Normal University 2027/2028 Chinese Government Scholarship High-Level Graduate Programme (23 November 2026 to 20 February 2027 · agency code 10319 · Type B · university system first, then CSC system 26-29 March · master's 3 years, PhD 4 years · master's HSK Level 5 at 180, PhD HSK Level 6 at 180 · English IELTS 6.5, TOEFL 85 · master's under 35, PhD under 40 · tuition, dormitory, stipend 3,000 / 3,500 RMB a month, insurance 800 · supervisor acceptance letter (hand-signed) · study plan 1,000 characters · two recommendation letters)",
      ko_note="CSC 고수평(B) <b>2026-11-23~2027-02-20 报名</b> · 기관 <b>10319</b> · <b>먼저 학교 시스템 → CSC 시스템 3/26~29</b> · 석 3년·박 4년 · 석 HSK 5급 180·박 HSK 6급 180 / IELTS 6.5·TOEFL 85 · 석 35·박 40세 이하 · 학비·기숙사·월 3,000/3,500위안·보험 800 · <b>지도교원 수락서 필수</b>·학습계획 1,000자·추천서 2통",
      zh_note="CSC 高水平（B 类）<b>2026-11-23~2027-02-20 报名</b> · 机构 <b>10319</b> · <b>先学校系统 → CSC 系统 3/26~29</b> · 硕士 3 年·博士 4 年 · 硕士 HSK 5 级 180·博士 HSK 6 级 180 / IELTS 6.5·TOEFL 85 · 硕士 35·博士 40 周岁以下 · 学费·宿舍·硕士 3,000·博士 3,500 元/月·保险 800 · <b>导师接收函必交</b>·学习计划 1,000 字·推荐信 2 封",
      en_note="CSC High-Level (Type B) <b>23 November 2026 to 20 February 2027</b> · agency <b>10319</b> · <b>university system first, then CSC system 26-29 March</b> · master's 3 years, PhD 4 years · master's HSK Level 5 at 180, PhD HSK Level 6 at 180 / IELTS 6.5, TOEFL 85 · master's under 35, PhD under 40 · tuition, dormitory, stipend 3,000 / 3,500 RMB a month, insurance 800 · <b>supervisor acceptance letter required</b>, study plan 1,000 characters, two recommendation letters"),
 dict(slug="sustech-grad-2027", cafe=125, date="2027-02-14",
      ko_rot="남방과기대 2027 국제연구생", zh_rot="南方科技大学 2027 国际研究生", en_rot="SUSTech 2027 International Graduate",
      ko_date="2027년 2월 14일(1차)", zh_date="2027年2月14日(第一轮)", en_date="14 February 2027 (round 1)",
      ko="남방과기대 2027 국제연구생(1차 2026-11-03~2027-02-14·2차 03-01~04-18·CSC 고수평 1차만·기관 14325·전 과정 영문·석 13·박 15 분야·석 35·박 40세 이하·TOEFL 80·IELTS 6.0·Duolingo 110·학비 35,000/40,000위안·기숙 2인실 9,600·보험 800·합격 시 1등 장학금(학비·2인실·보험 면제+조교수당)·연구계획 1,000자(지도교원 서명)·추천서 2통)",
      zh="南方科技大学 2027 年国际研究生（第一轮 2026-11-03~2027-02-14·第二轮 03-01~04-18·CSC 高水平仅第一轮·机构 14325·全英文·硕士 13·博士 15 个学科·硕士 35·博士 40 周岁以下·TOEFL 80·IELTS 6.0·Duolingo 110·学费 35,000/40,000 元·双人间 9,600·保险 800·录取即一等奖学金（学费·双人间·保险免除 + 助教津贴）·研究计划 1,000 字（导师签字）·推荐信 2 封）",
      en="Southern University of Science and Technology 2027 international graduate admissions (round 1 from 3 November 2026 to 14 February 2027 · round 2 1 March to 18 April · CSC High-Level round 1 only · agency 14325 · fully English-taught · 13 master's and 15 PhD fields · master's under 35, PhD under 40 · TOEFL 80, IELTS 6.0, Duolingo 110 · tuition 35,000/40,000 RMB · double room 9,600 · insurance 800 · first-tier scholarship for every admitted student (tuition, double room, insurance waived plus teaching assistant allowance) · research plan 1,000 characters (supervisor signature) · two recommendation letters)",
      ko_note="<b>1차 2026-11-03~2027-02-14·2차 03-01~04-18</b> · <b>CSC 고수평 1차만(14325)</b> · 전 과정 영문·석 13·박 15 분야 · TOEFL 80(2026-01-21 후 4.5)·IELTS 6.0·Duolingo 110 · 석 35·박 40세 이하 · 학비 35,000/40,000위안·2인실 9,600·보험 800 · <b>합격 시 1등 장학금(학비·2인실·보험 면제+조교수당)</b> · <b>연구계획 지도교원 서명 필수</b>·추천서 2통",
      zh_note="<b>第一轮 2026-11-03~2027-02-14·第二轮 03-01~04-18</b> · <b>CSC 高水平仅第一轮（14325）</b> · 全英文·硕士 13·博士 15 个学科 · TOEFL 80（2026-01-21 后 4.5）·IELTS 6.0·Duolingo 110 · 硕士 35·博士 40 周岁以下 · 学费 35,000/40,000 元·双人间 9,600·保险 800 · <b>录取即一等奖学金（学费·双人间·保险免除 + 助教津贴）</b> · <b>研究计划须导师签字</b>·推荐信 2 封",
      en_note="<b>Round 1: 3 November 2026 to 14 February 2027 · round 2: 1 March to 18 April</b> · <b>CSC High-Level round 1 only (14325)</b> · fully English-taught, 13 master's and 15 PhD fields · TOEFL 80 (4.5 after 21 January 2026), IELTS 6.0, Duolingo 110 · master's under 35, PhD under 40 · tuition 35,000/40,000 RMB, double room 9,600, insurance 800 · <b>first-tier scholarship for every admitted student (tuition, double room, insurance waived plus teaching assistant allowance)</b> · <b>research plan must be supervisor-signed</b>, two recommendation letters"),
 dict(slug="bjfu-grad-2027", cafe=126, date="2027-03-01",
      ko_rot="북경임업대 2027 국제학생 석·박사", zh_rot="北京林业大学 2027 国际学生硕博", en_rot="Beijing Forestry University 2027 International Master's and PhD",
      ko_date="2027년 3월 1일(CSC)", zh_date="2027年3月1日(CSC)", en_date="1 March 2027 (CSC)",
      ko="북경임업대 2027 국제학생 석·박사(CSC 고수평 2027-03-01·기관 10022·자비 2027-06-07·BGS·EBS 6/7·중문 99·영문 20개 과정·학제 2~4년·석 18~35세·박 18~40세·중문 HSK 4급 / 영문 IELTS 6.0·TOEFL 80·지원비 800위안·학비 석 29,800/33,000·박 33,000/39,000위안·보험 800·기숙 50/100위안·추천서 2통·풍경원림·예술디자인학원 포트폴리오)",
      zh="北京林业大学 2027 年国际学生硕士·博士（CSC 高水平 2027-03-01·机构 10022·自费 2027-06-07·BGS·EBS 6/7·中文 99·英文 20 个课程·学制 2~4 年·硕士 18~35 岁·博士 18~40 岁·中文 HSK 4 级 / 英文 IELTS 6.0·TOEFL 80·报名费 800 元·学费 硕士 29,800/33,000·博士 33,000/39,000 元·保险 800·宿舍 50/100 元·推荐信 2 封·风景园林·艺术设计学院作品集）",
      en="Beijing Forestry University 2027 international master's and PhD (CSC High-Level 1 March 2027 · agency 10022 · self-funded 7 June 2027 · BGS and EBS 7 June · 99 Chinese-taught and 20 English-taught programmes · 2-4 years · master's age 18-35, PhD age 18-40 · Chinese HSK Level 4 / English IELTS 6.0, TOEFL 80 · 800 RMB application fee · tuition master's 29,800/33,000, PhD 33,000/39,000 RMB · insurance 800 · dormitory 50/100 RMB · two recommendation letters · portfolio for Landscape Architecture and Art Design)",
      ko_note="CSC 고수평(B) <b>2027-03-01</b>(기관 10022) · <b>자비 2027-06-07</b>·BGS·EBS 6/7 · 중문 99·영문 20개 과정·학제 2~4년 · 중문 HSK 4급 / 영문 IELTS 6.0·TOEFL 80 · 석 18~35·박 18~40세 · 지원비 800위안·학비 석 29,800/33,000·박 33,000/39,000·보험 800·기숙 50/100위안 · 추천서 2통·풍경원림·예술디자인학원 <b>포트폴리오</b>",
      zh_note="CSC 高水平（B 类）<b>2027-03-01</b>（机构 10022）· <b>自费 2027-06-07</b>·BGS·EBS 6/7 · 中文 99·英文 20 个课程·学制 2~4 年 · 中文 HSK 4 级 / 英文 IELTS 6.0·TOEFL 80 · 硕士 18~35·博士 18~40 岁 · 报名费 800 元·学费 硕士 29,800/33,000·博士 33,000/39,000·保险 800·宿舍 50/100 元 · 推荐信 2 封·风景园林·艺术设计学院 <b>作品集</b>",
      en_note="CSC High-Level (Type B) <b>1 March 2027</b> (agency 10022) · <b>self-funded 7 June 2027</b> · BGS and EBS 7 June · 99 Chinese-taught and 20 English-taught programmes, 2-4 years · Chinese HSK Level 4 / English IELTS 6.0, TOEFL 80 · master's 18-35, PhD 18-40 · application fee 800 RMB, tuition master's 29,800/33,000, PhD 33,000/39,000, insurance 800, dormitory 50/100 RMB · two recommendation letters · <b>portfolio</b> for Landscape Architecture and Art Design"),
 dict(slug="hlju-csc-2027", cafe=127, date="2027-02-28",
      ko_rot="흑룡강대 2027-2028 CSC 고수평", zh_rot="黑龙江大学 2027-2028 CSC 高水平", en_rot="Heilongjiang University 2027-2028 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="흑룡강대 2027-2028 중국정부장학금 고수평(2027-02-28·3월 31일까지 서류 원본 우송·기관 10212·B류·CSC 시스템·석 3년·박 4년(중문 보습 1년 포함)·HSK 4급 180·석 35·박 40세 이하·성적 75점·학비·기숙사·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통·무범죄 약정서·7월 초 합격·JW201)",
      zh="黑龙江大学 2027/2028 年中国政府奖学金高水平研究生（2027-02-28·3 月 31 日前寄送材料·机构编号 10212·B 类·CSC 系统·硕士 3 年·博士 4 年（含中文补习 1 年）·HSK 4 级 180·硕士 35·博士 40 周岁以下·成绩 75 分·学费·宿舍·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封·无犯罪承诺书·7 月初录取·JW201）",
      en="Heilongjiang University 2027/2028 Chinese Government Scholarship High-Level Postgraduate Programme (deadline 28 February 2027 · hard copies by 31 March · agency number 10212 · Type B · CSC system · master's 3 years, PhD 4 years (including one year of Chinese preparation) · HSK Level 4 at 180 · master's under 35, PhD under 40 · score 75 · tuition, dormitory, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters · two recommendation letters · non-criminal commitment letter · admission early July, JW201)",
      ko_note="CSC 고수평(B) <b>2027-02-28</b>·<b>3/31까지 서류 원본 우송</b> · 기관 <b>10212</b> · 석 3년·박 4년(중문 보습 1년 포함) · <b>HSK 4급 180</b>·성적 75점 이상 · 석 35·박 40세 이하 · 학비·기숙사·월 3,000/3,500위안·보험 · 학습계획 1,000자·추천서 2통·<b>무범죄 약정서</b> · 지원 후 학교 메일 연락 → 면접 → 예비입학",
      zh_note="CSC 高水平（B 类）<b>2027-02-28</b>·<b>3/31 前寄送材料</b> · 机构 <b>10212</b> · 硕士 3 年·博士 4 年（含中文补习 1 年） · <b>HSK 4 级 180</b>·成绩 75 分以上 · 硕士 35·博士 40 周岁以下 · 学费·宿舍·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字·推荐信 2 封·<b>无犯罪承诺书</b> · 提交后联系学校 → 面试 → 预录取",
      en_note="CSC High-Level (Type B) <b>28 February 2027</b> · <b>hard copies by 31 March</b> · agency <b>10212</b> · master's 3 years, PhD 4 years (including one year of Chinese preparation) · <b>HSK Level 4 at 180</b>, score 75+ · master's under 35, PhD under 40 · tuition, dormitory, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters, two recommendation letters, <b>non-criminal commitment letter</b> · email the university → interview → pre-admission"),
 dict(slug="jxnu-csc-2027", cafe=128, date="2027-03-12",
      ko_rot="강서사범대 2027-2028 CSC 고수평", zh_rot="江西师范大学 2027-2028 CSC 高水平", en_rot="Jiangxi Normal University 2027-2028 CSC High-Level",
      ko_date="2027년 3월 12일", zh_date="2027年3月12日", en_date="12 March 2027",
      ko="강서사범대 2027-2028 중국정부장학금 고수평(2027-03-12·기관 10414·B류·먼저 학교 시스템 → 예비입학 통지서·지도교원 수락서 → CSC 시스템·석 3년·박 4년·전 과정 중문·HSK 4급 180·석 35·박 40세 이하·학비·기숙사·월 3,000/3,500위안·보험·학습계획 1,000자(박사 지도교원 서명)·추천서 2통·석사 논문(박사))",
      zh="江西师范大学 2027-2028 学年中国政府奖学金高水平研究生（2027-03-12·机构编号 10414·B 类·先学校系统 → 预录取通知书·导师接收函 → CSC 系统·硕士 3 年·博士 4 年·全部中文授课·HSK 4 级 180·硕士 35·博士 40 周岁以下·学费·宿舍·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字（博士导师签字）·推荐信 2 封·硕士论文（博士））",
      en="Jiangxi Normal University 2027-2028 Chinese Government Scholarship High-Level Postgraduate Programme (deadline 12 March 2027 · agency number 10414 · Type B · university system first → pre-admission notice or supervisor acceptance letter → CSC system · master's 3 years, PhD 4 years · all Chinese-taught · HSK Level 4 at 180 · master's under 35, PhD under 40 · tuition, dormitory, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters (PhD signed by supervisor) · two recommendation letters · master's thesis (PhD))",
      ko_note="CSC 고수평(B) <b>2027-03-12 截止</b> · 기관 <b>10414</b> · <b>먼저 학교 시스템 → 예비입학 통지서·지도교원 수락서 → CSC 시스템</b> · 석 3년·박 4년·전 과정 중문 · <b>HSK 4급 180</b> · 석 35·박 40세 이하 · 학비·기숙사·월 3,000/3,500위안·보험 · 학습계획 1,000자(박사 지도교원 서명)·추천서 2통·석사 논문(박사)",
      zh_note="CSC 高水平（B 类）<b>2027-03-12 截止</b> · 机构 <b>10414</b> · <b>先学校系统 → 预录取通知书·导师接收函 → CSC 系统</b> · 硕士 3 年·博士 4 年·全部中文授课 · <b>HSK 4 级 180</b> · 硕士 35·博士 40 周岁以下 · 学费·宿舍·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字（博士导师签字）·推荐信 2 封·硕士论文（博士）",
      en_note="CSC High-Level (Type B) <b>deadline 12 March 2027</b> · agency <b>10414</b> · <b>university system first → pre-admission notice or supervisor acceptance letter → CSC system</b> · master's 3 years, PhD 4 years, all Chinese-taught · <b>HSK Level 4 at 180</b> · master's under 35, PhD under 40 · tuition, dormitory, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters (PhD signed by supervisor), two recommendation letters, master's thesis (PhD)"),
 dict(slug="htu-grad-2027", cafe=129, date="2027-07-15",
      ko_rot="하남사범대 2027 국제학생", zh_rot="河南师范大学 2027 国际学生", en_rot="Henan Normal University 2027 International Students",
      ko_date="2027년 7월 15일", zh_date="2027年7月15日", en_date="15 July 2027",
      ko="하남사범대 2027 국제학생(2027-07-15 마감·2027년 9월 입학·13개 학원·학부 4년·석 2~3년·박 4년·중문·영문·중영 이중언어·학부 25세·석 30세·박 35세 이하·학비 언어생 12,000·학부 14,000/16,000/21,000·석 23,000·박 25,000위안·기숙 2인실 5,400위안/년·보험 약 800·추천서 2통·개인진술·河南省政府奖学金)",
      zh="河南师范大学 2027 年国际学生（2027-07-15 截止·2027 年 9 月入学·13 个学院·本科 4 年·硕士 2~3 年·博士 4 年·中文·英文·中英双语·本科 25 岁·硕士 30 岁·博士 35 岁以下·学费 语言生 12,000·本科 14,000/16,000/21,000·硕士 23,000·博士 25,000 元·宿舍 2 人间 5,400 元/年·保险约 800·推荐信 2 封·个人陈述·河南省政府奖学金）",
      en="Henan Normal University 2027 international students (deadline 15 July 2027 · entry September 2027 · 13 schools · bachelor's 4 years, master's 2-3 years, PhD 4 years · Chinese, English, bilingual · bachelor's under 25, master's under 30, PhD under 35 · tuition language 12,000, bachelor's 14,000/16,000/21,000, master's 23,000, PhD 25,000 RMB · dormitory double room 5,400 RMB a year · insurance about 800 · two recommendation letters · personal statement · Henan provincial government scholarship)",
      ko_note="<b>2027-07-15 截止</b>·2027년 9월 입학 · 13개 학원·학부 4년·석 2~3년·박 4년 · 중문·영문·중영 이중언어 · 학부 25·석 30·박 35세 이하 · 학비 언어생 12,000·학부 14,000/16,000/21,000·석 23,000·박 25,000위안 · 기숙 2인실 5,400위안/년·보험 약 800 · 추천서 2통·개인진술·<b>河南省政府奖学金</b>",
      zh_note="<b>2027-07-15 截止</b>·2027 年 9 月入学 · 13 个学院·本科 4 年·硕士 2~3 年·博士 4 年 · 中文·英文·中英双语 · 本科 25·硕士 30·博士 35 岁以下 · 学费 语言生 12,000·本科 14,000/16,000/21,000·硕士 23,000·博士 25,000 元 · 宿舍 2 人间 5,400 元/年·保险约 800 · 推荐信 2 封·个人陈述·<b>河南省政府奖学金</b>",
      en_note="<b>Deadline 15 July 2027</b> · entry September 2027 · 13 schools, bachelor's 4 years, master's 2-3 years, PhD 4 years · Chinese, English, bilingual · bachelor's 25, master's 30, PhD 35 · tuition language 12,000, bachelor's 14,000/16,000/21,000, master's 23,000, PhD 25,000 RMB · double room 5,400 RMB a year, insurance about 800 · two recommendation letters, personal statement, <b>Henan provincial government scholarship</b>"),
 dict(slug="nufe-undergrad-2027", cafe=130, date="2027-06-15",
      ko_rot="남경재경대 2027 국제학생 학부", zh_rot="南京财经大学 2027 国际学生本科", en_rot="Nanjing University of Finance and Economics 2027 International Undergraduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="남경재경대 2027 국제학생 학부(중문 수업·2027-06-15 마감·예비입학 6/30·14개 전공·만 24세 미만·고교 졸업 이상·HSK 4급·지원비 400위안(불환)·학비 17,000·기숙 4,000·보증금 1,000위안·추천서 2통·개인진술·무범죄·체격검사·은행 잔고 3,000달러·재학생 장학금 1등 17,000·2등 8,500)",
      zh="南京财经大学 2027 年外国留学生中文授课本科（2027-06-15 截止·预录取 6/30·14 个专业·未满 24 周岁·高中以上·HSK 4 级·报名费 400 元（不退）·学费 17,000·住宿 4,000·押金 1,000 元·推荐信 2 封·个人陈述·无犯罪·体格检查·银行存款 3,000 美元·在校生奖学金 一等奖 17,000·二等奖 8,500）",
      en="Nanjing University of Finance and Economics 2027 Chinese-taught undergraduate programme (deadline 15 June 2027 · pre-admission 30 June · 14 majors · under 24 · high school or above · HSK Level 4 · 400 RMB application fee (non-refundable) · tuition 17,000 · accommodation 4,000 · deposit 1,000 RMB · two recommendation letters, personal statement, non-criminal record, physical examination, bank deposit 3,000 USD · current-student scholarships first prize 17,000, second prize 8,500)",
      ko_note="<b>2027-06-15 截止</b>·예비입학 6/30 · 14개 전공 중국어 수업 · 만 24세 미만·고교 이상·<b>HSK 4급</b> · 지원비 400위안(불환)·학비 17,000·기숙 4,000·보증금 1,000위안 · 추천서 2통·개인진술·무범죄·체격검사·<b>잔고 3,000달러</b> · 재학생 장학금 1등 17,000·2등 8,500",
      zh_note="<b>2027-06-15 截止</b>·预录取 6/30 · 14 个专业中文授课 · 未满 24 周岁·高中以上·<b>HSK 4 级</b> · 报名费 400 元（不退）·学费 17,000·住宿 4,000·押金 1,000 元 · 推荐信 2 封·个人陈述·无犯罪·体格检查·<b>存款 3,000 美元</b> · 在校生奖学金 一等奖 17,000·二等奖 8,500",
      en_note="<b>Deadline 15 June 2027</b> · pre-admission 30 June · 14 Chinese-taught majors · under 24, high school or above, <b>HSK Level 4</b> · 400 RMB application fee (non-refundable), tuition 17,000, accommodation 4,000, deposit 1,000 RMB · two recommendation letters, personal statement, non-criminal record, physical examination, <b>deposit 3,000 USD</b> · current-student scholarships 17,000 / 8,500"),
 dict(slug="lnut-csc-2027", cafe=131, date="2027-02-28",
      ko_rot="요녕공업대 2027-2028 CSC 고수평", zh_rot="辽宁工业大学 2027-2028 CSC 高水平", en_rot="Liaoning University of Technology 2027-2028 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="요녕공업대 2027-2028 중국정부장학금 고수평(2027-02-28·기관 10154·B류·CSC 시스템만·석사만·전 과정 영문·학사·만 18~35세·TOEFL·IELTS 성적·학비면제·무료 기숙사·월 3,000위안·보험 800위안/년·온라인 필기·면접)",
      zh="辽宁工业大学 2027/2028 年中国政府奖学金高水平研究生（2027-02-28·机构编号 10154·B 类·仅 CSC 系统·仅硕士·全英文授课·学士·18~35 周岁·TOEFL·IELTS 成绩·免学费·免费宿舍·3,000 元/月·保险 800 元/年·线上笔试·面试）",
      en="Liaoning University of Technology 2027/2028 Chinese Government Scholarship High-Level Postgraduate Programme (deadline 28 February 2027 · agency number 10154 · Type B · CSC system only · master's only · fully English-taught · bachelor's, age 18-35 · TOEFL or IELTS · tuition waived, free dormitory, 3,000 RMB a month, insurance 800 RMB a year · online written test and interview)",
      ko_note="CSC 고수평(B) <b>2027-02-28 截止</b> · 기관 <b>10154</b> · <b>CSC 시스템만</b> · <b>석사만·전 과정 영문</b> · 학사·18~35세 · TOEFL·IELTS 성적 · 학비 면제·무료 기숙사·월 3,000위안·보험 800위안/년 · <b>온라인 필기·면접</b>",
      zh_note="CSC 高水平（B 类）<b>2027-02-28 截止</b> · 机构 <b>10154</b> · <b>仅 CSC 系统</b> · <b>仅硕士·全英文授课</b> · 学士·18~35 周岁 · TOEFL·IELTS 成绩 · 免学费·免费宿舍·3,000 元/月·保险 800 元/年 · <b>线上笔试·面试</b>",
      en_note="CSC High-Level (Type B) <b>deadline 28 February 2027</b> · agency <b>10154</b> · <b>CSC system only</b> · <b>master's only, fully English-taught</b> · bachelor's, age 18-35 · TOEFL or IELTS · tuition waived, free dormitory, 3,000 RMB a month, insurance 800 RMB a year · <b>online written test and interview</b>"),
 dict(slug="btbu-csc-2027", cafe=132, date="2027-02-28",
      ko_rot="북경공상대 2027-2028 CSC 고수평", zh_rot="北京工商大学 2027-2028 CSC 高水平", en_rot="Beijing Technology and Business University 2027-2028 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="북경공상대 2027-2028 중국정부장학금 고수평(학교 시스템 2027-02-28·3/10 예비입학·CSC 시스템 3/15·기관 10011·B류·온라인 테스트·등록비 420위안·석 35·박 40세 이하·중문 HSK 4급 / 영문 TOEFL 80·IELTS 5.5·영문 석 13·중문 석 22·박 4계열·학비·숙소·월 3,000/3,500위안·보험·학습계획 1,000자·추천서 2통)",
      zh="北京工商大学 2027/2028 年中国政府奖学金高水平研究生（学校系统 2027-02-28·3/10 预录取·CSC 系统 3/15·机构编号 10011·B 类·在线测试·报名费 420 元·硕士 35·博士 40 周岁以下·中文 HSK 4 级 / 英文 TOEFL 80·IELTS 5.5·英文硕士 13·中文硕士 22·博士 4 个方向·学费·住宿·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字·推荐信 2 封）",
      en="Beijing Technology and Business University 2027/2028 Chinese Government Scholarship High-Level Postgraduate Programme (university system 28 February 2027 · pre-admission 10 March · CSC system 15 March · agency number 10011 · Type B · online test · 420 RMB application fee · master's under 35, PhD under 40 · Chinese HSK Level 4 / English TOEFL 80, IELTS 5.5 · 13 English-taught master's, 22 Chinese-taught master's, 4 PhD tracks · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters · two recommendation letters)",
      ko_note="<b>학교 시스템 2027-02-28 → 3/10 예비입학 → CSC 시스템 3/15</b> · 기관 <b>10011</b> · B류 · 온라인 테스트·등록비 420위안 · 석 35·박 40세 이하 · HSK 4급 / TOEFL 80·IELTS 5.5 · 영문 석 13·중문 석 22·박 4계열 · 학비·숙소·월 3,000/3,500위안·보험 · 학습계획 1,000자(박사 지도교사 서명)·추천서 2통",
      zh_note="<b>学校系统 2027-02-28 → 3/10 预录取 → CSC 系统 3/15</b> · 机构 <b>10011</b> · B 类 · 在线测试·报名费 420 元 · 硕士 35·博士 40 周岁以下 · HSK 4 级 / TOEFL 80·IELTS 5.5 · 英文硕士 13·中文硕士 22·博士 4 个方向 · 学费·住宿·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字（博士导师签字）·推荐信 2 封",
      en_note="<b>University system 28 February 2027 → pre-admission 10 March → CSC system 15 March</b> · agency <b>10011</b> · Type B · online test, 420 RMB application fee · master's under 35, PhD under 40 · HSK Level 4 / TOEFL 80, IELTS 5.5 · 13 English-taught master's, 22 Chinese-taught master's, 4 PhD tracks · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 characters (PhD signed by supervisor), two recommendation letters"),
 dict(slug="nbu-language-2027", cafe=133, date="2027-01-13",
      ko_rot="닝보대 2027 봄학기 중국어 연수", zh_rot="宁波大学 2027 春季汉语进修", en_rot="Ningbo University Spring 2027 Chinese Language",
      ko_date="2027년 1월 13일", zh_date="2027年1月13日", en_date="13 January 2027",
      ko="닝보대 2027 봄학기 중국어 연수(2027-01-13 마감·2/25 현장 등록·16~17주·주 16시간·초급·중급·고급 반·18~50세·고졸 이상·HSK 불요·지원비 500위안·학비 학기 8,000·학년 16,000위안·기숙 1인실 월 1,200·2인실 900위안·보험 학기 600위안·HSK 지정 고사장)",
      zh="宁波大学 2027 春季非学历汉语（2027-01-13 截止·2/25 现场报到·16~17 周·每周 16 课时·初级·中级·高级班·18~50 岁·高中以上·HSK 不要求·报名费 500 元·学费 学期 8,000·学年 16,000 元·宿舍 单人间 1,200·双人间 900 元/月·保险 600 元/学期·HSK 考点）",
      en="Ningbo University Spring 2027 non-degree Chinese language programme (deadline 13 January 2027 · on-site registration 25 February · 16-17 weeks, 16 class hours a week · elementary, intermediate and advanced classes · age 18-50 · high school or above · no HSK required · 500 RMB application fee · tuition 8,000 a semester, 16,000 a year · single room 1,200, double room 900 RMB a month · insurance 600 RMB a semester · HSK test centre)",
      ko_note="<b>2027-01-13 截止</b>·<b>2/25 현장 등록</b> · 16~17주·주 16시간·초급·중급·고급 반 · 18~50세·고졸 이상·<b>HSK 불요</b> · 지원비 500위안·학비 8,000/학기·16,000/학년 · 기숙 1인실 1,200·2인실 900위안/월·보험 600위안/학기 · HSK 지정 고사장",
      zh_note="<b>2027-01-13 截止</b>·<b>2/25 现场报到</b> · 16~17 周·每周 16 课时·初级·中级·高级班 · 18~50 岁·高中以上·<b>HSK 不要求</b> · 报名费 500 元·学费 8,000/学期·16,000/学年 · 宿舍 单人间 1,200·双人间 900 元/月·保险 600 元/学期 · HSK 考点",
      en_note="<b>Deadline 13 January 2027</b> · <b>on-site registration 25 February</b> · 16-17 weeks, 16 class hours a week, elementary, intermediate and advanced classes · age 18-50, high school or above, <b>no HSK required</b> · 500 RMB application fee, tuition 8,000 a semester or 16,000 a year · single room 1,200, double room 900 RMB a month, insurance 600 RMB a semester · HSK test centre"),
 dict(slug="gdufs-translation-2027", cafe=134, date="2027-03-15",
      ko_rot="광동외대 2027 신한학계획 번역석사", zh_rot="广东外语外贸大学 2027 新汉学计划翻译硕士", en_rot="GDUFS 2027 New Sinology Translation Master's",
      ko_date="2027년 3월 15일", zh_date="2027年3月15日", en_date="15 March 2027",
      ko="광동외대 2027 신한학계획 외국 번역석사(2027-01-01~03-15·2027년 9월 입학·학제 3년·번역학 영어·러시아어·스페인어·태국어 4방향·HSK 6급 180·비중국 국적·모국어 비중국어·관련 전공 학사 이상·만 40세 이하·추천기관 추천·pmplatform.chinese.cn + gdufs.17gz.org·학습계획 1,500자·추천서 2통·연도 평가)",
      zh="广东外语外贸大学 2027 年「新汉学计划」外国翻译硕士（2027-01-01~03-15·2027 年 9 月入学·学制 3 年·翻译学 英语·俄语·西班牙语·泰语 4 个方向·HSK 6 级 180·非中国公民·母语非中文·相关专业本科以上·40 周岁以下·推荐机构推荐·pmplatform.chinese.cn + gdufs.17gz.org·学习计划 1,500 字·推荐信 2 封·年度评审）",
      en="Guangdong University of Foreign Studies 2027 New Sinology Programme translation master's (1 January to 15 March 2027 · entry September 2027 · 3 years · Translation Studies in English, Russian, Spanish and Thai · HSK Level 6 at 180 · non-Chinese citizen, non-native Chinese speaker · bachelor's or above in a related field · under 40 · nominated by a nominating body · pmplatform.chinese.cn plus gdufs.17gz.org · study plan 1,500 characters · two recommendation letters · annual review)",
      ko_note="<b>2027-01-01~03-15 报名</b>·9월 입학·학제 3년 · 번역학 4방향(영어·러시아어·스페인어·태국어) · <b>HSK 6급 180</b>·관련 전공 학사 이상·40세 이하 · 추천기관 추천·<b>pmplatform.chinese.cn + gdufs.17gz.org</b> · 학습계획 1,500자·추천서 2통·연도 평가 · 「신한학계획」 장학금",
      zh_note="<b>2027-01-01~03-15 申请</b>·9 月入学·学制 3 年 · 翻译学 4 个方向（英语·俄语·西班牙语·泰语）· <b>HSK 6 级 180</b>·相关专业本科以上·40 周岁以下 · 推荐机构推荐·<b>pmplatform.chinese.cn + gdufs.17gz.org</b> · 学习计划 1,500 字·推荐信 2 封·年度评审 · 「新汉学计划」奖学金",
      en_note="<b>Application 1 January to 15 March 2027</b> · entry September, 3 years · Translation Studies in four directions (English, Russian, Spanish, Thai) · <b>HSK Level 6 at 180</b>, bachelor's or above in a related field, under 40 · nominate via a nominating body · <b>pmplatform.chinese.cn plus gdufs.17gz.org</b> · study plan 1,500 characters, two recommendation letters, annual review · New Sinology Programme scholarship"),
 dict(slug="gzucm-csc-2027", cafe=135, date="2027-03-01",
      ko_rot="광주중의약대 2027 CSC 고수평", zh_rot="广州中医药大学 2027 CSC 高水平", en_rot="Guangzhou University of Chinese Medicine 2027 CSC High-Level",
      ko_date="2027년 3월 1일", zh_date="2027年3月1日", en_date="1 March 2027",
      ko="광주중의약대 2027 중국정부장학금 고수평(2027-03-01 마감·기관 10572·B류·CSC 시스템·석·박 각 3년·HSK 5급 180·석 35·박 40세 이하·학비면제·무료 숙소 또는 보조금·생활비 석 3,000·박 3,500위안·보험 800위안/년·지원 전 국제학원에 예비입학 통지서 신청·면접·7~8월 합격 통지)",
      zh="广州中医药大学 2027 年中国政府奖学金高水平研究生（2027-03-01 截止·机构编号 10572·B 类·CSC 系统·硕士·博士均 3 年·HSK 5 级 180·硕士 35·博士 40 周岁以下·免学费·免费宿舍或住宿补贴·生活费 硕士 3,000·博士 3,500 元/月·保险 800 元/年·截止前向国际学院申请预录取通知书·面试·7~8 月录取通知）",
      en="Guangzhou University of Chinese Medicine 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 March 2027 · agency number 10572 · Type B · CSC system · master's and PhD both 3 years · HSK Level 5 at 180 · master's under 35, PhD under 40 · tuition waived, free dormitory or accommodation subsidy · stipend 3,000 master's / 3,500 PhD RMB a month · insurance 800 RMB a year · request the pre-admission notice from the International College before the deadline · interview · admission letter July-August)",
      ko_note="CSC 고수평(B) <b>2027-03-01 截止</b> · 기관 <b>10572</b> · 석·박 각 3년 · <b>HSK 5급 180</b> · 석 35·박 40세 이하 · 학비 면제·무료 숙소 또는 보조금·월 3,000/3,500위안·보험 800위안/년 · <b>국제학원에 예비입학 통지서 신청</b>·면접·7~8월 합격 통지",
      zh_note="CSC 高水平（B 类）<b>2027-03-01 截止</b> · 机构 <b>10572</b> · 硕士·博士均 3 年 · <b>HSK 5 级 180</b> · 硕士 35·博士 40 周岁以下 · 免学费·免费宿舍或住宿补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年 · <b>向国际学院申请预录取通知书</b>·面试·7~8 月录取通知",
      en_note="CSC High-Level (Type B) <b>deadline 1 March 2027</b> · agency <b>10572</b> · master's and PhD both 3 years · <b>HSK Level 5 at 180</b> · master's under 35, PhD under 40 · tuition waived, free dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · <b>request the pre-admission notice from the International College</b> · interview · admission letter July-August"),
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
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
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

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    slugs = {it.get('slug') for it in d['items']}
    short = {
        'scnu-phd-2027': ('화남사범대 국제학생 박사', '华南师范大学 国际学生博士', 'South China Normal University International PhD'),
        'cqu-csc-2027': ('충칭대 CSC 고수평', '重庆大学 CSC 高水平', 'Chongqing University CSC High-Level'),
        'cqu-grad-2027': ('충칭대 국제학생 연구생', '重庆大学 国际学生研究生', 'Chongqing University International Postgraduate'),
        'njfu-master-2027': ('남경임업대 국제학생 석사', '南京林业大学 国际学生硕士', "Nanjing Forestry University International Master's"),
        'njfu-csc-2027': ('남경임업대 CSC 고수평', '南京林业大学 CSC 高水平', 'Nanjing Forestry University CSC High-Level'),
        'nnu-grad-2027': ('남경사범대 국제학생 석·박사', '南京师范大学 国际学生硕博', "Nanjing Normal University International Master's and PhD"),
        'nnu-csc-2027': ('남경사범대 CSC 고수평', '南京师范大学 CSC 高水平', 'Nanjing Normal University CSC High-Level'),
        'sustech-grad-2027': ('남방과기대 국제연구생', '南方科技大学 国际研究生', 'SUSTech International Graduate'),
        'bjfu-grad-2027': ('북경임업대 국제학생 석·박사', '北京林业大学 国际学生硕博', "Beijing Forestry University International Master's and PhD"),
        'hlju-csc-2027': ('흑룡강대 CSC 고수평', '黑龙江大学 CSC 高水平', 'Heilongjiang University CSC High-Level'),
        'jxnu-csc-2027': ('강서사범대 CSC 고수평', '江西师范大学 CSC 高水平', 'Jiangxi Normal University CSC High-Level'),
        'htu-grad-2027': ('하남사범대 국제학생', '河南师范大学 国际学生', 'Henan Normal University International Students'),
        'nufe-undergrad-2027': ('남경재경대 국제학생 학부', '南京财经大学 国际学生本科', 'Nanjing University of Finance and Economics International Undergraduate'),
        'lnut-csc-2027': ('요녕공업대 CSC 고수평', '辽宁工业大学 CSC 高水平', 'Liaoning University of Technology CSC High-Level'),
        'btbu-csc-2027': ('북경공상대 CSC 고수평', '北京工商大学 CSC 高水平', 'Beijing Technology and Business University CSC High-Level'),
        'nbu-language-2027': ('닝보대 봄학기 중국어 연수', '宁波大学 春季汉语进修', 'Ningbo University Spring Chinese Language'),
        'gdufs-translation-2027': ('광동외대 신한학계획 번역석사', '广东外语外贸大学 新汉学计划翻译硕士', 'GDUFS New Sinology Translation Master'),
        'gzucm-csc-2027': ('광주중의약대 CSC 고수평', '广州中医药大学 CSC 高水平', 'Guangzhou University of Chinese Medicine CSC High-Level'),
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
        d['version'] = '2026-12-26a'
        d['updated'] = '2026-12-26 09:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
