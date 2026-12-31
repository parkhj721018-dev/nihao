# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-31 21:00 동기화분 (석·박사 1편)

- 广州中医药大学 2027 年国际学生硕士·博士 — 카페 V6Iw/305 (grad, 2027-05-15)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일)와 지원 URL 은 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


def _l(items):
    return ["list", items]


# ────────────────────────────────────────────────────────────── 广州中医药大学 2027 硕士·博士
GZUCM_GRAD = {
    "slug": "gzucm-grad-2027",
    "cat": "grad",
    "order": 249,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/305",
    "checked": "2026. 12. 31",
    "title_zh": "广州中医药大学 2027 年国际学生硕士·博士招生简章 — 5 月 15 日截止，HSK 5 级 180，学费 3.2 万·3.8 万元/年，双一流",
    "title_en": "Guangzhou University of Chinese Medicine 2027 master's and PhD admissions for international students — closes 15 May, HSK Level 5 at 180, tuition 32,000 and 38,000 RMB a year, Double First-Class",
    "crumb_zh": "广州中医药大学 2027 硕士·博士",
    "crumb_en": "Guangzhou University of Chinese Medicine — 2027 Master's and PhD",
    "eyebrow_zh": "广州 · 广州中医药大学 · 国家双一流（中医学）· 广东省人民政府·教育部·国家中医药管理局共建 · 1924 年广东中医药专门学校 / 2027 国际学生硕士·博士（2027 年 9 月入学）· 全日制·非全日制（兼读制）/ 2027-05-15 截止 · 网上报名 → 材料审核 → 面试 → 录取 / 硕士 52 个专业（27 个学院·医院）· 博士 25 个专业（8 个学院） / 学费 硕士 32,000 · 博士 38,000 元/年 · 报名费 800 元 · 宿舍 7,500~16,000 元/年 · 保险 800 元/年 / HSK 5 级 180 · 材料 13 项（推荐信 2 封 · 研究计划 1,000 字 · 经济证明 3 万元） / 双一流学科 1 个 · ESI 前 1% 7 个·前 1‰ 1 个 · 附属医院 4 所 · 在校生 21,214 人",
    "eyebrow_en": "GUANGZHOU · GUANGZHOU UNIVERSITY OF CHINESE MEDICINE · NATIONAL DOUBLE FIRST-CLASS (CHINESE MEDICINE) · CO-BUILT BY GUANGDONG PROVINCE, THE MINISTRY OF EDUCATION AND THE NATIONAL ADMINISTRATION OF TRADITIONAL CHINESE MEDICINE · GUANGDONG SPECIALIST SCHOOL OF CHINESE MEDICINE 1924 / 2027 INTERNATIONAL MASTER'S AND PHD (SEPTEMBER 2027 ENTRY) · FULL-TIME AND PART-TIME / CLOSES 15 MAY 2027 · APPLY ONLINE → DOCUMENT REVIEW → INTERVIEW → ADMISSION / MASTER'S 52 MAJORS (27 SCHOOLS AND HOSPITALS) · PHD 25 MAJORS (8 SCHOOLS) / TUITION MASTER'S 32,000 · PHD 38,000 RMB A YEAR · 800 RMB REGISTRATION FEE · DORMITORY 7,500–16,000 RMB A YEAR · INSURANCE 800 RMB A YEAR / HSK LEVEL 5 AT 180 · 13 DOCUMENTS (TWO RECOMMENDATION LETTERS · RESEARCH PLAN 1,000 CHARACTERS · FINANCIAL PROOF 30,000 RMB) / 1 DOUBLE FIRST-CLASS DISCIPLINE · 7 ESI TOP 1% AND 1 TOP 1‰ FIELDS · 4 AFFILIATED HOSPITALS · 21,214 STUDENTS",
    "h1_zh": "广州中医药大学 2027 年国际学生硕士·博士招生简章",
    "h1_en": "Guangzhou University of Chinese Medicine: 2027 Master's and PhD Admissions for International Students",
    "sub_zh": "广州 · 国家双一流（中医学）· 2027-05-15 截止 · 2027 年 9 月入学 · 硕士 52 个专业·博士 25 个专业 · 学费 硕士 32,000·博士 38,000 元/年 · 报名费 800 元 · HSK 5 级 180 · 材料 13 项",
    "sub_en": "Guangzhou · national Double First-Class (Chinese medicine) · closes 15 May 2027 · September 2027 entry · master's 52 majors, PhD 25 majors · tuition 32,000 (master's) and 38,000 (PhD) RMB a year · 800 RMB registration fee · HSK Level 5 at 180 · 13 documents",
    "desc_zh": "广州中医药大学 2027 年 9 月入学国际学生硕士·博士招生简章：2027 年 5 月 15 日截止，全日制与非全日制（兼读制）均招。硕士 52 个专业（27 个学院·医院）、博士 25 个专业（8 个学院）。学费硕士 32,000 元、博士 38,000 元/年，报名费 800 元，宿舍 7,500~16,000 元/年，保险 800 元/年。中文授课 HSK 5 级 180，母语为中文或前置学历中文授课可免。材料 13 项，中国政府奖学金 A 类（国别）·广东省政府来粤留学生新生奖学金（硕士 20,000·博士 30,000 元）。",
    "desc_en": "Guangzhou University of Chinese Medicine's 2027 international master's and PhD admissions for September 2027 entry: applications close on 15 May 2027, full-time and part-time. Master's 52 majors (27 schools and hospitals), PhD 25 majors (8 schools). Tuition is 32,000 RMB a year for master's and 38,000 for PhD; 800 RMB registration fee; dormitory 7,500–16,000 RMB a year; insurance 800 RMB a year. Chinese-taught: HSK Level 5 at 180, waived for native speakers or those taught in Chinese. 13 documents; Chinese Government Scholarship Type A (bilateral) and the Guangdong provincial scholarship for new international students (20,000 RMB master's, 30,000 PhD).",
    "lead_zh": "**广州中医药大学（Guangzhou University of Chinese Medicine, GZUCM）2027 年国际学生硕士·博士** 2027 年 9 月入学，**全日制与非全日制（兼读制）** 都招，**申请截止 2027 年 5 月 15 日**。学校是**国家「双一流」建设高校（中医学）**，由广东省人民政府·教育部·国家中医药管理局共建。2027 年招 **硕士 52 个专业（27 个学院·医院）、博士 25 个专业（8 个学院）**。**学费硕士 32,000 元/年、博士 38,000 元/年**，报名费 **800 元**（开学注册当日缴纳），宿舍（三元里校区）7,500~16,000 元/年，国际学生保险 800 元/年。**中文授课 HSK 5 级 180 分以上**，母语为中文或前置学历中文授课的，可提交证明申请免考。申请材料 **13 项**，含推荐信 2 封、来华学习研究计划 1,000 字以上、银行存款约 3 万元以上的经济证明。",
    "lead_en": "**Guangzhou University of Chinese Medicine (GZUCM) opens its 2027 international master's and PhD admissions** for September 2027 entry, **full-time and part-time**, **closing 15 May 2027**. The university is a **national Double First-Class institution (Chinese medicine)**, co-built by the Guangdong Provincial Government, the Ministry of Education and the National Administration of Traditional Chinese Medicine. The 2027 intake offers **52 master's majors (27 schools and hospitals) and 25 PhD majors (8 schools)**. **Tuition is 32,000 RMB a year for master's and 38,000 for PhD**, with an **800 RMB registration fee** paid on registration day, a dormitory (Sanyuanli campus) at 7,500–16,000 RMB a year and international student insurance at 800 RMB a year. **Chinese-taught applicants need HSK Level 5 at 180 or above**; native speakers or those taught in Chinese may apply for exemption with proof. The application needs **13 documents**, including two recommendation letters, a study and research plan of 1,000+ characters and proof of a bank deposit of about 30,000 RMB.",
    "tags_zh": [
        "2027 年 9 月入学 · 全日制硕士·博士（3 年）· 非全日制硕士 3 年·博士 4 年 · 2027-05-15 截止",
        "硕士 52 个专业（27 个学院·医院）· 博士 25 个专业（8 个学院）· 网上报名「广州中医药大学境外招生报名系统」",
        "学费 硕士 32,000 元/年 · 博士 38,000 元/年 · 报名费 800 元（开学注册当日）· 宿舍（三元里校区）7,500~16,000 元/年 · 保险 800 元/年（强制）",
        "HSK 5 级 180 分以上 · 母语为中文或前置学历中文授课者可提交证明申请免考 · 中医学意向与生物医学·中医药学基础 · 临床类专业须相同或相近医学专业",
        "材料 13 项 — 护照（2027-10-31 之后有效）· 最高学历学位证明及认证报告 · 成绩单 · HSK 5 级 · 推荐信 2 封 · 来华学习研究计划 1,000 字 · 体检表及验血结果 6 个月 · 无犯罪记录证明 6 个月 · 经济证明约 3 万元 · 奖学金申请表 · 辅助证明 · 诚信承诺书 · 证明照",
        "奖学金 中国政府奖学金 A 类（国别双边）· 广东省政府来粤留学生新生奖学金（硕士 20,000 元·博士 30,000 元）",
        "1924 年广东中医药专门学校 · 1956 年广州中医学院（新中国首批 4 所高等中医药本科院校之一）· 1995 年现名 · 国家双一流（中医学）· ESI 前 1% 7 个·前 1‰ 1 个",
        "校园 大学城校区（番禺区）·三元里校区（白云区）· 1,205 亩 · 全日制研究生 7,783 人 · 博导 616 人·硕导 2,167 人 · 附属医院 4 所 · 在校生 21,214 人",
    ],
    "tags_en": [
        "September 2027 entry · full-time master's and PhD (three years) · part-time master's three years, PhD four years · closes 15 May 2027",
        "Master's 52 majors (27 schools and hospitals) · PhD 25 majors (8 schools) · apply online through the GZUCM overseas admissions system",
        "Tuition master's 32,000 RMB a year · PhD 38,000 RMB a year · 800 RMB registration fee (on registration day) · dormitory (Sanyuanli campus) 7,500–16,000 RMB a year · insurance 800 RMB a year (mandatory)",
        "HSK Level 5 at 180 or above · native Chinese speakers or those taught in Chinese may apply for exemption with proof · commitment to Chinese medicine with a background in biomedicine or Chinese medicine · clinical programmes require the same or a closely related medical degree",
        "13 documents — passport (valid beyond 2027-10-31) · highest diploma and degree with verification report · transcripts · HSK Level 5 · two recommendation letters · study and research plan in China (1,000 characters) · medical form and blood test (six months) · police record (six months) · financial proof of about 30,000 RMB · scholarship application form · supporting proof · integrity undertaking · photograph",
        "Scholarships: Chinese Government Scholarship Type A (bilateral) · Guangdong Provincial Government Scholarship for new international students (20,000 RMB master's, 30,000 PhD)",
        "Guangdong Specialist School of Chinese Medicine 1924 · Guangzhou College of Chinese Medicine 1956 (one of the first four higher TCM undergraduate institutions in New China) · present name 1995 · national Double First-Class (Chinese medicine) · 7 ESI top 1% and 1 top 1‰ fields",
        "Campuses: University Town (Panyu) and Sanyuanli (Baiyun) · 1,205 mu · 7,783 full-time graduate students · 616 doctoral supervisors, 2,167 master's supervisors · 4 affiliated hospitals · 21,214 students",
    ],
    "facts_zh": [
        ["学校", "**广州中医药大学（Guangzhou University of Chinese Medicine, GZUCM）** · 广州 · 1924 年**广东中医药专门学校** → 1936 年广东中医药专科学校 → 1952 年广东中医进修学校 → 1956 年**广州中医学院**（**新中国首批 4 所高等中医药本科院校之一**）→ 1995 年现名 · **国家「双一流」建设高校（中医学）** · 广东省高水平大学重点建设高校 · 广东省人民政府·教育部·国家中医药管理局共建 · 校区：大学城校区（番禺区）·三元里校区（白云区），两校区面积 1,205 亩 · 中医学为国家双一流建设学科、国家一级重点学科 · **ESI 全球前 1% 学科 7 个**（临床医学·药理学与毒理学·化学·生物学与生物化学·农业科学·分子生物学与遗传学·神经科学与行为学），**药理学与毒理学前 1‰**"],
        ["项目", "**2027 年国际学生硕士·博士** · 2027 年 9 月入学 · **全日制**（硕士·博士 3 年）与**非全日制（兼读制）**（硕士 3 年·博士 4 年，博士学费按 3 年计）· 硕士 **52 个专业**（27 个学院·临床医学院·附属医院）· 博士 **25 个专业**（8 个学院）· 专业目录依《广州中医药大学 2027 年面向港澳台地区招收硕士、博士研究生专业目录》"],
        ["时间", "**网上报名截止 2027 年 5 月 15 日** · 入学 **2027 年 9 月**"],
        ["申请资格", "**非中国国籍** · 有效外国护照 · 身心健康，符合中国留学签证·居留许可的健康检查标准 · 对华友好、品行端正、遵纪守法，无违反校规·治安处罚·犯罪记录 · **硕士**：学士学位或同等学力 · **博士**：硕士学位或同等学力 · 有志于中医药事业，并有生物医学·中医药学基础 · **中医临床·西医临床类学术学位专业**：学士或硕士须为相同专业或相近医学专业 · 以奖学金申请的另须符合该奖学金的年龄等要求"],
        ["语言要求", "**HSK 5 级 180 分以上**（有效期内）· 母语为中文或前置学历阶段以中文授课者，提交相关证明经学校认定可免考 HSK"],
        ["学费（元/年）", "**硕士 32,000**（全日制·非全日制）· **博士 38,000**（非全日制博士学制 4 年，学费按 3 年计）· **报名费 800 元**（开学注册当日缴纳）· **宿舍（三元里校区）7,500~16,000 元/年**（注册当日分配标准）· **保险 800 元/年**（国际学生全员强制）· 学费、宿舍费按年一次性缴纳；被褥、生活用品自备，伙食·医疗·交通费自理；校外住宿须办理校外住宿手续"],
        ["专业与学位", "**硕士** — 基础医学·中医基础·中药·药学·临床医学·中医临床·针灸推拿·护理·康复医学理疗·运动医学·中医心理学·中医药管理学·中医药信息学·社会医学卫生事业管理等 52 个专业 · **博士** — 中医基础理论·中医医史文献·中医诊断学·中医养生学·中西医结合基础·中药学·针灸推拿学·中医心理学·中医药管理学·中医药信息学·中医临床基础·中医内科学·中医外科学·中医骨伤科学·中医妇科学·中医儿科学·中医五官科学·中西医结合临床等 25 个专业 · 专业代码 1054·1056·1057（博士 1057）开头为**专业学位**，其余为学术学位 · 部分中医基础专业要求学士为中医·中药相关专业；针灸康复临床医学院非全日制学生须在学期间一定时间在广州参加导师课题组研究工作"],
        ["奖学金", "**中国政府奖学金 A 类（国别双边项目）** — 经本国留学生派遣部门或中国驻外使领馆申请，申请时间向派遣部门咨询；入选者可先获学校《预录取通知书》；**所有中国政府奖学金申请者须在中国政府奖学金留学生管理信息系统在线申请** · **广东省政府来粤留学生新生奖学金** — 填写申请表并提交到「广州中医药大学境外招生报名系统」，**博士 30,000 元/人、硕士 20,000 元/人**（按当年公布标准）· 申请者须另行符合各奖学金项目的年龄·资格要求"],
        ["注册·体检·保险", "录取者凭《录取通知书》和《外国留学人员来华签证申请表》（JW202）向中国驻外使领馆申请 **X1 签证**，入境后 **30 日内**换为学习类居留许可，逾期取消资格；**非学习类签证不予注册** · 新生入学后按《普通高等学校招生体检工作指导意见》复检，不符合标准或认为难以完成学业的，转为专业或取消学籍 · 国际学生全员须参加综合保险（800 元/年），不投保不予注册，已在校生不投保者退学处理"],
        ["申请材料", "**13 项** — ① 护照（有效期至 **2027-10-31** 之后；中国大陆境内者附签证页·居留许可页·入境章页；有中国国籍经历者附注销户籍·放弃国籍证明）② 最高学历·学位证明与认证报告（中国高校毕业生用学信网学历电子注册备案表·学位在线认证报告；海外用教育部留学服务中心《国外学历学位认证书》；在校生先交预毕业证明，入学前未交学位证则资格无效）③ 最高学历学校颁发的完整成绩单（教务·研究生·学生管理部门盖章；应届生用在校成绩单）④ HSK 5 级证书或相当证明 ⑤ **推荐信 2 封**（相关专业教授·副教授或同等专业技术职务专家）⑥ **来华学习研究计划 1,000 字以上** ⑦ 《外国人体格检查表》及验血结果（正规医院出具·盖章，6 个月有效）⑧ 无犯罪记录证明（公安部门签发，提交日前 6 个月内）⑨ **经济状况证明** — 银行存款证明约 3 万元以上，存期至 2027 年 10 月之后（非本人账户附经济担保人关系证明）⑩ 奖学金申请表（申请广东省政府来粤留学生奖学金时提交）⑪ 辅助证明（论文目录·摘要·获奖证书·经历证明等，如有）⑫ 申请人诚信承诺书（打印签名后上传）⑬ 证明照（近期彩色护照型，JPG，1MB 以内）。材料须为中文或英文，其他语言附公证译文；信息或材料造假者取消申请·录取·在学资格"],
    ],
    "facts_en": [
        ["University", "**Guangzhou University of Chinese Medicine (GZUCM)** · Guangzhou · **Guangdong Specialist School of Chinese Medicine 1924** → Guangdong College of Chinese Medicine 1936 → Guangdong Chinese Medicine Advanced School 1952 → **Guangzhou College of Chinese Medicine 1956 (one of the first four higher TCM undergraduate institutions in New China)** → present name 1995 · **national Double First-Class university (Chinese medicine)** · Guangdong high-level university · co-built by the Guangdong Provincial Government, the Ministry of Education and the National Administration of Traditional Chinese Medicine · campuses: University Town (Panyu District) and Sanyuanli (Baiyun District), 1,205 mu in all · Chinese medicine is a national Double First-Class and national first-level key discipline · **7 ESI top 1% fields** (clinical medicine, pharmacology and toxicology, chemistry, biology and biochemistry, agricultural science, molecular biology and genetics, neurosciences and behaviour), with **pharmacology and toxicology in the top 1‰**"],
        ["Programme", "**2027 international master's and PhD** · September 2027 entry · **full-time** (master's and PhD three years) and **part-time** (master's three years, PhD four, PhD tuition charged for three) · master's **52 majors** (27 schools, clinical medical schools and affiliated hospitals) · PhD **25 majors** (8 schools) · catalogue follows GZUCM's 2027 master's and PhD catalogue for Hong Kong, Macao and Taiwan applicants"],
        ["Timeline", "**Online applications close 15 May 2027** · entry **September 2027**"],
        ["Eligibility", "**Non-Chinese national** · valid foreign passport · physically and mentally healthy, meeting the health check for a Chinese student visa and residence permit · friendly to China, good conduct and law-abiding, no school violations, public security penalties or criminal record · **master's**: a bachelor's degree or equivalent · **PhD**: a master's degree or equivalent · committed to Chinese medicine with a background in biomedicine or Chinese medicine · **academic-degree programmes in clinical Chinese medicine or clinical Western medicine**: the bachelor's or master's must be in the same field or a closely related medical field · scholarship applicants also meet the age and other rules of that scheme"],
        ["Language", "**HSK Level 5 at 180 or above** (within validity) · native Chinese speakers or those whose previous qualification was taught in Chinese submit proof for the university to exempt them from HSK"],
        ["Tuition (RMB/year)", "**Master's 32,000** (full-time and part-time) · **PhD 38,000** (part-time PhD takes four years, tuition charged for three) · **registration fee 800 RMB** (paid on registration day) · **dormitory (Sanyuanli campus) 7,500–16,000 RMB a year** (per the room allocated on registration day) · **insurance 800 RMB a year** (mandatory for all international students) · tuition and dormitory paid in one annual instalment; bedding and daily items self-purchased, meals, medical care and transport self-paid; off-campus residence requires the off-campus registration procedure"],
        ["Programmes and degrees", "**Master's** — basic medicine, basic Chinese medicine, Chinese materia medica, pharmacy, clinical medicine, clinical Chinese medicine, acupuncture and tuina, nursing, rehabilitation medicine and physiotherapy, sports medicine, Chinese medicine psychology, Chinese medicine administration, Chinese medicine informatics, social medicine and health administration and so on, 52 majors · **PhD** — basic theory of Chinese medicine, history and literature of Chinese medicine, diagnostics, health preservation, integrated Chinese and Western medicine basics, Chinese materia medica, acupuncture and tuina, Chinese medicine psychology, administration and informatics, clinical basics, internal medicine, external medicine, traumatology and orthopaedics, gynaecology, paediatrics, ENT, integrated clinical medicine and so on, 25 majors · codes starting 1054, 1056, 1057 (PhD 1057) mark **professional degrees**, the rest academic · some basic Chinese medicine programmes require a bachelor's in Chinese medicine or Chinese materia medica; part-time students of the acupuncture rehabilitation school join the supervisor's research group in Guangzhou for a set period"],
        ["Scholarships", "**Chinese Government Scholarship Type A (bilateral)** — through the home study-abroad dispatching body or the Chinese embassy or consulate; dates with the dispatching body; selected applicants may first receive the university's **pre-admission letter**; **every Chinese Government Scholarship applicant must also apply online in the scholarship's management information system** · **Guangdong Provincial Government Scholarship for new international students** — submit the form in the GZUCM overseas admissions system, **30,000 RMB per PhD student and 20,000 RMB per master's student** (per the year's published standard) · applicants also meet each scheme's age and eligibility rules"],
        ["Registration, health check, insurance", "Admitted students use the **Admission Letter** and the **JW202** to apply for an **X1 visa**, and convert it into a study residence permit within **30 days of arrival**; missing the deadline cancels the place; **non-study visas are not accepted for registration** · new students are re-examined under the Ministry's guidance on student health checks; those who fail or cannot complete the programme change major or lose student status · every international student joins the comprehensive insurance (800 RMB a year); no insurance, no registration, and enrolled students without it are withdrawn"],
        ["Documents", "**13 items** — (1) passport (valid beyond **2027-10-31**; visa, residence permit and entry stamp pages for those in mainland China; household cancellation and nationality renunciation proof for those with a Chinese nationality history) (2) highest diploma and degree with verification reports (CHSI electronic registration and degree verification for Chinese graduates; CSCSE Foreign Degree Certificate for overseas graduates; pre-graduation certificate for current students, eligibility void if the degree certificate is not submitted before entry) (3) full transcripts from the highest institution (stamped by the registrar, graduate school or student affairs office; in-study transcripts for graduating students) (4) HSK Level 5 certificate or equivalent (5) **two recommendation letters** (professor, associate professor or equivalent in the field) (6) **study and research plan in China of 1,000+ characters** (7) Foreigner Physical Examination Form with blood test results (regular hospital, stamped, valid six months) (8) police record (public security authority, within six months of submission) (9) **proof of financial means** — bank deposit certificate of about 30,000 RMB or more, held until after October 2027 (relationship proof if not the applicant's own account) (10) scholarship application form (when applying for the Guangdong provincial scholarship) (11) supporting proof (publication list, abstracts, awards, experience certificates, if any) (12) applicant's integrity undertaking (print, sign, upload) (13) photograph (recent colour passport style, JPG, under 1MB). Documents in Chinese or English; other languages need a notarised translation; false information or documents cancel the application, admission and student status"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "2027-05-15 截止 · 2027 年 9 月入学 · 全日制与非全日制（兼读制）", "body": [
            _p("**广州中医药大学** 2027 年国际学生硕士·博士招 2027 年 9 月入学，**全日制**与**非全日制（兼读制）** 同时招生。**网上报名截止 2027 年 5 月 15 日**，经材料审核与面试后择优录取。"),
            _t(["项目", "2027 年标准"], [
                ["入学", "**2027 年 9 月**"],
                ["学习形式", "全日制（硕士·博士 3 年）· 非全日制（硕士 3 年·博士 4 年）"],
                ["报名截止", "**2027 年 5 月 15 日**"],
                ["招生专业", "硕士 52 个（27 个学院·医院）· 博士 25 个（8 个学院）"],
                ["选拔方式", "网上报名 → 材料审核 → 面试 → 择优录取"],
                ["学费", "硕士 32,000 · 博士 38,000 元/年"],
                ["报名费", "800 元 — 开学注册当日缴纳"],
            ]),
            _n("以上日期以广州中医药大学公告为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "非中国国籍 · 硕士需学士·博士需硕士 · HSK 5 级 180 · 中医学意向", "body": [
            _p("申请者须为**非中国国籍**的外国人，持有效外国护照，身心健康，符合中国留学签证·居留许可的健康检查标准；对华友好、品行端正、遵纪守法，无违反校规·治安处罚·犯罪记录。"),
            _p("**硕士**申请者须有学士学位或同等学力；**博士**申请者须有硕士学位或同等学力。还须**有志于中医药事业，并有生物医学·中医药学基础**。**中医临床·西医临床类学术学位专业**要求学士或硕士为相同专业或相近医学专业。以奖学金申请的另须符合该奖学金的年龄等要求。"),
            _t(["项目", "2027 年标准"], [
                ["国籍", "非中国国籍 — 有效外国护照"],
                ["健康", "身心健康 — 符合中国留学签证·居留许可的健康检查标准"],
                ["学历 — 硕士", "学士学位或同等学力"],
                ["学历 — 博士", "硕士学位或同等学力"],
                ["专业背景", "有志于中医药事业，具生物医学·中医药学基础；中医临床·西医临床类学术学位要求相同或相近医学专业"],
                ["品行", "对华友好、品行端正、遵纪守法 — 无违反校规·治安处罚·犯罪记录"],
                ["语言", "**HSK 5 级 180 分以上** — 母语为中文或前置学历中文授课者可申请免考"],
                ["奖学金申请者", "另须符合各奖学金项目的年龄要求"],
            ]),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "硕士 52 个专业（27 个学院·医院）· 博士 25 个专业（8 个学院）", "body": [
            _p("2027 年招生专业与导师名单依学校公布的《广州中医药大学 2027 年面向港澳台地区招收硕士、博士研究生专业目录》。其中**硕士在 27 个学院·临床医学院·附属医院招收 52 个专业**，**博士在 8 个学院招收 25 个专业**。"),
            _p("专业代码以 **1054·1056·1057**（博士 1057）开头的为**专业学位**，其余为学术学位。个别专业对报考资格另有细分要求，例如部分中医基础专业要求学士为中医·中药相关专业；针灸康复临床医学院非全日制学生须在学期间一定时间在广州参加导师课题组的研究工作。"),
            _t(["层次", "2027 年招生领域（概要）"], [
                ["硕士 — 基础·中医基础", "人体解剖组织胚胎学、免疫学、病理学·病理生理学、中医基础理论、中医医史文献、中医诊断学、中医养生学、方剂学、中西医结合基础、中医临床基础"],
                ["硕士 — 中药·药学", "药学、中药学、药物化学、药理学、药物分析学、微生物·生化药学等"],
                ["硕士 — 临床·中医临床", "中医内科学·中医外科学·中医骨伤科学·中医妇科学·中医儿科学·中医五官科学、中西医结合临床、内科学·外科学·皮肤病性病学·影像医学核医学·临床检验诊断学·麻醉学·肿瘤学·急诊医学·耳鼻咽喉科学、康复医学理疗学、运动医学"],
                ["硕士 — 针灸·护理·其他", "针灸推拿学、护理学·护理、中医心理学、中医药管理学、中医药信息学、社会医学卫生事业管理"],
                ["博士 — 8 个学院 25 个专业", "中医基础理论、中医医史文献、中医诊断学、中医养生学、中西医结合基础、中药学、针灸推拿学、中医心理学、中医药管理学、中医药信息学、中医临床基础、中医内科学、中医外科学、中医骨伤科学、中医妇科学、中医儿科学、中医五官科学、中西医结合临床"],
                ["专业学位（硕·博）", "硕士为专业代码 1054·1056·1057 开头，博士为 1057 开头 — 中医内科学·中医外科学·中医骨伤科学·中医妇科学·中医儿科学·中医五官科学·针灸推拿学·中西医结合临床等"],
            ]),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 5 级 180 分以上 · 中文母语或中文授课学历可申请免考", "body": [
            _p("语言要求是 **HSK 5 级 180 分以上**，成绩须在有效期内。**母语为中文**，或**前置学历阶段以中文授课**的申请者，可提交相关证明，经学校认定后免考 HSK。"),
            _t(["项目", "2027 年标准"], [
                ["中文水平", "**HSK 5 级 180 分以上**（有效期内）"],
                ["免考", "母语为中文或前置学历中文授课 — 提交证明，经学校认定"],
            ]),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 硕士 32,000·博士 38,000 元/年 · 报名费 800 元 · 宿舍 7,500~16,000 元/年 · 保险 800 元/年", "body": [
            _p("2027 年学费**硕士 32,000 元/年、博士 38,000 元/年**。非全日制（兼读制）博士学制 4 年，但学费按 3 年计。**报名费 800 元**，开学注册当日缴纳。"),
            _p("**宿舍费（三元里校区）7,500~16,000 元/年**，按注册当日分配的宿舍标准。**国际学生全员须参加综合保险，保费 800 元/年**；不投保不予注册，已在校生不投保者退学处理。学费与宿舍费按年一次性缴纳；被褥与生活用品自购，伙食·医疗·交通费自理；选择校外住宿须按规办理校外住宿手续。"),
            _t(["项目", "2027 年金额", "备注"], [
                ["硕士学费", "32,000 元/年", "全日制·非全日制"],
                ["博士学费", "38,000 元/年", "非全日制博士学费按 3 年计"],
                ["报名费", "800 元", "开学注册当日缴纳"],
                ["宿舍费（三元里校区）", "7,500~16,000 元/年", "按注册当日分配标准"],
                ["保险费", "800 元/年", "国际学生全员强制"],
                ["缴纳方式", "按年一次性", "学费·宿舍费；被褥·生活用品自购，伙食·医疗·交通费自理"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金 A 类（国别双边）· 广东省政府来粤留学生新生奖学金（硕士 20,000·博士 30,000 元）", "body": [
            _p("奖学金分**中国政府奖学金**与**广东省政府奖学金**两类。**中国政府奖学金 A 类（国别双边项目）** 经本国留学生派遣部门或中国驻外使领馆申请，申请时间向派遣部门咨询；入选后按类别可先取得学校《预录取通知书》。**所有中国政府奖学金申请者须同时在中国政府奖学金留学生管理信息系统在线申请。**"),
            _p("**广东省政府来粤留学生新生奖学金** 填写申请表后在「广州中医药大学境外招生报名系统」提交，**博士 30,000 元/人、硕士 20,000 元/人**，按当年公布标准。申请者须另行符合各奖学金项目的年龄·资格要求。"),
            _t(["项目", "2027 年说明"], [
                ["中国政府奖学金 A 类（国别双边）", "经本国留学生派遣部门或中国驻外使领馆申请 — 申请时间向派遣部门咨询；入选后按类别可先获学校《预录取通知书》"],
                ["中国政府奖学金申请窗口", "所有中国政府奖学金申请者须在中国政府奖学金留学生管理信息系统在线申请"],
                ["广东省政府 来粤留学生新生奖学金", "申请表提交至广州中医药大学境外招生报名系统 — 博士 30,000 元/人·硕士 20,000 元/人（按当年公布标准）"],
                ["奖学金申请资格", "须另行符合各奖学金项目的年龄·资格要求"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "网上报名 → 材料审核 → 面试 → 择优录取 → 录取通知书·JW202 → X1 签证", "body": [
            _p("在「**广州中医药大学境外招生报名系统**」在线填写信息并上传材料，**2027 年 5 月 15 日**截止。学校审核材料，材料不齐会通过**邮件**通知补充，申请时填写的邮箱·微信·电话须准确。材料审核通过者参加**面试**，面试时间另行通知。"),
            _p("面试后综合材料审核与面试结果择优录取。录取者发给《录取通知书》和《外国留学人员来华签证申请表》（JW202），凭此向中国驻外使领馆申请 **X1 签证**，入境后 **30 日内**换为学习类居留许可。**非学习类签证不予注册。** 新生入学后按《普通高等学校招生体检工作指导意见》复检。"),
            _t(["顺序", "流程 — 2027 国际学生硕士·博士"], [
                ["1", "网上报名 — 「广州中医药大学境外招生报名系统」填写信息，上传材料，2027 年 5 月 15 日截止"],
                ["2", "材料审核 — 学校审查材料，不齐者通过邮件通知补充"],
                ["3", "面试 — 面向材料审核通过者，面试时间另行通知"],
                ["4", "择优录取 — 综合材料审核与面试结果择优录取"],
                ["5", "录取通知 — 颁发《录取通知书》与 JW202 表"],
                ["6", "签证·注册 — 中国驻外使领馆申请 X1 签证，入境后 30 日内换为学习类居留许可"],
            ]),
            _t(["序号", "提交材料 13 项 — 2027 年国际学生硕士·博士"], [
                ["1", "护照 — 有效期至 2027 年 10 月 31 日之后；中国大陆境内者附签证页·居留许可页·入境章页；有中国国籍经历者附注销户籍·放弃国籍证明"],
                ["2", "最高学历·学位证明与认证报告 — 中国高校毕业生用学信网学历电子注册备案表·学位在线认证报告，海外高校毕业生用教育部留学服务中心《国外学历学位认证书》；在校生先交预毕业证明，入学前未交学位证资格无效"],
                ["3", "最高学历学校颁发的全部成绩单 — 教务·研究生·学生管理部门盖章；应届生用在校成绩单"],
                ["4", "**HSK 5 级证书**或相当证明 — 有效期内"],
                ["5", "**推荐信 2 封** — 相关专业教授·副教授或同等专业技术职务专家"],
                ["6", "**来华学习研究计划 1,000 字以上** — 学习·工作经历、学术研究成果（尤其中医药相关）、硕博研究计划、毕业后发展目标"],
                ["7", "《外国人体格检查表》及验血结果 — 正规医院出具·盖章，6 个月有效"],
                ["8", "无犯罪记录证明 — 公安部门签发，提交日前 6 个月内"],
                ["9", "**经济状况证明** — 银行存款证明约 3 万元以上，存期至 2027 年 10 月之后；非本人账户附经济担保人关系证明"],
                ["10", "奖学金申请表 — 申请广东省政府来粤留学生奖学金时提交"],
                ["11", "辅助证明 — 论文目录·摘要、获奖证书、经历证明等（如有）"],
                ["12", "申请人诚信承诺书 — 打印签名后上传"],
                ["13", "证明照 — 近期彩色护照型照片，JPG，1MB 以内"],
            ]),
            _n("所有材料须为中文或英文，其他语言附公证译文。信息或材料被查出虚假的，取消申请·录取·在学资格。"),
        ]},
        {"id": "about", "label": "ABOUT", "h": "1924 年广东中医药专门学校 · 1956 年广州中医学院 · 国家双一流（中医学）· 在校生 21,214 人", "body": [
            _p("**广州中医药大学** 1924 年以**广东中医药专门学校**起步，历经广东中医药专科学校（1936 年）·广东中医进修学校（1952 年），1956 年成立**广州中医学院**，是**新中国首批 4 所高等中医药本科院校之一**，1995 年更名为现名。现为**国家「双一流」建设高校（中医学）**、广东省高水平大学重点建设高校，由广东省人民政府·教育部·国家中医药管理局共建。"),
            _p("校园分广州番禺区**大学城校区**与白云区**三元里校区**，两校区面积 1,205 亩。中医学为国家双一流建设学科、国家一级重点学科。**7 个学科进入 ESI 全球前 1%**——临床医学、药理学与毒理学、化学、生物学与生物化学、农业科学、分子生物学与遗传学、神经科学与行为学，其中**药理学与毒理学前 1‰**。"),
            _p("研究生教育：中医学·中药学·中西医结合 3 个一级学科博士学位授予点与中医 1 个博士专业学位，二级学科博士点 22 个，7 个一级学科硕士学位授予点，硕士学位授权学科·专业 57 个，博士后科研流动站 3 个。2026 年 3 月全日制研究生 7,783 人，研究生教育总规模 10,058 人；博士研究生导师 616 人、硕士生导师 2,167 人。直属附属医院 4 所，政府共建医院 8 所，非直属附属医院 30 所。在校生 21,214 人（本科 13,777·研究生 7,437·港澳台侨 1,101·外国留学生 798）。"),
            _t(["项目", "广州中医药大学"], [
                ["沿革", "1924 年广东中医药专门学校 → 1936 年广东中医药专科学校 → 1952 年广东中医进修学校 → 1956 年广州中医学院（新中国首批 4 所高等中医药本科院校之一）→ 1995 年现名"],
                ["层次", "国家「双一流」建设高校（中医学）· 广东省高水平大学重点建设高校 · 广东省人民政府·教育部·国家中医药管理局共建"],
                ["校区", "大学城校区与三元里校区 — 两校区面积 1,205 亩"],
                ["学科", "中医学为双一流建设学科·国家一级重点学科；7 个 ESI 全球前 1% 学科，药理学与毒理学前 1‰"],
                ["研究生院", "中医学·中药学·中西医结合 3 个一级学科博士点 + 中医 1 个博士专业学位 · 二级学科博士点 22 个 · 7 个一级学科硕士点 · 硕士授权专业 57 个 · 博士后流动站 3 个"],
                ["规模（2026-03）", "全日制研究生 7,783 人 · 研究生教育总规模 10,058 人 — 博士生导师 616 人 · 硕士生导师 2,167 人"],
                ["医院·学生", "直属附属医院 4 所，政府共建医院 8 所，非直属附属医院 30 所 · 在校生 21,214 人（本科 13,777·研究生 7,437·港澳台侨 1,101·外国留学生 798）"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 8 个问题", "body": [
            _p("**Q. 2027 年广州中医药大学硕士·博士什么时候截止？** A. 2027 年 5 月 15 日截止。在「广州中医药大学境外招生报名系统」网上报名，经材料审核与面试择优录取。"),
            _p("**Q. 语言要求是什么？** A. HSK 5 级 180 分以上。母语为中文或前置学历阶段以中文授课的，可提交证明，经学校认定后免考 HSK。"),
            _p("**Q. 学费是多少？** A. 硕士 32,000 元/年，博士 38,000 元/年，非全日制博士学制 4 年但学费按 3 年计。报名费 800 元在开学注册当日缴纳，宿舍（三元里校区）7,500~16,000 元/年。"),
            _p("**Q. 有哪些奖学金？** A. 中国政府奖学金 A 类（国别双边项目，经派遣部门或中国驻外使领馆申请）和广东省政府来粤留学生新生奖学金（博士 30,000 元·硕士 20,000 元）。各奖学金的年龄·资格要求须另行满足。"),
            _p("**Q. 要准备哪些材料？** A. 护照、最高学历·学位证明与认证报告、成绩单、HSK 5 级证明、推荐信 2 封、来华学习研究计划（1,000 字以上）、《外国人体格检查表》及验血结果、无犯罪记录证明、经济状况证明、奖学金申请表（适用时）、辅助证明、诚信承诺书、证明照，共 13 项。"),
            _p("**Q. 面试怎么进行？** A. 面向材料审核通过者，面试时间另行通知。面试后综合材料审核与面试结果择优录取。"),
            _p("**Q. 可以非全日制（兼读制）申请吗？** A. 可以。简章同时列有全日制硕士·博士（3 年）与非全日制硕士（3 年）·博士（4 年）。非全日制博士学费按 3 年计，部分学院非全日制学生须在学期间一定时间在广州参加导师课题组研究工作。"),
            _p("**Q. 录取后怎么办？** A. 凭《录取通知书》和 JW202 向中国驻外使领馆申请 X1 签证，入境后 30 日内换为学习类居留许可。入学后还须按《普通高等学校招生体检工作指导意见》复检。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Closes 15 May 2027 · September 2027 entry · full-time and part-time", "body": [
            _p("**Guangzhou University of Chinese Medicine** admits its 2027 international master's and PhD students for September 2027 entry, **full-time and part-time**. **Online applications close on 15 May 2027**, and students are selected after document review and an interview."),
            _t(["Item", "2027 standard"], [
                ["Entry", "**September 2027**"],
                ["Mode", "Full-time (master's and PhD three years) · part-time (master's three years, PhD four years)"],
                ["Application deadline", "**15 May 2027**"],
                ["Majors", "Master's 52 (27 schools and hospitals) · PhD 25 (8 schools)"],
                ["Selection", "Apply online → document review → interview → best applicants admitted"],
                ["Tuition", "Master's 32,000 · PhD 38,000 RMB a year"],
                ["Registration fee", "800 RMB — paid on registration day"],
            ]),
            _n("Dates follow Guangzhou University of Chinese Medicine notices."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Non-Chinese national · bachelor's for master's, master's for PhD · HSK Level 5 at 180 · commitment to Chinese medicine", "body": [
            _p("Applicants must be **non-Chinese nationals** with a valid foreign passport, physically and mentally healthy and meeting the health check for a Chinese student visa and residence permit; friendly to China, of good conduct and law-abiding, with no school violations, public security penalties or criminal record."),
            _p("**Master's** applicants need a bachelor's degree or equivalent; **PhD** applicants a master's degree or equivalent. They must also be **committed to Chinese medicine with a background in biomedicine or Chinese medicine**. **Academic-degree programmes in clinical Chinese medicine or clinical Western medicine** require the bachelor's or master's to be in the same field or a closely related medical field. Scholarship applicants also meet that scheme's age and other rules."),
            _t(["Item", "2027 standard"], [
                ["Nationality", "Non-Chinese national — valid foreign passport"],
                ["Health", "Physically and mentally healthy — meets the health check for a Chinese student visa and residence permit"],
                ["Education — master's", "Bachelor's degree or equivalent"],
                ["Education — PhD", "Master's degree or equivalent"],
                ["Background", "Committed to Chinese medicine with a biomedical or Chinese medicine foundation; clinical academic programmes require the same or a closely related medical field"],
                ["Conduct", "Friendly to China, good conduct, law-abiding — no school violations, public security penalties or criminal record"],
                ["Language", "**HSK Level 5 at 180 or above** — waiver for native Chinese speakers or those taught in Chinese previously"],
                ["Scholarship applicants", "Also meet each scheme's age requirements"],
            ]),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "Master's 52 majors (27 schools and hospitals) · PhD 25 majors (8 schools)", "body": [
            _p("The 2027 majors and supervisors follow the university's published **2027 master's and PhD catalogue for Hong Kong, Macao and Taiwan applicants**. **Master's programmes run across 27 schools, clinical medical schools and affiliated hospitals with 52 majors; PhD programmes across 8 schools with 25 majors.**"),
            _p("Codes starting **1054, 1056, 1057** (PhD 1057) mark **professional degrees**, the rest are academic degrees. Some programmes add specific conditions — some basic Chinese medicine programmes require a bachelor's in Chinese medicine or Chinese materia medica; part-time students of the acupuncture rehabilitation school join the supervisor's research group in Guangzhou for a set period."),
            _t(["Level", "2027 fields (summary)"], [
                ["Master's — basic and basic Chinese medicine", "Human anatomy, histology and embryology, immunology, pathology and pathophysiology, basic theory of Chinese medicine, history and literature, diagnostics, health preservation, formula studies, integrated Chinese and Western medicine basics, clinical basics"],
                ["Master's — Chinese materia medica and pharmacy", "Pharmacy, Chinese materia medica, medicinal chemistry, pharmacology, pharmaceutical analysis, microbial and biochemical pharmacy and so on"],
                ["Master's — clinical and clinical Chinese medicine", "Internal, external, traumatology and orthopaedics, gynaecology, paediatrics and ENT of Chinese medicine, integrated clinical medicine; internal medicine, surgery, dermatology and venereology, imaging and nuclear medicine, laboratory diagnostics, anaesthesiology, oncology, emergency medicine, otorhinolaryngology; rehabilitation medicine and physiotherapy; sports medicine"],
                ["Master's — acupuncture, nursing and others", "Acupuncture and tuina, nursing, Chinese medicine psychology, Chinese medicine administration, Chinese medicine informatics, social medicine and health administration"],
                ["PhD — 8 schools, 25 majors", "Basic theory, history and literature, diagnostics, health preservation, integrated basics, Chinese materia medica, acupuncture and tuina, psychology, administration, informatics, clinical basics, internal medicine, external medicine, traumatology and orthopaedics, gynaecology, paediatrics, ENT, integrated clinical medicine"],
                ["Professional degrees (master's and PhD)", "Master's codes starting 1054, 1056, 1057; PhD starting 1057 — internal, external, traumatology and orthopaedics, gynaecology, paediatrics and ENT of Chinese medicine, acupuncture and tuina, integrated clinical medicine and so on"],
            ]),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK Level 5 at 180 or above · waiver for native speakers or Chinese-taught degrees", "body": [
            _p("The language requirement is **HSK Level 5 at 180 or above**, within validity. **Native Chinese speakers**, or applicants whose **previous qualification was taught in Chinese**, may submit proof and apply for exemption as the university recognises it."),
            _t(["Item", "2027 standard"], [
                ["Chinese level", "**HSK Level 5 at 180 or above** (within validity)"],
                ["Exemption", "Native Chinese speaker or Chinese-taught previous qualification — submit proof for recognition"],
            ]),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition master's 32,000 · PhD 38,000 RMB a year · 800 RMB fee · dormitory 7,500–16,000 RMB · insurance 800 RMB", "body": [
            _p("2027 tuition is **32,000 RMB a year for master's and 38,000 for PhD**. A part-time PhD takes four years but tuition is charged for three. The **800 RMB registration fee** is paid on registration day."),
            _p("**Dormitory (Sanyuanli campus) costs 7,500–16,000 RMB a year**, per the room allocated on registration day. **Every international student must join the comprehensive insurance at 800 RMB a year**; without insurance there is no registration, and enrolled students without it are withdrawn. Tuition and dormitory are paid in one annual instalment; bedding and daily items are self-purchased, and meals, medical care and transport are self-paid; off-campus residence requires the off-campus procedure."),
            _t(["Item", "2027 amount", "Notes"], [
                ["Master's tuition", "32,000 RMB a year", "Full-time and part-time"],
                ["PhD tuition", "38,000 RMB a year", "Part-time PhD charged for three years"],
                ["Registration fee", "800 RMB", "Paid on registration day"],
                ["Dormitory (Sanyuanli campus)", "7,500–16,000 RMB a year", "Per the room allocated on registration day"],
                ["Insurance", "800 RMB a year", "Mandatory for all international students"],
                ["Payment", "One annual instalment", "Tuition and dormitory; bedding and daily items self-purchased, meals, medical care and transport self-paid"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese Government Scholarship Type A (bilateral) · Guangdong provincial scholarship for new students (20,000 master's, 30,000 PhD)", "body": [
            _p("Scholarships come in two groups: the **Chinese Government Scholarship** and the **Guangdong provincial scholarship**. **Chinese Government Scholarship Type A (bilateral)** is applied for through the home study-abroad dispatching body or the Chinese embassy or consulate, with dates from the dispatching body; selected applicants may first receive the university's **pre-admission letter**. **Every Chinese Government Scholarship applicant must also apply online in the scholarship's management information system.**"),
            _p("The **Guangdong Provincial Government Scholarship for new international students** is submitted with its form in the **GZUCM overseas admissions system**: **30,000 RMB per PhD student and 20,000 RMB per master's student**, per the year's published standard. Applicants also meet each scheme's age and eligibility rules."),
            _t(["Item", "2027 details"], [
                ["Chinese Government Scholarship Type A (bilateral)", "Through the home study-abroad dispatching body or the Chinese embassy or consulate — dates with the body; selected applicants may first receive the university's pre-admission letter"],
                ["Chinese Government Scholarship portal", "Every Chinese Government Scholarship applicant must also apply online in the scholarship management information system"],
                ["Guangdong Provincial Government Scholarship for new international students", "Form submitted to the GZUCM overseas admissions system — 30,000 RMB per PhD student, 20,000 per master's student (per the year's standard)"],
                ["Eligibility for scholarships", "Meet each scheme's age and eligibility rules separately"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online → document review → interview → best applicants admitted → admission letter and JW202 → X1 visa", "body": [
            _p("Fill in the form and upload documents in the **GZUCM overseas admissions system** by **15 May 2027**. The university reviews the documents and notifies missing items **by email**, so the email, WeChat and phone number on the application must be accurate. Applicants who pass the document review sit an **interview**, with dates notified separately."),
            _p("After the interview the university weighs the document review and interview results and admits the best applicants. Admitted students receive the **Admission Letter** and the **JW202** form to apply for an **X1 visa** at a Chinese embassy or consulate, and convert it into a study residence permit within **30 days of arrival**. **Non-study visas are not accepted for registration.** New students are re-examined under the Ministry's guidance on student health checks."),
            _t(["Step", "Process — 2027 international master's and PhD"], [
                ["1", "Apply online — fill in the GZUCM overseas admissions system and upload documents, closing 15 May 2027"],
                ["2", "Document review — the university reviews the documents and emails applicants about missing items"],
                ["3", "Interview — for those who pass the document review, with dates notified separately"],
                ["4", "Admission — the best applicants are admitted on the review and interview results"],
                ["5", "Admission notice — the Admission Letter and JW202 form are issued"],
                ["6", "Visa and registration — X1 visa at a Chinese embassy or consulate; study residence permit within 30 days of arrival"],
            ]),
            _t(["No.", "Documents — 13 items for 2027 international master's and PhD"], [
                ["1", "Passport — valid beyond 31 October 2027; visa, residence permit and entry stamp pages for those in mainland China; household cancellation and nationality renunciation proof for those with a Chinese nationality history"],
                ["2", "Highest diploma and degree with verification reports — Chinese graduates use CHSI electronic registration and degree verification; overseas graduates use the CSCSE Foreign Degree Certificate; current students submit a pre-graduation certificate and lose eligibility without the degree certificate before entry"],
                ["3", "Full transcripts from the highest institution — stamped by the registrar, graduate school or student affairs office; in-study transcripts for graduating students"],
                ["4", "**HSK Level 5 certificate** or equivalent — within validity"],
                ["5", "**Two recommendation letters** — professor, associate professor or equivalent in the field"],
                ["6", "**Study and research plan in China of 1,000+ characters** — study and work history, research results (especially in Chinese medicine), master's or PhD research plan, plans after graduation"],
                ["7", "Foreigner Physical Examination Form with blood test results — regular hospital, stamped, valid six months"],
                ["8", "Police record — public security authority, within six months of submission"],
                ["9", "**Proof of financial means** — bank deposit certificate of about 30,000 RMB or more, held until after October 2027; relationship proof if not the applicant's own account"],
                ["10", "Scholarship application form — when applying for the Guangdong provincial scholarship"],
                ["11", "Supporting proof — publication list and abstracts, awards, experience certificates and so on (if any)"],
                ["12", "Applicant's integrity undertaking — print, sign and upload"],
                ["13", "Photograph — recent colour passport-style photo, JPG, under 1MB"],
            ]),
            _n("All documents in Chinese or English; other languages need a notarised translation. False information or documents cancel the application, admission and student status."),
        ]},
        {"id": "about", "label": "ABOUT", "h": "Guangdong Specialist School of Chinese Medicine 1924 · Guangzhou College of Chinese Medicine 1956 · national Double First-Class (Chinese medicine) · 21,214 students", "body": [
            _p("**Guangzhou University of Chinese Medicine** began in 1924 as the **Guangdong Specialist School of Chinese Medicine**, passed through the Guangdong College of Chinese Medicine (1936) and the Guangdong Chinese Medicine Advanced School (1952), and became the **Guangzhou College of Chinese Medicine** in 1956 — **one of the first four higher TCM undergraduate institutions in New China** — taking its present name in 1995. It is now a **national Double First-Class university (Chinese medicine)** and a Guangdong high-level university, co-built by the Guangdong Provincial Government, the Ministry of Education and the National Administration of Traditional Chinese Medicine."),
            _p("Its campuses are the **University Town campus** in Panyu District and the **Sanyuanli campus** in Baiyun District, 1,205 mu in all. Chinese medicine is both a national Double First-Class and a national first-level key discipline. **Seven fields rank in ESI's global top 1%** — clinical medicine, pharmacology and toxicology, chemistry, biology and biochemistry, agricultural science, molecular biology and genetics, and neurosciences and behaviour — with **pharmacology and toxicology in the top 1‰**."),
            _p("Graduate education: three first-level doctoral awarding points in Chinese medicine, Chinese materia medica and integrated Chinese and Western medicine, plus one professional doctoral degree in Chinese medicine; 22 second-level doctoral points, seven first-level master's points, 57 master's authorised disciplines and programmes, and three post-doctoral stations. In March 2026 there were 7,783 full-time graduate students and 10,058 in graduate education in all, with 616 doctoral supervisors and 2,167 master's supervisors. It has 4 directly affiliated hospitals, 8 government co-built hospitals and 30 non-directly affiliated hospitals. It has 21,214 students (13,777 bachelor's, 7,437 graduate, 1,101 from Hong Kong, Macao and Taiwan, 798 international students)."),
            _t(["Item", "Guangzhou University of Chinese Medicine"], [
                ["History", "Guangdong Specialist School of Chinese Medicine 1924 → Guangdong College of Chinese Medicine 1936 → Guangdong Chinese Medicine Advanced School 1952 → Guangzhou College of Chinese Medicine 1956 (one of the first four higher TCM undergraduate institutions in New China) → present name 1995"],
                ["Status", "National Double First-Class (Chinese medicine) · Guangdong high-level university · co-built by Guangdong Province, the Ministry of Education and the National Administration of Traditional Chinese Medicine"],
                ["Campuses", "University Town and Sanyuanli — 1,205 mu in all"],
                ["Disciplines", "Chinese medicine is a Double First-Class and national first-level key discipline; 7 ESI top 1% fields, pharmacology and toxicology in the top 1‰"],
                ["Graduate school", "3 first-level doctoral points (Chinese medicine, Chinese materia medica, integrated Chinese and Western medicine) plus 1 professional doctoral degree in Chinese medicine · 22 second-level doctoral points · 7 first-level master's points · 57 master's programmes · 3 post-doctoral stations"],
                ["Scale (March 2026)", "7,783 full-time graduate students · 10,058 in graduate education — 616 doctoral supervisors, 2,167 master's supervisors"],
                ["Hospitals and students", "4 directly affiliated hospitals, 8 government co-built hospitals, 30 non-directly affiliated hospitals · 21,214 students (13,777 bachelor's, 7,437 graduate, 1,101 from Hong Kong, Macao and Taiwan, 798 international students)"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The eight questions asked most", "body": [
            _p("**Q. When do GZUCM's 2027 master's and PhD applications close?** A. 15 May 2027. Apply online in the GZUCM overseas admissions system; students are admitted after document review and an interview."),
            _p("**Q. What is the language requirement?** A. HSK Level 5 at 180 or above. Native Chinese speakers or those whose previous qualification was taught in Chinese may submit proof and apply for exemption."),
            _p("**Q. How much is tuition?** A. 32,000 RMB a year for master's and 38,000 for PhD; a part-time PhD takes four years but tuition is charged for three. The 800 RMB registration fee is paid on registration day, and the dormitory (Sanyuanli campus) is 7,500–16,000 RMB a year."),
            _p("**Q. What scholarships are there?** A. Chinese Government Scholarship Type A (bilateral, through the dispatching body or the Chinese embassy or consulate) and the Guangdong provincial scholarship for new international students (30,000 RMB PhD, 20,000 master's). Each scheme's age and eligibility rules apply separately."),
            _p("**Q. What documents do I prepare?** A. Passport, highest diploma and degree with verification reports, transcripts, HSK Level 5 certificate, two recommendation letters, study and research plan in China (1,000+ characters), Foreigner Physical Examination Form with blood test results, police record, proof of financial means, scholarship application form (where applicable), supporting proof, integrity undertaking and a photograph — 13 items."),
            _p("**Q. How does the interview work?** A. It is for those who pass the document review, with dates notified separately. Admission weighs the review and interview results."),
            _p("**Q. Can I apply part-time?** A. Yes. The prospectus lists full-time master's and PhD (three years) alongside part-time master's (three years) and PhD (four years). Part-time PhD tuition is charged for three years, and part-time students in some schools join the supervisor's research group in Guangzhou for a set period."),
            _p("**Q. What happens after admission?** A. With the Admission Letter and JW202, apply for an X1 visa at a Chinese embassy or consulate and convert it into a study residence permit within 30 days of arrival. New students are also re-examined under the Ministry's guidance on student health checks."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/305", "label_zh": "다음 카페 요강 글 (V6Iw/305)", "label_en": "Cafe post (V6Iw/305)", "kind": "cafe"},
    ],
}


PAGES = [GZUCM_GRAD]
