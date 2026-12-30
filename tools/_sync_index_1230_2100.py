# -*- coding: utf-8 -*-
"""2026-12-30 21:00 동기화 — 3개 언어 첫 화면에 신규 7곳(카페 V6Iw/262~264·266~269) 반영,
기존 섬서사범대 CSC 고수평(snnu-csc-2027) 카페 링크를 Oul2/888 → V6Iw/265 로 교체(이름 오타 산서→섬서 정정).

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 7건을 더해 version 을 2026-12-30h 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="hrbust-advanced-2027", cafe=262, order=262, date="2027-06-15",
         ko_rot="하얼빈이공대 2027 전문 연수", zh_rot="哈尔滨理工大学 2027 专业进修", en_rot="Harbin Univ. of Science and Technology professional advanced study 2027",
         ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
         ko="하얼빈이공대학교 2027 전문 연수(비학위·일반 연수생·고급 연수생·한 학기~한 학년·봄학기 2026-12-15 지남·가을학기 2027-06-15 마감·일반: 대학 2학년 이상·고급: 석사 이상·HSK 4급 또는 TOEFL 80·IELTS 5.5(어학 성적 없으면 학교 평가)·일반 학비 한 학기 6,500·1년 12,000위안·고급 9,500·18,000위안·기숙 30·25·20위안/일·보험 500·1,000위안·서류 8종(입학신청서 Word+서명 PDF·추천서·최종 학력·성적·어학·여권·체격검사 6개월·무범죄 또는 약속서)·국제교류처→학원 재심·평가→교무처 최종 심사·1월/7월 중순 입학통지서·JW202 또는 DQ표·X1은 30일 내 체류허가·수료증(학위 없음))",
         zh="哈尔滨理工大学 2027 年专业进修（非学历·一般进修生·高级进修生·一学期至一学年·春季 2026-12-15 已过·秋季 2027-06-15 截止·一般：大学二年级以上·高级：硕士以上·HSK 4 级或 TOEFL 80·IELTS 5.5（无语言成绩参加学校考核）·一般学费 一学期 6,500·一年 12,000 元·高级 9,500·18,000 元·宿舍 30·25·20 元/天·保险 500·1,000 元·材料 8 项（入学申请表 Word+签名 PDF·推荐信·最终学历·成绩单·语言证明·护照·体检 6 个月·无犯罪或承诺书）·国际交流合作处→学院复审·考核→教务处最终审核·1 月/7 月中旬录取通知书·JW202 或 DQ 表·X1 入境 30 日内居留许可·结业证书（不授学位））",
         en="Harbin University of Science and Technology 2027 Professional Advanced Study (non-degree · general and senior advanced students · one semester to one academic year · spring 2026-12-15 passed · autumn closes 15 June 2027 · general: second-year university and above · senior: master's and above · HSK Level 4 or TOEFL 80 · IELTS 5.5 (no score: university assessment) · general tuition 6,500 a semester or 12,000 a year · senior 9,500 or 18,000 · dormitory 30, 25, 20 RMB a day · insurance 500 or 1,000 RMB · 8 documents (application form Word and signed PDF · recommendation letter · final diploma · transcripts · language proof · passport · medical form 6 months · non-criminal record or undertaking) · International Cooperation and Exchange Office → school review and assessment → Academic Affairs Office final review · admission letter and JW202 or DQ form in mid-January or mid-July · X1: residence permit within 30 days · certificate of completion, no degree)",
         ko_note="<b>가을학기 2027-06-15 마감</b>(봄학기 2026-12-15 지남)·비학위·한 학기~한 학년 · <b>일반 연수생(대학 2학년 이상)·고급 연수생(석사 이상)</b> · HSK 4급 또는 TOEFL 80·IELTS 5.5 · 일반 학비 <b>한 학기 6,500·1년 12,000위안</b>·고급 9,500·18,000위안 · 기숙 20~30위안/일·보험 500/1,000위안 · 서류 8종·수료증(학위 없음)",
         zh_note="<b>秋季学期 2027-06-15 截止</b>（春季 2026-12-15 已过）·非学历·一学期至一学年 · <b>一般进修生（大学二年级以上）·高级进修生（硕士以上）</b> · HSK 4 级或 TOEFL 80·IELTS 5.5 · 一般学费 <b>一学期 6,500·一年 12,000 元</b>·高级 9,500·18,000 元 · 宿舍 20~30 元/天·保险 500/1,000 元 · 材料 8 项·结业证书（不授学位）",
         en_note="<b>Autumn semester closes 15 June 2027</b> (spring 2026-12-15 passed) · non-degree, one semester to one academic year · <b>general (second-year university and above) · senior (master's and above)</b> · HSK Level 4 or TOEFL 80 · IELTS 5.5 · general tuition <b>6,500 a semester or 12,000 a year</b> · senior 9,500 or 18,000 · dormitory 20–30 RMB a day · insurance 500 / 1,000 RMB · 8 documents · certificate of completion (no degree)"),
    dict(slug="jlu-undergrad-2027", cafe=263, order=263, date="2027-06-30",
         ko_rot="지린대 2027 국제학생 학부", zh_rot="吉林大学 2027 国际学生本科", en_rot="Jilin University 2027 undergraduate",
         ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
         ko="지린대학교 2027 국제학생 학부(2027-2028학년도·2027년 가을학기·2027-06-30 마감·중문 수업 32개·영문 수업 7개(기계공학·교통공학·컴퓨터과학과기술·임상의학(MBBS)·약학·임상약학·구강의학)·만 18~30세·고졸 상당·중문 수업 HSK 4급 180(외교학 HSK 5급+TOEFL·IELTS, 5년제 중문 임상의학 HSK 5급 180+생물·화학 90점+면접)·영문 6년제 임상의학(MBBS) TOEFL iBT 70 또는 IELTS 6.0+이과 70점+면접·CSCA 전원(2027 학부 전공 목록에서 과목 확인)·신청비 600위안 불환·영문 수업 학비 23,000~50,000위안/년·중문 수업 약학 25,000위안·서류 6종(여권·고졸증·성적표·어학·CSCA·체격검사 6개월)·온라인 접수 시스템·기숙 별도·이민자 외국 국적 4년+해외 2년)",
         zh="吉林大学 2027-2028 学年国际学生本科（2027 年秋季学期·2027-06-30 截止·中文授课 32 个·英文授课 7 个（机械工程·交通工程·计算机科学与技术·临床医学 MBBS·药学·临床药学·口腔医学）·18~30 周岁·高中毕业相当·中文授课 HSK 4 级 180（外交学 HSK 5 级+TOEFL·IELTS，5 年制中文临床医学 HSK 5 级 180+生物·化学 90 分+面试）·6 年制英文临床医学（MBBS）TOEFL iBT 70 或 IELTS 6.0+理科 70 分+面试·CSCA 全交（2027 本科专业目录确认科目）·报名费 600 元不退·英文授课学费 23,000~50,000 元/年·中文授课药学 25,000 元·材料 6 项（护照·高中毕业证·成绩单·语言·CSCA·体检 6 个月）·在线申请系统·住宿另计·移民者外国国籍 4 年+海外 2 年）",
         en="Jilin University 2027-2028 international undergraduate (autumn 2027 · closes 30 June 2027 · 32 Chinese-taught and 7 English-taught majors (mechanical engineering · traffic engineering · computer science and technology · clinical medicine MBBS · pharmacy · clinical pharmacy · stomatology) · aged 18–30 · senior high school equivalent · Chinese-taught HSK Level 4 at 180 (Diplomacy HSK Level 5 plus TOEFL / IELTS; five-year Chinese-taught clinical medicine HSK Level 5 at 180 plus biology and chemistry 90 and interview) · six-year English-taught clinical medicine (MBBS) TOEFL iBT 70 or IELTS 6.0 plus science 70 and interview · CSCA required from all (subjects in the 2027 undergraduate major catalogue) · 600 RMB application fee, non-refundable · English-taught tuition 23,000–50,000 RMB a year · Chinese-taught pharmacy 25,000 RMB · 6 documents (passport · senior high school diploma · transcripts · language · CSCA · medical form 6 months) · online application system · accommodation separate · migrants: foreign nationality 4 years + 2 years abroad)",
         ko_note="<b>2027-06-30 마감</b>·2027년 가을학기 · 중문 수업 32개·<b>영문 수업 7개</b> · 만 18~30세 · 중문 HSK 4급 180 / MBBS TOEFL iBT 70·IELTS 6.0 · <b>CSCA 전원(2027 학부 전공 목록)</b> · 신청비 <b>600위안(불환)</b> · 영문 수업 학비 <b>23,000~50,000위안/년</b>·중문 약학 25,000위안",
         zh_note="<b>2027-06-30 截止</b>·2027 年秋季学期 · 中文授课 32 个·<b>英文授课 7 个</b> · 18~30 周岁 · 中文 HSK 4 级 180 / MBBS TOEFL iBT 70·IELTS 6.0 · <b>CSCA 全交（2027 本科专业目录）</b> · 报名费 <b>600 元（不退）</b> · 英文授课学费 <b>23,000~50,000 元/年</b>·中文药学 25,000 元",
         en_note="<b>Closes 30 June 2027</b> · autumn 2027 · 32 Chinese-taught and <b>7 English-taught</b> majors · aged 18–30 · Chinese HSK Level 4 at 180 / MBBS TOEFL iBT 70 · IELTS 6.0 · <b>CSCA for all (2027 undergraduate major catalogue)</b> · application fee <b>600 RMB (non-refundable)</b> · English-taught tuition <b>23,000–50,000 RMB a year</b> · Chinese-taught pharmacy 25,000 RMB"),
    dict(slug="sustech-undergrad-2027", cafe=264, order=264, date="2027-02-28",
         date_ko="2027. 02. 하순", date_zh="2027. 02. 下旬", date_en="2027. 02. late",
         ko_rot="남방과기대 2027 국제학생 학부", zh_rot="南方科技大学 2027 国际学生本科", en_rot="Southern University of Science and Technology 2027 undergraduate",
         ko_date="2027년 2월 하순", zh_date="2027年2月下旬", en_date="late February 2027",
         ko="남방과기대학교 2027 가을학기 국제학생 학부(3차 접수 — 1차 2026-11 하순·2차 2027-02 하순·3차 2027-04 중순(원문에 날짜 미표기)·영어 수업 34개 전공·중국어 성적 불요·입학 후 2~3학년에 전공 선택·외국 국적 고졸(예정 포함)·IELTS 6.0·TOEFL 75·Duolingo 95(최근 2년·영미호주뉴질랜드 국적 면제)·CSCA 수학·물리 영어卷·접수일 기준 1년 이내·다른 시험 대체 불가·온라인 시험(표준화 점수로 면제 신청 가능)·온라인 면접·면제자는 장학금 대상 제외·학비 30,000·기숙 7,200·보험 800위안/년·총장장학금 68,000·등록금 감면 30,000위안/년·서류(여권·고졸증·성적표·영문 자기소개서 500단어·추천서 2통·표준화 점수(선택)·6개월 이상 공백 시 이력서))",
         zh="南方科技大学 2027 年秋季学期国际学生本科（三批次 — 第 1 批 2026-11 下旬·第 2 批 2027-02 下旬·第 3 批 2027-04 中旬（原文只写「下旬·中旬」）·英文授课 34 个专业·不要求中文成绩·入学后 2~3 年级选专业·外籍高中毕业（含预毕业）·IELTS 6.0·TOEFL 75·Duolingo 95（最近 2 年·英美澳新国籍免）·CSCA 数学·物理 英文卷·申请日基准 1 年内·不能替代·在线考试（标准化成绩可申请免考）·在线面试·免考者无奖学金资格·学费 30,000·宿舍 7,200·保险 800 元/年·校长奖学金 68,000·学费减免 30,000 元/年·材料（护照·高中毕业证·成绩单·英文个人陈述 500 词·推荐信 2 封·标准化成绩（选）·6 个月以上空白期简历））",
         en="Southern University of Science and Technology 2027 autumn international undergraduate (three rounds — round 1 late Nov 2026 · round 2 late Feb 2027 · round 3 mid-Apr 2027 (the guide gives only 'late' and 'mid') · 34 English-taught majors · no Chinese score · major chosen in years 2–3 · foreign national senior high school graduate (including final-year) · IELTS 6.0 · TOEFL 75 · Duolingo 95 (within 2 years · waived for UK, US, Australian and New Zealand nationals) · CSCA Mathematics and Physics in English · within 1 year of application · cannot be replaced · online exam (exemption with standardised scores) · online interview · exempted applicants ineligible for scholarships · tuition 30,000 · dormitory 7,200 · insurance 800 RMB a year · President's Scholarship 68,000 · tuition reduction 30,000 RMB a year · documents (passport · senior high school diploma · transcripts · 500-word English personal statement · two recommendation letters · standardised scores (optional) · CV if a gap of 6 months or more))",
         ko_note="<b>2차 2027-02 하순 마감</b>·3차 2027-04 중순(원문 날짜 미표기) · <b>영어 수업 34개 전공</b>·중국어 성적 불요 · IELTS 6.0·TOEFL 75·Duolingo 95 · <b>CSCA 수학·물리(영어卷)</b> · 학비 <b>30,000위안/년</b>·기숙 7,200·보험 800 · 총장장학금 68,000·등록금 감면 30,000위안/년(온라인 시험·면접 통과 필요)",
         zh_note="<b>第 2 批 2027-02 下旬 截止</b>·第 3 批 2027-04 中旬（原文未写具体日） · <b>英文授课 34 个专业</b>·不要求中文成绩 · IELTS 6.0·TOEFL 75·Duolingo 95 · <b>CSCA 数学·物理（英文卷）</b> · 学费 <b>30,000 元/年</b>·宿舍 7,200·保险 800 · 校长奖学金 68,000·学费减免 30,000 元/年（须在线考试·面试）",
         en_note="<b>Round 2 closes late Feb 2027</b> · round 3 mid-Apr 2027 (no exact dates in the guide) · <b>34 English-taught majors</b> · no Chinese score · IELTS 6.0 · TOEFL 75 · Duolingo 95 · <b>CSCA Mathematics and Physics (English)</b> · tuition <b>30,000 RMB a year</b> · dormitory 7,200 · insurance 800 · President's Scholarship 68,000 · tuition reduction 30,000 RMB a year (online exam and interview required)"),
    dict(slug="cpu-csc-2027", cafe=266, order=266, date="2027-02-28",
         ko_rot="중국약과대 2027 CSC 고수평", zh_rot="中国药科大学 2027 CSC 高水平", en_rot="China Pharmaceutical University 2027 CSC High-Level",
         ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
         ko="중국약과대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10316·2027-02-28 마감·3월 초심·면접·2027-03-15까지 CSC 시스템 제출·2027년 9월 입학·석 35세·박 40세 이하·중문 HSK 4급·영문 TOEFL 90 또는 IELTS 6.5·분야 6개(약학·중약학·생물학·생물의공학·화학·공공관리)·전액 장학금(금액 미기재·CSC 표준 학비·기숙 면제·생활비 석 3,000·박 3,500위안·보험 800위안/년)·서류 11종(여권(2027-09 이후)·공증 최고 학력·성적표·어학·학습·연구 계획 1,000자·추천서 2통·체격검사 6개월·무범죄 6개월·지도교수 예비 수락서·논문·재중 거주자 증명(선택))·면접 불참 포기·허위 서류 합격 취소)",
         zh="中国药科大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10316·2027-02-28 截止·3 月初审·面试·2027-03-15 前 CSC 系统提交·2027 年 9 月入学·硕士 35·博士 40 周岁以下·中文 HSK 4 级·英文 TOEFL 90 或 IELTS 6.5·领域 6 个（药学·中药学·生物学·生物医学工程·化学·公共管理）·全额奖学金（未列金额·CSC 标准 学费·住宿免除·生活费 硕 3,000·博 3,500 元/月·保险 800 元/年）·材料 11 项（护照（2027-09 后）·公证最高学历·成绩单·语言·学习研究计划 1,000 字·推荐信 2 封·体检 6 个月·无犯罪 6 个月·导师预接收书·论文·在华居住者证明（选））·缺席面试视为放弃·虚假材料取消资格）",
         en="China Pharmaceutical University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10316 · closes 28 Feb 2027 · March review and interview · CSC system by 15 Mar 2027 · entry Sept 2027 · master's under 35, PhD under 40 · Chinese HSK Level 4 · English TOEFL 90 or IELTS 6.5 · six fields (pharmacy · Chinese materia medica · biology · biomedical engineering · chemistry · public administration) · full scholarship (no amount printed · CSC standard: tuition and accommodation waived · stipend master's 3,000, PhD 3,500 RMB a month · insurance 800 RMB a year) · 11 documents (passport (beyond Sept 2027) · notarised highest diploma · transcripts · language · study and research plan 1,000 characters · two recommendation letters · medical form 6 months · non-criminal record 6 months · supervisor pre-acceptance letter · papers · residents in China certificate (optional)) · missing the interview means withdrawing · false documents cancel admission)",
         ko_note="<b>2027-02-28 마감</b>·3월 면접·<b>3-15 CSC 시스템</b>·2027년 9월 입학 · <b>B류·기관코드 10316</b>·석 35·박 40세 이하 · 중문 HSK 4급·영문 TOEFL 90·IELTS 6.5 · 분야 6개(약학·중약학·생물·생물의공학·화학·공공관리) · 전액 장학금(금액 미기재 — CSC 표준 월 석 3,000·박 3,500위안) · 서류 11종·면접 불참 시 포기",
         zh_note="<b>2027-02-28 截止</b>·3 月面试·<b>3-15 CSC 系统</b>·2027 年 9 月入学 · <b>B 类·机构代码 10316</b>·硕士 35·博士 40 周岁以下 · 中文 HSK 4 级·英文 TOEFL 90·IELTS 6.5 · 领域 6 个（药学·中药学·生物·生物医学工程·化学·公共管理） · 全额奖学金（未列金额 — CSC 标准 月 硕 3,000·博 3,500 元） · 材料 11 项·缺席面试视为放弃",
         en_note="<b>Closes 28 Feb 2027</b> · March interview · <b>CSC system by 15 Mar</b> · entry Sept 2027 · <b>Type B · agency code 10316</b> · master's under 35, PhD under 40 · Chinese HSK Level 4 · English TOEFL 90 · IELTS 6.5 · six fields (pharmacy · Chinese materia medica · biology · biomedical engineering · chemistry · public administration) · full scholarship (no amount printed — CSC standard 3,000 master's / 3,500 PhD RMB a month) · 11 documents · missing the interview means withdrawing"),
    dict(slug="ustb-csc-2027", cafe=267, order=267, date="2027-03-10",
         ko_rot="북경과기대 2027 CSC 고수평", zh_rot="北京科技大学 2027 CSC 高水平", en_rot="USTB 2027 CSC High-Level",
         ko_date="2027년 3월 10일", zh_date="2027年3月10日", en_date="10 March 2027",
         ko="북경과기대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10008·2026-11-01~2027-03-10 접수·정원 차면 조기 마감·석 2~3년·박 4년·중국어 보충 1년·석·박 모든 전공·영문 수업 석 9개(야금공학·안전과학과공학·환경과학과공학·정보통신공학·기업관리·관리과학과공학·국제무역학·공공관리학(교육정책과관리)·사회학)·박사 전공 모두 영문 가능·석 35·박 40세 이하·중문 HSK 5급(4급이면 1년 보충)·영문 IELTS 6.0 또는 TOEFL 80(영어 공용어 국가 면제)·학비·교내 기숙·생활비(석 3,000·박 3,500위안)·종합의료보험·CSC 시스템+학교 온라인 접수 시스템 각각 신청·등록비 납부(불환)·서류 12종(학습계획 1,000자·박사 지도교수 서명·추천서 2통·체검 6개월·무범죄 3개월·지도교수 수락서)·정원 차면 조기 마감)",
         zh="北京科技大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10008·2026-11-01~2027-03-10 申请·招满即提前截止·硕士 2~3 年·博士 4 年·中文补习 1 年·硕博所有专业·英文授课硕士 9 个（冶金工程·安全科学与工程·环境科学与工程·信息与通信工程·企业管理·管理科学与工程·国际贸易学·公共管理（教育政策与管理）·社会学）·博士全专业可英文·硕士 35·博士 40 周岁以下·中文 HSK 5 级（4 级须补 1 年）·英文 IELTS 6.0 或 TOEFL 80（英语官方语言国家免）·学费·校内宿舍·生活费（硕 3,000·博 3,500 元/月）·综合医疗保险·CSC 系统+学校在线系统分别申请·报名费不退·材料 12 项（学习计划 1,000 字·博士导师签名·推荐信 2 封·体检 6 个月·无犯罪 3 个月·导师接收书）·招满即提前截止）",
         en="University of Science and Technology Beijing 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10008 · apply 1 Nov 2026 – 10 Mar 2027 · may close early when full · master's 2–3 years · PhD 4 years · one year Chinese preparation · all master's and PhD majors · 9 English-taught master's (metallurgical engineering · safety science and engineering · environmental science and engineering · information and communication engineering · business management · management science and engineering · international trade · public administration (education policy and management) · sociology) · all PhD majors in English · master's under 35, PhD under 40 · Chinese HSK Level 5 (Level 4: one year of Chinese) · English IELTS 6.0 or TOEFL 80 (exempt for English-speaking countries) · tuition · on-campus dormitory · stipend (master's 3,000, PhD 3,500 RMB a month) · comprehensive medical insurance · submit in both the CSC system and the USTB online system · registration fee non-refundable · 12 documents (study plan 1,000 characters · supervisor signature for PhD · two recommendation letters · medical form 6 months · non-criminal record 3 months · supervisor acceptance letter) · may close early when full)",
         ko_note="<b>2027-03-10 마감</b>(2026-11-01 접수·정원 차면 조기 마감) · <b>B류·기관코드 10008</b>·석 2~3년·박 4년·중국어 보충 1년 · 석·박 모든 전공·영문 수업 석 9개·박사 전공 모두 영문 · 석 35·박 40세 이하 · 중문 <b>HSK 5급(4급은 1년 보충)</b>·영문 IELTS 6.0·TOEFL 80 · 학비·기숙·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 · 서류 12종·지도교수 수락서·등록비 불환",
         zh_note="<b>2027-03-10 截止</b>（2026-11-01 申请·招满即提前截止） · <b>B 类·机构代码 10008</b>·硕士 2~3 年·博士 4 年·中文补习 1 年 · 硕博所有专业·英文授课硕士 9 个·博士全专业可英文 · 硕士 35·博士 40 周岁以下 · 中文 <b>HSK 5 级（4 级补 1 年）</b>·英文 IELTS 6.0·TOEFL 80 · 学费·宿舍·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 · 材料 12 项·导师接收书·报名费不退",
         en_note="<b>Closes 10 Mar 2027</b> (from 1 Nov 2026 · may close early when full) · <b>Type B · agency code 10008</b> · master's 2–3 years, PhD 4 years, one year Chinese preparation · all master's and PhD majors · 9 English-taught master's · all PhD majors in English · master's under 35, PhD under 40 · Chinese <b>HSK Level 5 (Level 4: one year)</b> · English IELTS 6.0 · TOEFL 80 · tuition, dormitory, stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance · 12 documents · supervisor acceptance letter · fee non-refundable"),
    dict(slug="bjtu-csc-2027", cafe=268, order=268, date="2027-02-28",
         ko_rot="북경교통대 2027 CSC 고수평", zh_rot="北京交通大学 2027 CSC 高水平", en_rot="BJTU 2027 CSC High-Level",
         ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
         ko="북경교통대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10004·2026-11-01~2027-02-28 접수·석 2~3년·박 4년·석·박 모든 전공·영문 수업 석사 12개·박사 7개(석: 컴퓨터과학과기술·물류공학과관리·공상관리·교통운수(공학)·토목공학·도로와 철도공학·전기공학·영어 필역·외국언어문학·소프트웨어공학·도농규획학·시스템과학 / 박: 공상관리·기업관리·교통운수규획과관리·토목공학·도로와 철도공학·교통에너지와 환경공학·시스템과학)·석 35·박 40세 이하·중문 HSK 5급 또는 HSK 3.0 4급 180(최근 2년)·영문 IELTS 6.0 또는 TOEFL 4.0(최근 2년)·해당 언어 수업 학위 면제·학비·실험·기본 실습비 면제·교내 기숙·종합의료보험·생활비 석 3,000·박 3,500위안·매년 평가·CSC 시스템+학교 온라인 서비스 시스템 각각 신청·지원비 불환·서류 11종(학습·연구 계획 석 2,000·박 3,000자·추천서 2통·지도교수 수락서 박사 필수·체검 6개월·무범죄 6개월))",
         zh="北京交通大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10004·2026-11-01~2027-02-28 申请·硕士 2~3 年·博士 4 年·硕博所有专业·英文授课硕士 12 个·博士 7 个（硕士：计算机科学与技术·物流工程与管理·工商管理·交通运输（工程）·土木工程·道路与铁道工程·电气工程·英语笔译·外国语言文学·软件工程·城乡规划学·系统科学 / 博士：工商管理·企业管理·交通运输规划与管理·土木工程·道路与铁道工程·交通能源与环境工程·系统科学）·硕士 35·博士 40 周岁以下·中文 HSK 5 级或 HSK 3.0 4 级 180（近 2 年）·英文 IELTS 6.0 或 TOEFL 4.0（近 2 年）·相应语言授课学位免·学费·实验费·基本实习费免除·校内宿舍·综合医疗保险·生活费 硕 3,000·博 3,500 元/月·每年评审·CSC 系统+学校在线服务系统分别申请·报名费不退·材料 11 项（学习研究计划 硕 2,000·博 3,000 字·推荐信 2 封·导师接收书博士必交·体检 6 个月·无犯罪 6 个月））",
         en="Beijing Jiaotong University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10004 · apply 1 Nov 2026 – 28 Feb 2027 · master's 2–3 years · PhD 4 years · all master's and PhD majors · 12 English-taught master's · 7 PhD (master's: computer science and technology · logistics engineering and management · business administration · transportation (engineering) · civil engineering · road and railway engineering · electrical engineering · English translation · foreign languages and literatures · software engineering · urban and rural planning · systems science / PhD: business administration · enterprise management · transportation planning and management · civil engineering · road and railway engineering · transport energy and environmental engineering · systems science) · master's under 35, PhD under 40 · Chinese HSK Level 5 or HSK 3.0 Level 4 at 180 (2 years) · English IELTS 6.0 or TOEFL 4.0 (2 years) · exempt with a degree in that language · tuition, laboratory and basic practice fees waived · on-campus dormitory · comprehensive medical insurance · stipend 3,000 master's / 3,500 PhD RMB a month · annual review · submit in both the CSC system and the BJTU online service system · application fee non-refundable · 11 documents (study and research plan master's 2,000, PhD 3,000 characters · two recommendation letters · supervisor acceptance letter required for PhD · medical form 6 months · non-criminal record 6 months))",
         ko_note="<b>2027-02-28 마감</b>(2026-11-01 접수) · <b>B류·기관코드 10004</b>·석 2~3년·박 4년 · 석·박 모든 전공·영문 수업 석 12개·박 7개 · 석 35·박 40세 이하 · 중문 <b>HSK 5급 또는 HSK 3.0 4급 180</b>·영문 IELTS 6.0·TOEFL 4.0(2년 내) · 학비·기숙·보험·생활비 <b>석 3,000·박 3,500위안/월</b>·매년 평가 · 서류 11종·지도교수 수락서 <b>박사 필수</b>·지원비 불환",
         zh_note="<b>2027-02-28 截止</b>（2026-11-01 申请） · <b>B 类·机构代码 10004</b>·硕士 2~3 年·博士 4 年 · 硕博所有专业·英文授课硕士 12 个·博士 7 个 · 硕士 35·博士 40 周岁以下 · 中文 <b>HSK 5 级或 HSK 3.0 4 级 180</b>·英文 IELTS 6.0·TOEFL 4.0（2 年内） · 学费·宿舍·保险·生活费 <b>硕 3,000·博 3,500 元/月</b>·每年评审 · 材料 11 项·导师接收书 <b>博士必交</b>·报名费不退",
         en_note="<b>Closes 28 Feb 2027</b> (from 1 Nov 2026) · <b>Type B · agency code 10004</b> · master's 2–3 years, PhD 4 years · all master's and PhD majors · 12 English-taught master's · 7 PhD · master's under 35, PhD under 40 · Chinese <b>HSK Level 5 or HSK 3.0 Level 4 at 180</b> · English IELTS 6.0 · TOEFL 4.0 (within 2 years) · tuition, dormitory, insurance, stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · annual review · 11 documents · supervisor letter <b>required for PhD</b> · fee non-refundable"),
    dict(slug="muc-csc-2027", cafe=269, order=269, date="2027-01-31",
         ko_rot="중앙민족대 2027 CSC 고수평", zh_rot="中央民族大学 2027 CSC 高水平", en_rot="Minzu University of China 2027 CSC High-Level",
         ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
         ko="중앙민족대학교 2027 중국정부장학금 고수평 연구생(B류·기관번호 10052·공고일~2027-01-31 마감·석 2~3년·박 4년·중문 중심 일부 석사 영문·영문 수업 석사 10개(인류학·민족학·종교학·중국사·언어학 및 응용언어학·전파학·국제비즈니스·경영학(MBA)·중국어문학·교육학·지역학·모두 2년)·석 35·박 40세 이하·중문 HSK 4급·영문 TOEFL 80 또는 IELTS 6.0(영어 모국어 면제)·학비 면제·무료 기숙 또는 숙소 보조금·생활비 석 3,000·박 3,500위안·종합의료보험 800위안/년·CSC 시스템+학교 국제학생 서비스 플랫폼 각각 신청·신청비 600위안 불환·서류 11종(개인 진술서 석 1,000·박 1,500자·추천서 2통(2026-09-01 이후·서명·전화·이메일)·여권 2028-03-01 이후·체검 6개월·무범죄 6개월·지도교수 동의 수락서 박사 필수))",
         zh="中央民族大学 2027 年中国政府奖学金高水平研究生（B 类·机构编号 10052·公告日~2027-01-31 申请·硕士 2~3 年·博士 4 年·中文为主 部分硕士英文·英文授课硕士 10 个（人类学·民族学·宗教学·中国史·语言学及应用语言学·传播学·国际商务·工商管理（MBA）·中国语言文学·教育学·区域学·均 2 年）·硕士 35·博士 40 周岁以下·中文 HSK 4 级·英文 TOEFL 80 或 IELTS 6.0（英语母语免）·学费免除·免费宿舍或住宿补助·生活费 硕 3,000·博 3,500 元/月·综合医疗保险 800 元/年·CSC 系统+学校国际学生服务平台分别申请·报名费 600 元不退·材料 11 项（个人陈述 硕 1,000·博 1,500 字·推荐信 2 封（2026-09-01 以后·签名·电话·邮箱）·护照 2028-03-01 以后·体检 6 个月·无犯罪 6 个月·导师同意接收书博士必交））",
         en="Minzu University of China 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency number 10052 · apply from announcement to 31 Jan 2027 · master's 2–3 years · PhD 4 years · mainly Chinese, some master's in English · 10 English-taught master's (anthropology and ethnology · religious studies · Chinese history · linguistics and applied linguistics · communication studies · international business · business administration (MBA) · Chinese language and literature · education studies · area studies · all 2 years) · master's under 35, PhD under 40 · Chinese HSK Level 4 · English TOEFL 80 or IELTS 6.0 (native English speakers exempt) · tuition waived · free dormitory or accommodation subsidy · stipend 3,000 master's / 3,500 PhD RMB a month · comprehensive medical insurance 800 RMB a year · submit in both the CSC system and the MUC international student service platform · 600 RMB application fee, non-refundable · 11 documents (personal statement master's 1,000, PhD 1,500 characters · two recommendation letters (after 1 Sept 2026 · signature · phone · email) · passport beyond 1 Mar 2028 · medical form 6 months · non-criminal record 6 months · supervisor consent letter required for PhD))",
         ko_note="<b>2027-01-31 마감</b>·<b>B류·기관번호 10052</b>·석 2~3년·박 4년 · 영문 수업 석사 10개(2년)·중문 중심 · 석 35·박 40세 이하 · 중문 HSK 4급·영문 TOEFL 80·IELTS 6.0 · 학비 면제·무료 기숙 또는 보조금·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 800위안/년 · 신청비 <b>600위안(불환)</b>·서류 11종·<b>박사 지도교수 동의 수락서 필수</b>",
         zh_note="<b>2027-01-31 截止</b>·<b>B 类·机构编号 10052</b>·硕士 2~3 年·博士 4 年 · 英文授课硕士 10 个（2 年）·中文为主 · 硕士 35·博士 40 周岁以下 · 中文 HSK 4 级·英文 TOEFL 80·IELTS 6.0 · 学费免除·免费宿舍或补助·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 800 元/年 · 报名费 <b>600 元（不退）</b>·材料 11 项·<b>博士导师同意接收书必交</b>",
         en_note="<b>Closes 31 Jan 2027</b> · <b>Type B · agency number 10052</b> · master's 2–3 years, PhD 4 years · 10 English-taught master's (2 years) · mainly Chinese · master's under 35, PhD under 40 · Chinese HSK Level 4 · English TOEFL 80 · IELTS 6.0 · tuition waived · free dormitory or subsidy · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance 800 RMB a year · application fee <b>600 RMB (non-refundable)</b> · 11 documents · <b>supervisor consent letter required for PhD</b>"),
]

SHORT = {
    'hrbust-advanced-2027': ('하얼빈이공대 전문 연수', '哈尔滨理工大学 专业进修', 'Harbin Univ. of Science and Technology professional advanced study'),
    'jlu-undergrad-2027': ('지린대 2027 학부', '吉林大学 2027 本科', 'Jilin University 2027 undergraduate'),
    'sustech-undergrad-2027': ('남방과기대 2027 학부', '南方科技大学 2027 本科', 'SUSTech 2027 bachelor\'s'),
    'cpu-csc-2027': ('중국약과대 CSC 고수평', '中国药科大学 CSC 高水平', 'China Pharmaceutical University CSC High-Level'),
    'ustb-csc-2027': ('북경과기대 CSC 고수평', '北京科技大学 CSC 高水平', 'USTB CSC High-Level'),
    'bjtu-csc-2027': ('북경교통대 CSC 고수평', '北京交通大学 CSC 高水平', 'BJTU CSC High-Level'),
    'muc-csc-2027': ('중앙민족대 CSC 고수평', '中央民族大学 CSC 高水平', 'Minzu University CSC High-Level'),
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
        d['version'] = '2026-12-30h'
        d['updated'] = '2026-12-30 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
