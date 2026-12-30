# -*- coding: utf-8 -*-
"""2026-12-30 23:30 야간 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/270~274) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 5건을 더해 version 을 2026-12-30i 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="dhu-csc-2027", cafe=270, order=270, date="2027-01-31",
         ko_rot="동화대 2027 CSC 고수평", zh_rot="东华大学 2027 CSC 高水平", en_rot="Donghua University 2027 CSC High-Level",
         ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
         ko="동화대학교 2027~2028 중국정부장학금 고수평 연구생(B류·기관코드 10255·2027-01-31 마감·석 2~3년·박 4년·2027년 9월 입학·중문·영문 수업·학비·교내 숙소비·종합의료보험 면제·생활비 석 3,000·박 3,500위안·석 35·박 40세 이하(자비 석 40·박 45세 이하)·중문 HSK 5급 210+HSKK·영문 IELTS 6.0 또는 TOEFL iBT 80·성적 2025-09-01 이후 시험·전 학력 해당 언어 이수 시 면제·동화대 온라인 지원 시스템 신청·지원비 800위안 불환→예비 입학허가서→CGSIS Type B·10255 제출→CSC 전문가 심사→결과·미선정 시 SGS 등 자동 이관·서류 11종(여권 2028-02-01 이후·학력·성적·어학·C.V.·연구 계획서(연구 계획+학습 계획)·추천서 2통(서명일 2025-09-01 이후)·지도교수 의향서(박사)·무범죄 2026-11-01 이후·경제 보증 2026-11-01 이후·《中国政府奖学金申请表》+체격검사 2026-11-01 이후·부속 검사 보고서))",
         zh="东华大学 2027~2028 年中国政府奖学金高水平研究生（B 类·机构代码 10255·2027-01-31 截止·硕士 2~3 年·博士 4 年·2027 年 9 月入学·中文·英文授课·学费·校内住宿费·综合医疗保险费免除·生活费 硕 3,000·博 3,500 元/月·硕士 35·博士 40 周岁以下（自费 硕 40·博 45 周岁以下）·中文 HSK 5 级 210+HSKK·英文 IELTS 6.0 或 TOEFL iBT 80·成绩为 2025-09-01 以后考试·全学历以该语言修读者免交·东华大学在线申请系统先申请·申请费 800 元不退→预录取通知书→CGSIS Type B·10255 提交→CSC 专家评审→结果·未获 CSC 者自动转入 SGS 等入学奖学金·材料 11 项（护照 2028-02-01 以后·学历·成绩单·语言·C.V.·研究计划书（研究计划+学习计划）·推荐信 2 封（签名日 2025-09-01 以后）·导师意向书（博士）·无犯罪 2026-11-01 以后·经济担保 2026-11-01 以后·《中国政府奖学金申请表》+体检表 2026-11-01 以后·附检查报告））",
         en="Donghua University 2027–2028 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10255 · closes 31 Jan 2027 · master's 2–3 years · PhD 4 years · entry September 2027 · Chinese and English taught · tuition, on-campus accommodation and comprehensive medical insurance waived · stipend 3,000 master's / 3,500 PhD RMB a month · master's under 35, PhD under 40 (self-funded under 40 / 45) · Chinese HSK Level 5 at 210 + HSKK · English IELTS 6.0 or TOEFL iBT 80 · tests after 1 Sept 2025 · exempt with all previous education in that language · apply first in the Donghua online system, 800 RMB fee non-refundable → pre-admission notice → CGSIS Type B, 10255 → CSC expert review → result; those not awarded CSC move automatically to SGS and other entrance scholarships · 11 documents (passport beyond 1 Feb 2028 · diploma · transcripts · language · C.V. · research plan (research + study plan) · two recommendation letters (signed after 1 Sept 2025) · supervisor's intent letter (PhD) · non-criminal record after 1 Nov 2026 · financial guarantee after 1 Nov 2026 · CSC form and medical form after 1 Nov 2026 with test reports))",
         ko_note="<b>2027-01-31 마감</b>·<b>B류·기관코드 10255</b>·석 2~3년·박 4년·2027년 9월 입학 · 중문·영문 수업 · 중문 <b>HSK 5급 210+HSKK</b>·영문 IELTS 6.0·TOEFL iBT 80(2025-09-01 이후 시험) · 석 35·박 40세 이하 · 학비·교내 숙소·보험 면제·생활비 <b>석 3,000·박 3,500위안/월</b> · 동화대 온라인 신청(지원비 <b>800위안 불환</b>)→예비 입학허가서→CGSIS Type B·10255 · 서류 11종·<b>박사 지도교수 의향서</b>·무범죄·경제 보증·체검 2026-11-01 이후",
         zh_note="<b>2027-01-31 截止</b>·<b>B 类·机构代码 10255</b>·硕士 2~3 年·博士 4 年·2027 年 9 月入学 · 中文·英文授课 · 中文 <b>HSK 5 级 210+HSKK</b>·英文 IELTS 6.0·TOEFL iBT 80（2025-09-01 以后考试） · 硕士 35·博士 40 周岁以下 · 学费·校内住宿·保险免除·生活费 <b>硕 3,000·博 3,500 元/月</b> · 东华大学在线申请（申请费 <b>800 元不退</b>）→预录取通知书→CGSIS Type B·10255 · 材料 11 项·<b>博士导师意向书</b>·无犯罪·经济担保·体检 2026-11-01 以后",
         en_note="<b>Closes 31 Jan 2027</b> · <b>Type B · agency code 10255</b> · master's 2–3 years, PhD 4 years, entry September 2027 · Chinese and English taught · Chinese <b>HSK Level 5 at 210 + HSKK</b> · English IELTS 6.0 · TOEFL iBT 80 (tests after 1 Sept 2025) · master's under 35, PhD under 40 · tuition, on-campus accommodation and insurance waived · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · Donghua online application (fee <b>800 RMB, non-refundable</b>) → pre-admission notice → CGSIS Type B, 10255 · 11 documents · <b>PhD supervisor's intent letter</b> · non-criminal record, financial guarantee and medical form after 1 Nov 2026"),
    dict(slug="zzu-csc-2027", cafe=271, order=271, date="2027-02-28",
         ko_rot="정주대 2027 CSC 고수평", zh_rot="郑州大学 2027 CSC 高水平", en_rot="Zhengzhou University 2027 CSC High-Level",
         ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
         ko="정주대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10459·2026-10-16~2027-02-28 접수·석 3년·박 4년·2027년 가을학기·B류 후보 연 50명 내외·A류大使馆 경로 2027-04-30 마감·학비 면제·교내 숙소 무료·생활비 석 3,000·박 3,500위안·종합의료보험·비중국 국적·여권 18개월 이상·석 35·박 40세 이하 표기 없음·석사 학사·박사 석사·어학 최소 점수 2027 공지에 미표기(전공 수업 언어별 확인)·지도교수 수락서 먼저·정주대 온라인 시스템+CSC 시스템 B류·10459 각각 신청·서류 10종(학위·성적(박: 본+석)·어학 성적·여권·중국 거류 허가 사본·전교 품행 증명·자기소개서·학습계획(박사 연구계획서 3,000단어 이상·지도교수 서명·표절 검사)·추천서 2통(부교수 이상)·지도교수 수락서·체격검사·무범죄)·동시 마감 정주대 총장장학금(박사) 1차·허난성 정부장학금(석사) 1차·CSC 미선정 시 박사 총장장학금 전액·석사 허난성 정부장학금)",
         zh="郑州大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10459·2026-10-16~2027-02-28 申请·硕士 3 年·博士 4 年·2027 年秋季入学·B 类候选每年约 50 名·A 类大使馆途径 2027-04-30 截止·学费免除·校内住宿免费·生活费 硕 3,000·博 3,500 元/月·综合医疗保险·非中国国籍·护照 18 个月以上·硕士学士·博士硕士·语言最低分 2027 公告未列（按专业授课语言确认）·先联系导师取导师接收函·郑州大学在线系统+CSC 系统 B 类·10459 分别申请·材料 10 项（学位·成绩单（博士：本科+硕士）·语言成绩·护照·中国居留许可复印件·前校品行证明·自我介绍书·学习计划（博士研究计划书 3,000 词以上·导师签名·查重）·推荐信 2 封（副教授以上）·导师接收函·体检记录·无犯罪记录）·同日截止郑州大学校长奖学金（博士）1 次·河南省政府奖学金（硕士）1 次·CSC 落选时博士转校长奖学金全额·硕士转河南省政府奖学金）",
         en="Zhengzhou University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10459 · apply 16 Oct 2026 – 28 Feb 2027 · master's 3 years · PhD 4 years · entry autumn 2027 · about 50 Type B candidates a year · Type A embassy route closes 30 Apr 2027 · tuition waived · free on-campus accommodation · stipend 3,000 master's / 3,500 PhD RMB a month · comprehensive medical insurance · non-Chinese national · passport valid 18 months+ · master's: bachelor's · PhD: master's · no minimum language scores listed for 2027 (confirm by the major) · contact a supervisor first for the acceptance letter · submit separately in the ZZU online system and the CSC system (Type B, 10459) · 10 documents (diploma · transcripts (PhD: bachelor's + master's) · language score · passport · China residence permit copy · previous school conduct certificate · self-introduction and study plan (PhD research proposal 3,000+ words, supervisor signature, plagiarism check) · two recommendation letters (associate professor or above) · supervisor acceptance letter · medical record · non-criminal record) · the same day closes the ZZU President's Scholarship (PhD, round 1) and Henan Provincial Government Scholarship (master's, round 1) · if not selected by CSC, PhD move to the full President's Scholarship and master's to the Henan Provincial Government Scholarship)",
         ko_note="<b>2027-02-28 마감</b>(2026-10-16 접수)·<b>B류·기관코드 10459</b>·석 3년·박 4년·2027년 가을학기 · <b>지도교수 수락서 먼저</b>·정주대 온라인 시스템+CSC 시스템 각각 신청 · 어학 최소 점수 2027 공지 미표기(전공 수업 언어별 확인) · 학비·교내 숙소 면제·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 · 서류 10종·<b>박사 연구계획서 3,000단어 이상·표절 검사</b>·추천서 2통 · B류 후보 연 50명 내외·CSC 미선정 시 박사 총장장학금·석사 허난성 정부장학금",
         zh_note="<b>2027-02-28 截止</b>（2026-10-16 申请）·<b>B 类·机构代码 10459</b>·硕士 3 年·博士 4 年·2027 年秋季入学 · <b>先取导师接收函</b>·郑州大学在线系统+CSC 系统分别申请 · 语言最低分 2027 公告未列（按专业授课语言确认） · 学费·校内住宿免除·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 · 材料 10 项·<b>博士研究计划书 3,000 词以上·查重</b>·推荐信 2 封 · B 类候选每年约 50 名·CSC 落选时博士转校长奖学金·硕士转河南省政府奖学金",
         en_note="<b>Closes 28 Feb 2027</b> (from 16 Oct 2026) · <b>Type B · agency code 10459</b> · master's 3 years, PhD 4 years, entry autumn 2027 · <b>supervisor acceptance letter first</b> · submit in both the ZZU online system and the CSC system · no minimum language scores listed for 2027 (confirm by the major) · tuition and on-campus accommodation waived · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance · 10 documents · <b>PhD research proposal 3,000+ words, plagiarism check</b> · two recommendation letters · about 50 Type B candidates a year · if not selected by CSC, PhD move to the President's Scholarship and master's to the Henan Provincial Government Scholarship"),
    dict(slug="heu-csc-2027", cafe=272, order=272, date="2027-01-31",
         ko_rot="하얼빈공정대 2027 CSC 고수평", zh_rot="哈尔滨工程大学 2027 CSC 高水平", en_rot="Harbin Engineering University 2027 CSC High-Level",
         ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
         ko="하얼빈공정대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10217·2026-12-15~2027-01-31 마감·석 3년·박 4년(중문 수업 어학 보충 1년 포함)·2027년 9월 입학·중문·영문 수업·학비·교내 숙소 면제(학비 99,000~168,000·숙소 25,200~52,800위안 상당)·생활비 석 3,000·박 3,500위안·종합의료보험 800위안/년·항공료·가족 경비 본인 부담·석 35·박 40세 이하·평균 75점(100점 만점) 이상·다른 장학금 동시 지원 불가·중문 HSK 4급·영문 TOEFL 90 또는 IELTS 6.0(2027 모집요강 기준)·직접 지원(우편·방문, 이메일 불가)·겨울방학 기간 서류 발송 금지·온라인 지원서·여권·공증 학력·공증 성적·어학·학습계획서·추천서 2통·《外国人体格检查记录》6개월·무범죄·지원비 400위안 불환·1학년 기숙사비 4,800위안·석·박은 CSCA 미제출)",
         zh="哈尔滨工程大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10217·2026-12-15~2027-01-31 截止·硕士 3 年·博士 4 年（中文授课含 1 年语言补习）·2027 年 9 月入学·中文·英文授课·学费·校内住宿免除（学费 99,000~168,000·住宿 25,200~52,800 元相当）·生活费 硕 3,000·博 3,500 元/月·综合医疗保险 800 元/年·机票·家属费用自理·硕士 35·博士 40 周岁以下·平均分 75 分（百分制）以上·不能同时申请其他奖学金·中文 HSK 4 级·英文 TOEFL 90 或 IELTS 6.0（2027 招生简章标准）·直接申请（邮寄·到场，不接受邮件）·寒假期间不要寄送材料·在线申请表·护照·公证学历·公证成绩单·语言证明·学习计划书·推荐信 2 封·《外国人体格检查记录》6 个月·无犯罪记录·申请费 400 元不退·1 年级住宿费 4,800 元·硕博不提交 CSCA）",
         en="Harbin Engineering University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10217 · 15 Dec 2026 – 31 Jan 2027 · master's 3 years · PhD 4 years (Chinese-taught includes 1 year of language preparation) · entry September 2027 · Chinese and English taught · tuition and on-campus accommodation waived (tuition worth 99,000–168,000, accommodation 25,200–52,800 RMB) · stipend 3,000 master's / 3,500 PhD RMB a month · comprehensive medical insurance 800 RMB a year · airfare and family expenses self-paid · master's under 35, PhD under 40 · average 75 of 100 or above · no other scholarship at the same time · Chinese HSK Level 4 · English TOEFL 90 or IELTS 6.0 (2027 admissions guide) · apply directly (mail or in person, no email) · do not send during the winter break · online form · passport · notarised diploma · notarised transcripts · language proof · study plan · two recommendation letters · Foreigner Physical Examination Record 6 months · non-criminal record · 400 RMB fee non-refundable · first-year dormitory fee 4,800 RMB · master's and PhD do not submit CSCA)",
         ko_note="<b>2027-01-31 마감</b>(2026-12-15 접수·조기 마감)·<b>B류·기관코드 10217</b>·석 3년·박 4년(중문 수업 어학 보충 1년) · 중문 <b>HSK 4급</b>·영문 TOEFL 90·IELTS 6.0 · 평균 <b>75점</b> 이상 · 석 35·박 40세 이하 · 학비·교내 숙소 면제·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 800위안/년 · <b>우편·방문 직접 지원(이메일 불가)·방학 중 발송 금지</b> · 지원비 <b>400위안 불환</b>·1학년 기숙 4,800위안 · 서류 10종·석·박 CSCA 미제출",
         zh_note="<b>2027-01-31 截止</b>（2026-12-15 申请·较早截止）·<b>B 类·机构代码 10217</b>·硕士 3 年·博士 4 年（中文授课含 1 年语言补习） · 中文 <b>HSK 4 级</b>·英文 TOEFL 90·IELTS 6.0 · 平均分 <b>75 分</b>以上 · 硕士 35·博士 40 周岁以下 · 学费·校内住宿免除·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 800 元/年 · <b>邮寄·到场直接申请（不接受邮件）·假期不要寄送</b> · 申请费 <b>400 元不退</b>·1 年级住宿费 4,800 元 · 材料 10 项·硕博不提交 CSCA",
         en_note="<b>Closes 31 Jan 2027</b> (from 15 Dec 2026, earlier deadline) · <b>Type B · agency code 10217</b> · master's 3 years, PhD 4 years (Chinese-taught includes 1 year of language preparation) · Chinese <b>HSK Level 4</b> · English TOEFL 90 · IELTS 6.0 · average <b>75</b> or above · master's under 35, PhD under 40 · tuition and on-campus accommodation waived · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance 800 RMB a year · <b>apply directly by mail or in person (no email) · do not send during the break</b> · 400 RMB fee non-refundable · first-year dormitory 4,800 RMB · 10 documents · no CSCA for master's and PhD"),
    dict(slug="hebut-csc-2027", cafe=273, order=273, date="2027-02-10",
         ko_rot="허베이공업대 2027 CSC 고수평", zh_rot="河北工业大学 2027 CSC 高水平", en_rot="Hebei University of Technology 2027 CSC High-Level",
         ko_date="2027년 2월 10일", zh_date="2027年2月10日", en_date="10 February 2027",
         ko="허베이공업대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10080·2026-11-27~2027-02-10 마감·전 과목 영문 수업·석사 3개(전기공학·정보통신공학·화학공학과 기술)·박사 2개(전기공학·전자과학과 기술)·학비·숙소 면제·생활비 석 3,000·박 3,500위안·종합의료보험 800위안/년·석 30·박 40세 이하·학사·성적 우수·TOEFL 85 또는 IELTS 6.0 이상+영어 능력 증명·CSC A·B 한 갈래만·CSC 시스템(B류·10080)+허베이공업대 온라인 시스템 각각 신청·서류 9종(《中国政府奖学金申请表》·여권 2027-09 이후·공증 최고 학력·성적표(영문 외 공증 번역)·어학·학습 계획 1,500자 이상·추천서 2통·《外国人体格检查表》6개월·무범죄 6개월)·서류 심사→학과 전문가 그룹 면접 후보→면접(별도 통지)→국가유학기금위원회 자격·학술 심사·자비 참고: 등록비 600위안 불환·석 22,000(관리과학과 공학 20,000)·박 30,000위안/년·숙소 1인실 월 1,050·2인실 600·4인실 300위안)",
         zh="河北工业大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10080·2026-11-27~2027-02-10 截止·全部英文授课·硕士 3 个（电气工程·信息与通信工程·化学工程与技术）·博士 2 个（电气工程·电子科学与技术）·学费·校内住宿免除·生活费 硕 3,000·博 3,500 元/月·综合医疗保险 800 元/年·硕士 30·博士 40 周岁以下·学士·成绩优秀·TOEFL 85 或 IELTS 6.0 以上+英语能力证明·CSC 仅 A 类或 B 类一条途径·CSC 系统（B 类·10080）+河北工业大学在线系统分别申请·材料 9 项（《中国政府奖学金申请表》·护照 2027-09 以后·公证最高学历·成绩单（英语以外附英文翻译公证）·语言·学习计划 1,500 字以上·推荐信 2 封·《外国人体格检查表》6 个月·无犯罪 6 个月）·材料审核→学科专家组面试候选→面试（另行通知）→国家留学基金委资格·学术审核·自费参考：注册费 600 元不退·硕士 22,000（管理科学与工程 20,000）·博士 30,000 元/年·宿舍 1 人间 1,050·2 人间 600·4 人间 300 元/月）",
         en="Hebei University of Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10080 · 27 Nov 2026 – 10 Feb 2027 · all English-taught · 3 master's (electrical engineering · information and communication engineering · chemical engineering and technology) · 2 PhD (electrical engineering · electronic science and technology) · tuition and on-campus accommodation waived · stipend 3,000 master's / 3,500 PhD RMB a month · comprehensive medical insurance 800 RMB a year · master's under 30, PhD under 40 · bachelor's, strong grades · TOEFL 85 or IELTS 6.0+ plus proof of English ability · only one CSC route, Type A or B · submit in the CSC system (Type B, 10080) and the HEBUT online system · 9 documents (CSC form · passport beyond Sept 2027 · notarised highest diploma · transcripts (notarised English translation) · language · study plan 1,500+ characters · two recommendation letters · Foreigner Physical Examination Form 6 months · non-criminal record 6 months) · document review → expert panel interview candidates → interview (notified separately) → CSC qualification and academic review · self-funded reference: registration fee 600 RMB non-refundable · master's 22,000 (management science and engineering 20,000) · PhD 30,000 RMB a year · dormitory single 1,050, double 600, quad 300 RMB a month)",
         ko_note="<b>2027-02-10 마감</b>(2026-11-27 접수)·<b>B류·기관코드 10080</b>·전 과목 <b>영문 수업</b>·석 3개·박 2개 전공 · 석 30·박 40세 이하 · <b>TOEFL 85·IELTS 6.0</b> · 학비·숙소 면제·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 800위안/년 · CSC 시스템+학교 온라인 시스템 <b>두 곳 모두</b> 신청 · 서류 9종·학습 계획 1,500자 이상·추천서 2통 · 자비 참고 등록비 600위안·석 22,000·박 30,000위안/년",
         zh_note="<b>2027-02-10 截止</b>（2026-11-27 申请）·<b>B 类·机构代码 10080</b>·全部 <b>英文授课</b>·硕士 3 个·博士 2 个专业 · 硕士 30·博士 40 周岁以下 · <b>TOEFL 85·IELTS 6.0</b> · 学费·住宿免除·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 800 元/年 · CSC 系统+学校在线系统<b>两处都交</b> · 材料 9 项·学习计划 1,500 字以上·推荐信 2 封 · 自费参考 注册费 600 元·硕士 22,000·博士 30,000 元/年",
         en_note="<b>Closes 10 Feb 2027</b> (from 27 Nov 2026) · <b>Type B · agency code 10080</b> · <b>all English-taught</b> · 3 master's, 2 PhD majors · master's under 30, PhD under 40 · <b>TOEFL 85 · IELTS 6.0</b> · tuition and accommodation waived · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance 800 RMB a year · submit in <b>both</b> the CSC system and the HEBUT online system · 9 documents · study plan 1,500+ characters · two recommendation letters · self-funded reference: registration fee 600 RMB · master's 22,000 · PhD 30,000 RMB a year"),
    dict(slug="hnnu-csc-2027", cafe=274, order=274, date="2027-02-21",
         ko_rot="호남사범대 2027 CSC 고수평", zh_rot="湖南师范大学 2027 CSC 高水平", en_rot="Hunan Normal University 2027 CSC High-Level",
         ko_date="2027년 2월 21일", zh_date="2027年2月21日", en_date="21 February 2027",
         ko="호남사범대학교 2027-2028 중국정부장학금 고수평 연구생(B류·기관코드 10542·2027-02-21 마감·석사 2~3년·박사 4년·중문 수업·2027년 9월 입학·학비 전액·교내 숙소 면제·생활비 석 3,000·박 3,500위안·재학 기간 보험·중국어 보충 과정 포함 가능·비중국 국적·원칙상 해외 신입생·석 35·박 40세 이하·성적 우수·무범죄·타 장학금 중복 불가(일회성 제외)·HSK 4급 이상(중문 수업 학위자는 중국어 수업 증명서)·CSC 시스템(B류·10542)+호남사범대 유학생 지원 시스템 두 곳·서류 9종(申请表·여권 2027-09 이후·공증 최고 학력·성적표·어학·학습·연구 계획·추천서 2통·《外国人体格检查表》6개월·무범죄)+5분 이내 자기소개 영상·자격·서류 심사→학교 내 심사→CSC 전문가 심사→입학허가서·JW201)",
         zh="湖南师范大学 2027-2028 年中国政府奖学金高水平研究生（B 类·机构代码 10542·2027-02-21 截止·硕士 2~3 年·博士 4 年·中文授课·2027 年 9 月入学·学费全免·校内住宿免费·生活费 硕 3,000·博 3,500 元/月·在读期间保险·可含中文补习·非中国国籍·原则上海外新生·硕士 35·博士 40 周岁以下·成绩优秀·无犯罪·不得同时享受其他奖学金（一次性除外）·HSK 4 级以上（中文授课学位者凭中文授课证明）·CSC 系统（B 类·10542）+湖南师范大学留学生申请系统两处·材料 9 项（申请表·护照 2027-09 以后·公证最高学历·成绩单·语言·学习·研究计划·推荐信 2 封·《外国人体格检查表》6 个月·无犯罪）+5 分钟以内自我介绍视频·资格·材料审核→校内评审→CSC 专家评审→录取通知书·JW201）",
         en="Hunan Normal University 2027–2028 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10542 · closes 21 Feb 2027 · master's 2–3 years · PhD 4 years · Chinese-taught · entry September 2027 · full tuition waiver · free on-campus accommodation · stipend 3,000 master's / 3,500 PhD RMB a month · insurance · Chinese preparation may be included · non-Chinese national · in principle new students from abroad · master's under 35, PhD under 40 · strong grades · no criminal record · no other scholarship at the same time (one-off excepted) · HSK Level 4+ (Chinese-language instruction certificate for graduates of Chinese-taught degrees) · submit in the CSC system (Type B, 10542) and the HNNU application system · 9 documents (application form · passport beyond Sept 2027 · notarised highest diploma · transcripts · language · study or research plan · two recommendation letters · Foreigner Physical Examination Form 6 months · non-criminal record) + self-introduction video under 5 minutes · eligibility and document review → university review → CSC expert review → admission letter and JW201)",
         ko_note="<b>2027-02-21 마감</b>·<b>B류·기관코드 10542</b>·석 2~3년·박 4년·중문 수업·2027년 9월 입학 · <b>HSK 4급 이상</b> · 석 35·박 40세 이하·성적 우수 · 학비 전액·교내 숙소 면제·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 · CSC 시스템+학교 유학생 지원 시스템 <b>두 곳</b>·<b>5분 이내 자기소개 영상 필수</b> · 서류 9종+영상·원칙상 해외 신입생",
         zh_note="<b>2027-02-21 截止</b>·<b>B 类·机构代码 10542</b>·硕士 2~3 年·博士 4 年·中文授课·2027 年 9 月入学 · <b>HSK 4 级以上</b> · 硕士 35·博士 40 周岁以下·成绩优秀 · 学费全免·校内住宿免费·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 · CSC 系统+学校留学生申请系统<b>两处</b>·<b>5 分钟以内自我介绍视频必交</b> · 材料 9 项+视频·原则上海外新生",
         en_note="<b>Closes 21 Feb 2027</b> · <b>Type B · agency code 10542</b> · master's 2–3 years, PhD 4 years, Chinese-taught, entry September 2027 · <b>HSK Level 4+</b> · master's under 35, PhD under 40, strong grades · full tuition waiver · free on-campus accommodation · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance · submit in <b>both</b> the CSC system and the HNNU application system · <b>self-introduction video under 5 minutes required</b> · 9 documents + video · in principle new students from abroad"),
]

SHORT = {
    'dhu-csc-2027': ('동화대 CSC 고수평', '东华大学 CSC 高水平', 'Donghua University CSC High-Level'),
    'zzu-csc-2027': ('정주대 CSC 고수평', '郑州大学 CSC 高水平', 'Zhengzhou University CSC High-Level'),
    'heu-csc-2027': ('하얼빈공정대 CSC 고수평', '哈尔滨工程大学 CSC 高水平', 'Harbin Engineering University CSC High-Level'),
    'hebut-csc-2027': ('허베이공업대 CSC 고수평', '河北工业大学 CSC 高水平', 'Hebei University of Technology CSC High-Level'),
    'hnnu-csc-2027': ('호남사범대 CSC 고수평', '湖南师范大学 CSC 高水平', 'Hunan Normal University CSC High-Level'),
}

DATED = sorted(S, key=lambda x: x['order'])
ALL = DATED


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    raw = open(path, encoding='utf-8').read()
    raw = raw.replace('https://cafe.daum.net/nihaoabroad/Oul2/888', 'https://cafe.daum.net/nihaoabroad/V6Iw/265')
    raw = raw.replace('산서사범대', '섬서사범대')
    lines = raw.split('\n')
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
        disp = s.get('date_ko') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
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
        disp = s.get('date_zh') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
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
        disp = s.get('date_en') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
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
    TODAY = '2026-12-30'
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
        d['version'] = '2026-12-30i'
        d['updated'] = '2026-12-30 23:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
