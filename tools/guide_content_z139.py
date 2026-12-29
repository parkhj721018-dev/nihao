# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-29 09:00 동기화분 (1)

- 重庆工商大学 2027 国际学生 本科·硕士·博士 — 카페 V6Iw/210
- 重庆邮电大学 2027-2028 国际学生 硕士·博士 — 카페 V6Iw/211
- 湖北大学 2027 国际学生 硕士·博士 — 카페 V6Iw/212

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


CTBU = {
    "slug": "ctbu-grad-2027",
    "cat": "grad",
    "order": 210,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/210",
    "checked": "2026. 12. 29",
    "title_zh": "重庆工商大学 2027 年国际学生本科·硕士·博士招生 — 2027 年 3 月 1 日至 5 月 30 日申请，硕士学费 25,000 元/年，HSK 5 级 180，IELTS 6.0",
    "title_en": "Chongqing Technology and Business University 2027 International Bachelor's, Master's and PhD Admission — apply 1 March to 30 May 2027, master's tuition 25,000 RMB a year, HSK Level 5 180, IELTS 6.0",
    "crumb_zh": "重庆工商大学 国际学生（2027）",
    "crumb_en": "Chongqing Technology and Business University — International Students (2027)",
    "eyebrow_zh": "重庆·南岸（学府大道 19 号，主校区）· 1952 年建校 — 2002 年渝州大学与重庆商学院合并 · 重庆市唯一的市属公办财经类本科高校 · 国家「中西部高校基础能力建设工程」· 重庆市国际人文特色高校 · 3 个校区 2,896 亩 · 19 个教学学院 · 76 个本科专业 · 全日制学生约 3.17 万人 · 2024 年获批博士学位授予单位 · 一级学科博士点 3（应用经济学·统计学·工商管理学）· 一级学科硕士点 14 · 硕士专业学位 24 · 应用经济学·工商管理学 重庆市一流学科 · 重庆市重点学科 14 · 工程·化学·材料科学·环境/生态学 ESI 全球前 1% / 2027 年秋季入学 · 本科 4 年 · 硕士 2~3 年（MBA 2 年）· 博士 3~4 年 · 中文（MBA 英文）· 博士中英文 / 申请 2027-03-01 ~ 2027-05-30（北京时间）— 自费·重庆市市长奖学金·校长奖学金同期受理 / 硕士 学士学位（自费 40 岁以下·市长奖学金 35 岁以下）· 博士 硕士学位（自费 45 岁以下·市长奖学金 40 岁以下）· 本科 18~45 周岁 / 中文授课 HSK 5 级 180 · 英文授课 IELTS 6.0 或 TOEFL 80 · 英语母语免 · 本科 CSCA 必备 / 注册费 300 元（不退）· 本科学费 15,000 元 · 硕士 25,000 元 · MBA 30,000 元 · 汉语进修 12,000 元（年）· 宿舍 1 人间 5,000 · 2 人间 2,500 元/年 · 保险 800 元/年 / 重庆市市长奖学金 本科 25,000 · 硕士 30,000 · 博士 34,000 元/年 · 校长奖学金 学费全免 / 半免 / 减免 1/3",
    "eyebrow_en": "NAN'AN, CHONGQING (19 XUEFU AVENUE, MAIN CAMPUS) · FOUNDED 1952, MERGED IN 2002 FROM YUZHOU UNIVERSITY AND CHONGQING BUSINESS COLLEGE · THE ONLY MUNICIPAL PUBLIC FINANCE-AND-ECONOMICS UNIVERSITY IN CHONGQING · NATIONAL CENTRAL AND WESTERN UNIVERSITY BASIC CAPACITY CONSTRUCTION PROJECT · CHONGQING INTERNATIONAL HUMANITIES CHARACTERISTIC UNIVERSITY · 3 CAMPUSES, 2,896 MU · 19 TEACHING COLLEGES · 76 UNDERGRADUATE MAJORS · ABOUT 31,700 FULL-TIME STUDENTS · APPROVED FOR DOCTORAL DEGREE AWARDS IN 2024 · 3 FIRST-LEVEL DOCTORAL DISCIPLINES (APPLIED ECONOMICS, STATISTICS, BUSINESS ADMINISTRATION) · 14 FIRST-LEVEL MASTER'S DISCIPLINES · 24 PROFESSIONAL MASTER'S DEGREES · APPLIED ECONOMICS AND BUSINESS ADMINISTRATION ARE CHONGQING FIRST-CLASS DISCIPLINES · 14 CHONGQING KEY DISCIPLINES · ENGINEERING, CHEMISTRY, MATERIALS SCIENCE AND ENVIRONMENT/ECOLOGY IN ESI TOP 1% / ENTRY AUTUMN 2027 · BACHELOR'S 4 YEARS · MASTER'S 2–3 YEARS (MBA 2 YEARS) · PHD 3–4 YEARS · CHINESE-TAUGHT (MBA IN ENGLISH) · PHD IN CHINESE AND ENGLISH / APPLICATION 1 MARCH – 30 MAY 2027 (BEIJING TIME) — SELF-FUNDED, CHONGQING MAYOR SCHOLARSHIP AND PRESIDENT SCHOLARSHIP ON THE SAME DATES / MASTER'S: BACHELOR'S DEGREE (SELF-FUNDED UNDER 40, MAYOR SCHOLARSHIP UNDER 35) · PHD: MASTER'S DEGREE (SELF-FUNDED UNDER 45, MAYOR SCHOLARSHIP UNDER 40) · BACHELOR'S AGED 18–45 / CHINESE-TAUGHT HSK LEVEL 5 180 · ENGLISH-TAUGHT IELTS 6.0 OR TOEFL 80 · NATIVE ENGLISH EXEMPT · CSCA REQUIRED FOR BACHELOR'S / REGISTRATION FEE 300 RMB (NON-REFUNDABLE) · TUITION BACHELOR'S 15,000, MASTER'S 25,000, MBA 30,000, CHINESE LANGUAGE 12,000 RMB A YEAR · DORMITORY SINGLE 5,000, DOUBLE 2,500 RMB A YEAR · INSURANCE 800 RMB A YEAR / CHONGQING MAYOR SCHOLARSHIP BACHELOR'S 25,000, MASTER'S 30,000, PHD 34,000 RMB A YEAR · PRESIDENT SCHOLARSHIP FULL, HALF OR ONE-THIRD TUITION WAIVER",
    "h1_zh": "重庆工商大学 2027 年国际学生本科·硕士·博士招生",
    "h1_en": "Chongqing Technology and Business University: 2027 International Bachelor's, Master's and PhD Admission",
    "sub_zh": "重庆南岸 · 1952 年 · 重庆市属唯一公办财经类本科高校 · 本科 4 年·硕士 2~3 年·博士 3~4 年 · 申请 2027-03-01 ~ 2027-05-30 · HSK 5 级 180 / IELTS 6.0·TOEFL 80 · 注册费 300 元 · 硕士学费 25,000 元/年 · 市长奖学金 硕士 30,000 元/年 · 校长奖学金",
    "sub_en": "Nan'an, Chongqing · since 1952 · the only municipal public finance-and-economics university in Chongqing · bachelor's 4 years, master's 2–3, PhD 3–4 · application 1 March – 30 May 2027 · HSK Level 5 180 / IELTS 6.0, TOEFL 80 · registration fee 300 RMB · master's tuition 25,000 RMB a year · Mayor Scholarship 30,000 RMB a year · President Scholarship",
    "desc_zh": "重庆工商大学 2027 年国际学生招生：2027 年 3 月 1 日至 5 月 30 日申请，本科 4 年、硕士 2~3 年、博士 3~4 年，2027 年秋季入学。中文授课 HSK 5 级 180，英文授课 IELTS 6.0 或 TOEFL 80。注册费 300 元，硕士学费 25,000 元/年。重庆市市长奖学金硕士 30,000 元/年，校长奖学金学费全免、半免或减免 1/3。",
    "desc_en": "Chongqing Technology and Business University 2027 international admissions: apply 1 March to 30 May 2027 for autumn 2027 entry; bachelor's 4 years, master's 2–3 years, PhD 3–4 years. Chinese-taught HSK Level 5 180; English-taught IELTS 6.0 or TOEFL 80. Registration fee 300 RMB; master's tuition 25,000 RMB a year. Chongqing Mayor Scholarship 30,000 RMB a year for master's; President Scholarship waives all, half or one-third of tuition.",
    "lead_zh": "**重庆工商大学（Chongqing Technology and Business University, CTBU）2027 年国际学生招生**。学校**1952 年**建校，2002 年渝州大学与重庆商学院合并为现体制，是**重庆市唯一的市属公办财经类本科高校**，国家「中西部高校基础能力建设工程」高校、重庆市国际人文特色高校。学校以经济学、管理学为主，涵盖经济学、管理学、文学、工学、法学、理学、艺术学、教育学；主校区在**重庆市南岸区学府大道 19 号**，另有华兰湖、茶园校区，3 个校区共 2,896 亩；19 个教学学院、76 个本科专业，全日制学生约 3.17 万人，教职工 2,406 人（专任教师 1,761 人）。**2024 年获批博士学位授予单位**，设**应用经济学、统计学、工商管理学 3 个一级学科博士点**，一级学科硕士点 14 个、硕士专业学位 24 个；应用经济学、工商管理学为重庆市一流学科，重庆市重点学科 14 个，工程、化学、材料科学、环境/生态学 4 个学科进入 ESI 全球前 1%。**2027 学年**招收**本科、硕士、博士**及汉语进修生，**申请期 2027 年 3 月 1 日至 5 月 30 日（北京时间）**，**2027 年 9 月秋季学期**入学，自费与重庆市市长奖学金、校长奖学金同期受理。**学制**：本科 4 年；硕士 2~3 年（MBA 2 年，多数专业 3 年）；博士 3~4 年。**授课语言**：本科、硕士为中文（MBA 为英文），博士开设中文与英文。**申请资格**：硕士须有学士学位或同等学历，自费 40 周岁以下、市长奖学金 35 周岁以下；博士须有硕士学位或同等学历，自费 45 周岁以下、市长奖学金 40 周岁以下。**语言**：中文授课 **HSK 5 级 180**；英文授课 **IELTS 6.0 或 TOEFL 80**，英语母语者免交英语成绩，前置学位为英文授课者可提交学校认可的英文授课证明替代。**博士**须提交研究计划，部分专业须导师或学院接收意见；**本科**须高中毕业以上学历、HSK 4 级 180（或 IELTS 6.0、TOEFL 80），并**必须提交 CSCA 成绩**。**流程**：网上申请 → 材料初审 → 笔试·面试 → 学院学术审核 → 学校最终审核 → 录取通知书与 JW202 → X1 签证。**费用**：注册费 300 元（不退）；学费本科 15,000 元、硕士 25,000 元、MBA 30,000 元、汉语进修 12,000 元（年）；宿舍 1 人间 5,000 元、2 人间 2,500 元（年），水电按实际用量另计；保险 800 元/年。**奖学金**：重庆市市长奖学金本科 25,000 元、硕士 30,000 元、博士 34,000 元（年）；校长奖学金分三等，一等学费全免、二等半免、三等减免 1/3；在校期间只能享受一种奖学金，两种奖学金不可兼得，已享受其他中国政府奖学金者不得申请。",
    "lead_en": "**Chongqing Technology and Business University (CTBU) 2027 international admissions**. Founded in **1952** and formed in 2002 by the merger of Yuzhou University and Chongqing Business College, CTBU is **the only municipal public finance-and-economics undergraduate university in Chongqing** and a national Central and Western University Basic Capacity Construction Project university. Economics and management lead, with economics, management, literature, engineering, law, science, arts and education; the main campus is at **19 Xuefu Avenue, Nan'an District, Chongqing**, with Hualanhu and Chayuan campuses — 3 campuses covering 2,896 mu. There are 19 teaching colleges and 76 undergraduate majors, about 31,700 full-time students and 2,406 staff (1,761 full-time teachers). **Approved for doctoral degree awards in 2024**, it has **3 first-level doctoral disciplines — Applied Economics, Statistics and Business Administration** — 14 first-level master's disciplines and 24 professional master's degrees; Applied Economics and Business Administration are Chongqing first-class disciplines, there are 14 Chongqing key disciplines, and Engineering, Chemistry, Materials Science and Environment/Ecology are in the ESI global top 1%. **For 2027** it admits **bachelor's, master's and PhD** students plus Chinese language students; **applications run from 1 March to 30 May 2027 (Beijing time)** for entry in the **autumn semester, September 2027**, with self-funded, Chongqing Mayor Scholarship and President Scholarship applications on the same dates. **Duration**: bachelor's 4 years; master's 2–3 years (MBA 2 years, most majors 3 years); PhD 3–4 years. **Teaching language**: Chinese for bachelor's and master's (MBA in English), Chinese and English for PhD. **Eligibility**: master's applicants need a bachelor's degree or equivalent, under 40 (self-funded) or under 35 (Mayor Scholarship); PhD applicants need a master's degree or equivalent, under 45 (self-funded) or under 40 (Mayor Scholarship). **Language**: Chinese-taught **HSK Level 5 180**; English-taught **IELTS 6.0 or TOEFL 80**; native English speakers are exempt and an English-taught prior degree certificate may substitute. **PhD** applicants submit a research plan, and some majors require the supervisor's or school's acceptance opinion. **Bachelor's** applicants need senior high school graduation or above, HSK Level 4 180 (or IELTS 6.0, TOEFL 80) and **must submit CSCA scores**. **Process**: online application → document review → written test and interview → school academic review → university final review → admission notice and JW202 → X1 visa. **Costs**: registration fee 300 RMB (non-refundable); tuition bachelor's 15,000, master's 25,000, MBA 30,000, Chinese language 12,000 RMB a year; dormitory single room 5,000, double room 2,500 RMB a year with water and electricity billed separately; insurance 800 RMB a year. **Scholarships**: Chongqing Mayor Scholarship 25,000 (bachelor's), 30,000 (master's), 34,000 (PhD) RMB a year; President Scholarship waives all, half or one-third of tuition; only one scholarship may be held at a time, the two cannot be combined, and holders of other Chinese government scholarships may not apply.",
    "tags_zh": [
        "2027 年秋季入学 · 本科 4 年 · 硕士 2~3 年（MBA 2 年）· 博士 3~4 年 · 中文授课（MBA 英文）· 博士中英文 · 申请 2027-03-01 ~ 2027-05-30 · 自费·市长奖学金·校长奖学金同期 · 材料初审 → 笔试·面试 → 学院学术审核 → 学校最终审核 → 录取通知书·JW202 → X1 签证",
        "硕士：学士学位（自费 40 岁以下·市长奖学金 35 岁以下）· 博士：硕士学位（自费 45 岁以下·市长奖学金 40 岁以下）· 本科：18~45 周岁（市长奖学金 25 岁以下）· 中文 HSK 5 级 180 · 英文 IELTS 6.0 或 TOEFL 80 · 英语母语免 · 英文授课学位可替代 · 博士研究计划·部分专业导师接收意见 · 本科 CSCA 必备",
        "材料 11 项：入学申请表 · 护照首页（有效期至入学年度之后）· 最高学历公证 · 成绩单 · 语言证明 · 学习·研究计划 1,000 字以上 · 推荐信 2 封 · 外国人体格检查表（6 个月内）· 无犯罪记录（6 个月内）· 简历 · 本科 CSCA 成绩",
        "注册费 300 元（不退）· 学费 本科 15,000 · 硕士 25,000 · MBA 30,000 · 汉语进修 12,000 元/年 · 宿舍 1 人间 5,000 · 2 人间 2,500 元/年 · 保险 800 元/年 · 重庆市市长奖学金 本科 25,000 · 硕士 30,000 · 博士 34,000 元/年 · 校长奖学金 全免 / 半免 / 1/3 减免 · 两种奖学金不可兼得",
    ],
    "tags_en": [
        "Entry autumn 2027 · bachelor's 4 years · master's 2–3 years (MBA 2) · PhD 3–4 years · Chinese-taught (MBA English) · PhD Chinese and English · application 1 March – 30 May 2027 · self-funded, Mayor and President scholarships on the same dates · document review → written test and interview → school academic review → university final review → admission notice and JW202 → X1 visa",
        "Master's: bachelor's degree (self-funded under 40, Mayor Scholarship under 35) · PhD: master's degree (self-funded under 45, Mayor Scholarship under 40) · bachelor's aged 18–45 (Mayor Scholarship under 25) · Chinese HSK Level 5 180 · English IELTS 6.0 or TOEFL 80 · native English exempt · English-taught degree may substitute · PhD research plan, some majors need supervisor acceptance · bachelor's CSCA required",
        "11 documents: application form · passport first page (valid beyond the entry year) · notarised highest degree certificate · transcripts · language certificate · study and research plan over 1,000 characters · 2 recommendation letters · Foreigner Physical Examination Form (within 6 months) · non-criminal record (within 6 months) · CV · bachelor's CSCA report",
        "Registration fee 300 RMB (non-refundable) · tuition bachelor's 15,000, master's 25,000, MBA 30,000, Chinese language 12,000 RMB a year · dormitory single 5,000, double 2,500 RMB a year · insurance 800 RMB a year · Chongqing Mayor Scholarship bachelor's 25,000, master's 30,000, PhD 34,000 RMB a year · President Scholarship full, half or one-third waiver · the two scholarships cannot be combined",
    ],
    "facts_zh": [
        ["学校", "**重庆工商大学（Chongqing Technology and Business University, CTBU）** · 重庆市南岸区学府大道 19 号（主校区）· 另有华兰湖·茶园校区 · 3 个校区 2,896 亩 · 1952 年建校 → 2002 年渝州大学与重庆商学院合并 · 重庆市唯一的市属公办财经类本科高校 · 国家「中西部高校基础能力建设工程」· 重庆市国际人文特色高校 · 19 个教学学院 · 76 个本科专业 · 全日制学生约 3.17 万人 · 教职工 2,406 人（专任教师 1,761 人）· 2024 年获批博士学位授予单位 · 一级学科博士点 3（应用经济学·统计学·工商管理学）· 一级学科硕士点 14 · 硕士专业学位 24 · 应用经济学·工商管理学 重庆市一流学科 · 重庆市重点学科 14 · 工程·化学·材料科学·环境/生态学 ESI 全球前 1% · 应用经济学 博士后科研流动站"],
        ["项目", "**2027 年国际学生招生** — 本科（4 年）· 硕士（2~3 年，MBA 2 年）· 博士（3~4 年）· 汉语进修（1 学期 / 1 年）· 2027 年 9 月秋季学期入学"],
        ["申请时间", "**申请 2027-03-01 ~ 2027-05-30（北京时间）** · 自费·重庆市市长奖学金·校长奖学金同期受理 · 流程：材料初审 → 笔试·面试 → 学院学术审核 → 学校最终审核 → 录取通知书·JW202 → X1 签证"],
        ["申请资格", "**硕士**：学士学位或同等学历 · 自费 40 周岁以下 · 市长奖学金 35 周岁以下 ／ **博士**：硕士学位或同等学历 · 自费 45 周岁以下 · 市长奖学金 40 周岁以下 ／ **本科**：高中毕业或同等学历 · 18~45 周岁（市长奖学金 25 周岁以下）· 必需 CSCA 成绩"],
        ["语言", "**中文授课 HSK 5 级 180 以上** · **英文授课 IELTS 6.0 或 TOEFL 80 以上** · 英语母语者免英语成绩 · 前置学位为英文授课者可提交学校认可的英文授课证明替代 · **博士**须提交研究计划，部分专业须导师或学院接收意见 · **本科** HSK 4 级 180（或 IELTS 6.0、TOEFL 80）"],
        ["申请材料", "**11 项**：① 入学申请表（在线填写后打印·签名）② 护照首页扫描件（有效期至入学年度之后；在华者附签证·居留许可·入境章页）③ 最高学历公证（在校生附预毕业证明或在校证明）④ 成绩单（自高中或本科阶段起，教务部门盖章并附评分标准说明）⑤ 语言能力证明（HSK 或 IELTS·TOEFL）⑥ 学习·研究计划（中文或英文，1,000 字以上）⑦ 推荐信 2 封 ⑧ 外国人体格检查表复印件（英文填写·6 个月内·附血液·心电图·胸部 X 光报告·医生和医院签名盖章）⑨ 无犯罪记录证明（申请前 6 个月内签发）⑩ 简历（艺术·设计专业附作品）⑪ 本科申请者：CSCA（来华留学生本科入学学业水平评价）成绩单"],
        ["费用", "**注册费 300 元（不退）** · 学费（年）**本科 15,000 元 · 硕士 25,000 元 · MBA 30,000 元 · 汉语进修 12,000 元** · 宿舍 **1 人间 5,000 元 · 2 人间 2,500 元/年**（水电按实际用量另计）· 保险 **800 元/年** · 宿舍由学校统一安排"],
        ["奖学金", "**重庆市市长奖学金** 本科 25,000 元 · 硕士 30,000 元 · 博士 34,000 元/年 · 申请截止 2027-05-30 · 不超过标准学制 · 本科须 25 岁以下并持 CSCA 成绩 · 硕士 35 岁以下 · 博士 40 岁以下 ／ **重庆工商大学校长奖学金** 学费减免三等：一等全免 · 二等半免 · 三等减免 1/3 · 截止 2027-05-30，等级写入录取通知书 ／ 在校期间只能享受一种奖学金，市长奖学金与校长奖学金不可兼得，已享受其他中国政府奖学金者不得申请 · 中国政府奖学金 B 类按另行通知申请"],
    ],
    "facts_en": [
        ["University", "**Chongqing Technology and Business University (CTBU)** · 19 Xuefu Avenue, Nan'an District, Chongqing (main campus) · Hualanhu and Chayuan campuses · 3 campuses, 2,896 mu · founded 1952 → merged in 2002 from Yuzhou University and Chongqing Business College · the only municipal public finance-and-economics undergraduate university in Chongqing · National Central and Western University Basic Capacity Construction Project · Chongqing International Humanities Characteristic University · 19 teaching colleges · 76 undergraduate majors · about 31,700 full-time students · 2,406 staff (1,761 full-time teachers) · approved for doctoral degree awards in 2024 · 3 first-level doctoral disciplines (Applied Economics, Statistics, Business Administration) · 14 first-level master's disciplines · 24 professional master's degrees · Applied Economics and Business Administration are Chongqing first-class disciplines · 14 Chongqing key disciplines · Engineering, Chemistry, Materials Science and Environment/Ecology in ESI top 1% · Applied Economics postdoctoral research station"],
        ["Programmes", "**2027 international admissions** — bachelor's (4 years) · master's (2–3 years, MBA 2 years) · PhD (3–4 years) · Chinese language (one semester or one year) · entry autumn semester, September 2027"],
        ["Timeline", "**Application 1 March – 30 May 2027 (Beijing time)** · self-funded, Chongqing Mayor Scholarship and President Scholarship on the same dates · process: document review → written test and interview → school academic review → university final review → admission notice and JW202 → X1 visa"],
        ["Eligibility", "**Master's**: bachelor's degree or equivalent · self-funded under 40 · Mayor Scholarship under 35 ／ **PhD**: master's degree or equivalent · self-funded under 45 · Mayor Scholarship under 40 ／ **Bachelor's**: senior high school graduation or equivalent · aged 18–45 (Mayor Scholarship under 25) · CSCA scores required"],
        ["Language", "**Chinese-taught HSK Level 5 at 180 or above** · **English-taught IELTS 6.0 or TOEFL 80 or above** · native English speakers exempt from English scores · an English-taught prior degree may substitute a certificate recognised by the university · **PhD** applicants submit a research plan, some majors require supervisor or school acceptance · **bachelor's** HSK Level 4 180 (or IELTS 6.0, TOEFL 80)"],
        ["Documents", "**11 items**: (1) application form (completed online, printed and signed) (2) passport first page scan (valid beyond the entry year; applicants in China add visa, residence permit and entry stamp pages) (3) notarised highest degree certificate (pre-graduation or enrolment certificate for current students) (4) transcripts from senior high school or bachelor's level, stamped by the academic office with grading scale notes (5) language certificate (HSK or IELTS, TOEFL) (6) study and research plan in Chinese or English, over 1,000 characters (7) 2 recommendation letters (8) Foreigner Physical Examination Form copy (in English, within 6 months, with blood, ECG and chest X-ray reports, doctor and hospital signatures) (9) non-criminal record certificate (issued within 6 months before application) (10) CV (portfolio for arts and design majors) (11) bachelor's applicants: CSCA report"],
        ["Costs", "**Registration fee 300 RMB (non-refundable)** · tuition a year **bachelor's 15,000, master's 25,000, MBA 30,000, Chinese language 12,000 RMB** · dormitory **single 5,000, double 2,500 RMB a year** (water and electricity billed separately) · insurance **800 RMB a year** · rooms allocated by the university"],
        ["Scholarships", "**Chongqing Mayor Scholarship** bachelor's 25,000, master's 30,000, PhD 34,000 RMB a year · deadline 30 May 2027 · within the standard study period · bachelor's applicants under 25 with CSCA scores · master's under 35 · PhD under 40 ／ **CTBU President Scholarship** three tuition-waiver grades: first class full waiver, second class half, third class one-third · deadline 30 May 2027, the grade is written on the admission notice ／ one scholarship only at a time, Mayor and President scholarships cannot be combined, holders of other Chinese government scholarships may not apply · Chinese Government Scholarship Type B per separate notice"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 年秋季入学 · 本科 4 年 · 硕士 2~3 年 · 博士 3~4 年 · 申请 2027-03-01 ~ 2027-05-30", "body": [
            _t(["项目", "2027 学年标准"], [
                ["招生类别", "本科 · 硕士 · 博士 · 汉语进修（2027 年 9 月秋季入学）"],
                ["申请期间", "2027 年 3 月 1 日 ~ 5 月 30 日（北京时间）"],
                ["申请渠道", "自费 · 重庆市市长奖学金 · 重庆工商大学校长奖学金同期受理"],
                ["学制", "本科 4 年 · 硕士 2~3 年（MBA 2 年，多数专业 3 年）· 博士 3~4 年 · 汉语进修 1 学期 / 1 年"],
                ["授课语言", "本科·硕士 中文（MBA 英文）· 博士 中文·英文"],
                ["申请方式", "学校国际学生网上申请系统在线申请"],
                ["选拔流程", "材料初审 → 笔试·面试 → 学院学术审核 → 学校最终审核 → 录取通知书·JW202 → X1 签证 → 按期注册"],
            ]),
            _p("硕士代表性专业为区域经济学、国际贸易学、财务管理、人力资源管理、旅游管理、MBA、管理科学与工程、企业管理、工程管理、传播学等；博士招收应用经济学、工商管理学、统计学、大数据统计与智能计算、产业经济学、数字经济、会计学、技术经济及管理、旅游管理等；本科设商务汉语、金融学、国际经济与贸易、工商管理、国际商务、人力资源管理、市场营销、物流管理、电子商务、旅游管理、酒店管理等 60 余个专业；汉语进修分初、中、高级，设口语·听力·阅读·写作·综合汉语，学制 1 学期或 1 年。"),
            _n("专业、授课语言与导师接收要求每年可能调整，最终以申请系统为准。"),
            _t(["类别", "代表性专业（例示）", "学制"], [
                ["硕士", "区域经济学 · 国际贸易学 · 财务管理 · 人力资源管理 · 旅游管理 · MBA · 管理科学与工程 · 企业管理 · 工程管理 · 传播学", "2~3 年"],
                ["博士", "应用经济学 · 工商管理学 · 统计学 · 大数据统计与智能计算 · 产业经济学 · 数字经济 · 会计学 · 技术经济及管理 · 旅游管理", "3~4 年"],
                ["本科", "经济·管理·文学·工学·法学·理学·艺术等 60 余个专业（商务汉语·金融学·国际经济与贸易·工商管理等）", "4 年"],
                ["汉语进修", "初级·中级·高级汉语，口语·听力·阅读·写作·综合汉语", "1 学期 / 1 年"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "硕士 学士学位·博士 硕士学位 · 中文 HSK 5 级 180 · 英文 IELTS 6.0 或 TOEFL 80 · 本科 CSCA 必备", "body": [
            _t(["项目", "2027 学年标准"], [
                ["硕士", "学士学位或同等学历 · 自费 40 周岁以下 · 市长奖学金 35 周岁以下"],
                ["博士", "硕士学位或同等学历 · 自费 45 周岁以下 · 市长奖学金 40 周岁以下"],
                ["中文授课", "HSK 5 级 180 分以上"],
                ["英文授课", "IELTS 6.0 或 TOEFL 80 分以上（英语母语者免英语成绩）"],
                ["替代证明", "前置学位以英文授课者，可用学校认可的英文授课证明替代"],
                ["博士追加", "提交研究计划 · 部分专业须导师或学院接收意见"],
                ["本科", "高中毕业或同等学历 · 18~45 周岁（市长奖学金 25 周岁以下）· HSK 4 级 180 或 IELTS 6.0 / TOEFL 80 · CSCA 成绩必备"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "11 项材料 — 学习·研究计划 1,000 字以上 · 推荐信 2 封 · 体检表 6 个月内 · 无犯罪记录 6 个月内 · 本科 CSCA", "body": [
            _p("在线填写入学申请表并打印签名，上传护照首页、最高学历公证、成绩单、语言能力证明。护照有效期须延续至入学年度之后；在华人员附签证、居留许可与入境章页。学习·研究计划用中文或英文撰写 1,000 字以上，推荐信 2 封。外国人体格检查表须 6 个月内英文填写，附血液、心电图、胸部 X 光报告，并经医生与医院签名盖章。无犯罪记录证明须在申请前 6 个月内签发。所有材料及译文须为中文或英文，其他语言须附公证翻译。"),
            _t(["序号", "提交材料（11 项）"], [
                ["1", "入学申请表 — 在线填写后打印·签名"],
                ["2", "护照首页扫描件 — 有效期至入学年度之后 · 在华者附签证·居留许可·入境章页"],
                ["3", "最高学历公证 — 在校生附预毕业证明或在校证明"],
                ["4", "成绩单 — 自高中或本科阶段起，教务部门盖章并附评分标准说明"],
                ["5", "语言能力证明 — HSK 成绩单或 IELTS·TOEFL 成绩单（按授课语言与层次提交）"],
                ["6", "学习·研究计划 — 中文或英文，1,000 字以上"],
                ["7", "推荐信 2 封"],
                ["8", "外国人体格检查表复印件 — 英文填写，6 个月内，附血液·心电图·胸部 X 光报告，医生·医院签名盖章"],
                ["9", "无犯罪记录证明 — 申请前 6 个月内签发"],
                ["10", "简历 — 艺术·设计专业附个人作品"],
                ["11", "仅本科申请者：CSCA（来华留学生本科入学学业水平评价）成绩单"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "网上申请 → 材料初审 → 笔试·面试 → 学院学术审核 → 学校最终审核 → 录取通知书·JW202 → X1 签证", "body": [
            _p("在学校国际学生网上申请系统完成申请，2027 年 3 月 1 日至 5 月 30 日（北京时间）受理；自费、重庆市市长奖学金、校长奖学金同期申请。材料初审通过后参加笔试与面试，再经学院学术审核与学校最终审核，确定奖学金等级后签发录取通知书与《外国留学人员来华签证申请表》（JW202），录取者办理 X1 学习签证并在规定时间注册。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "注册费 300 元 · 硕士学费 25,000 元/年 · 宿舍 2 人间 2,500 元/年 · 保险 800 元/年", "body": [
            _t(["项目", "2027 学年标准"], [
                ["注册费（申请费）", "300 元（不退）"],
                ["本科学费", "15,000 元/年"],
                ["硕士学费", "25,000 元/年"],
                ["MBA 学费", "30,000 元/年"],
                ["汉语进修学费", "12,000 元/年"],
                ["宿舍", "1 人间 5,000 元/年 · 2 人间 2,500 元/年（水电按实际用量另计）"],
                ["保险", "800 元/年"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "重庆市市长奖学金 硕士 30,000·博士 34,000 元/年 · 校长奖学金 学费全免 / 半免 / 1/3 减免 · 两者不可兼得", "body": [
            _t(["奖学金", "2027 学年标准"], [
                ["重庆市市长奖学金（本科）", "25,000 元/年 — 25 周岁以下，须 CSCA 成绩"],
                ["重庆市市长奖学金（硕士）", "30,000 元/年 — 学士学位，35 周岁以下"],
                ["重庆市市长奖学金（博士）", "34,000 元/年 — 硕士学位，40 周岁以下"],
                ["重庆工商大学校长奖学金", "学费减免三等 — 一等全免 · 二等半免 · 三等减免 1/3"],
                ["申请截止", "2027 年 5 月 30 日（北京时间）— 自费与两项奖学金同期申请"],
                ["不重复规定", "在校期间仅享受一种奖学金 · 市长奖学金与校长奖学金不可兼得"],
                ["中国政府奖学金", "CSC B 类按另行通知申请"],
            ]),
            _n("市长奖学金资助期限不超过标准学制；校长奖学金等级写入录取通知书。已享受其他中国政府奖学金者不得申请市长奖学金或校长奖学金。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1952 年建校 · 重庆市属唯一公办财经类本科高校 · 3 个校区 2,896 亩 · 19 个教学学院 76 个本科专业", "body": [
            _t(["项目", "重庆工商大学（CTBU）"], [
                ["位置", "重庆市南岸区学府大道 19 号（南岸校区，主校区）— 华兰湖·茶园校区另设"],
                ["沿革", "1952 年建校 → 2002 年渝州大学与重庆商学院合并为现体制"],
                ["地位", "重庆市唯一的市属公办财经类本科高校 · 国家「中西部高校基础能力建设工程」· 重庆市国际人文特色高校"],
                ["规模", "3 个校区 2,896 亩 · 19 个教学学院 · 76 个本科专业 · 全日制学生约 3.17 万人 · 教职工 2,406 人（专任教师 1,761 人）"],
                ["学位点", "2024 年获批博士学位授予单位 · 一级学科博士点 3（应用经济学·统计学·工商管理学）· 一级学科硕士点 14 · 硕士专业学位 24"],
                ["学科", "应用经济学·工商管理学 重庆市一流学科 · 重庆市重点学科 14 · 工程·化学·材料科学·环境/生态学 ESI 全球前 1%"],
                ["特色", "应用经济学·工商管理学 全国学科评估列重庆市第 1、2 位 · 应用经济学 博士后科研流动站"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "Entry autumn 2027 · bachelor's 4 years · master's 2–3 · PhD 3–4 · application 1 March – 30 May 2027", "body": [
            _t(["Item", "2027 standard"], [
                ["Levels", "Bachelor's · master's · PhD · Chinese language (entry autumn 2027, September)"],
                ["Application period", "1 March – 30 May 2027 (Beijing time)"],
                ["Channels", "Self-funded, Chongqing Mayor Scholarship and CTBU President Scholarship on the same dates"],
                ["Duration", "Bachelor's 4 years · master's 2–3 years (MBA 2, most majors 3) · PhD 3–4 years · Chinese language 1 semester or 1 year"],
                ["Teaching language", "Bachelor's and master's Chinese (MBA English) · PhD Chinese and English"],
                ["Application method", "University online application system for international students"],
                ["Process", "document review → written test and interview → school academic review → university final review → admission notice and JW202 → X1 visa → registration on time"],
            ]),
            _p("Representative master's majors are regional economics, international trade, financial management, human resource management, tourism management, MBA, management science and engineering, business administration, engineering management and communication studies. PhD majors include applied economics, business administration, statistics, big data statistics and intelligent computing, industrial economics, digital economics, accounting, technology economics and management, and tourism management. The bachelor's programme offers more than 60 majors including business Chinese, finance, international economics and trade, business administration, international business, human resource management, marketing, logistics management, e-commerce, tourism management and hotel management. Chinese language study runs at beginner, intermediate and advanced levels with speaking, listening, reading, writing and comprehensive Chinese, for one semester or one year."),
            _n("Majors, teaching language and supervisor acceptance may be adjusted each year; confirm in the application system."),
            _t(["Level", "Representative majors (examples)", "Duration"], [
                ["Master's", "regional economics · international trade · financial management · human resource management · tourism management · MBA · management science and engineering · business administration · engineering management · communication studies", "2–3 years"],
                ["PhD", "applied economics · business administration · statistics · big data statistics and intelligent computing · industrial economics · digital economics · accounting · technology economics and management · tourism management", "3–4 years"],
                ["Bachelor's", "more than 60 majors in economics, management, literature, engineering, law, science and arts (business Chinese, finance, international economics and trade, business administration and others)", "4 years"],
                ["Chinese language", "beginner, intermediate and advanced Chinese; speaking, listening, reading, writing, comprehensive Chinese", "1 semester / 1 year"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Master's: bachelor's degree · PhD: master's degree · Chinese HSK Level 5 180 · English IELTS 6.0 or TOEFL 80 · CSCA required for bachelor's", "body": [
            _t(["Item", "2027 standard"], [
                ["Master's", "Bachelor's degree or equivalent · self-funded under 40 · Mayor Scholarship under 35"],
                ["PhD", "Master's degree or equivalent · self-funded under 45 · Mayor Scholarship under 40"],
                ["Chinese-taught", "HSK Level 5 at 180 or above"],
                ["English-taught", "IELTS 6.0 or TOEFL 80 or above (native English speakers exempt)"],
                ["Substitute proof", "An English-taught prior degree may be substituted by a certificate recognised by the university"],
                ["PhD additional", "Research plan required · some majors need supervisor or school acceptance"],
                ["Bachelor's", "Senior high school graduation or equivalent · aged 18–45 (Mayor Scholarship under 25) · HSK Level 4 180 or IELTS 6.0 / TOEFL 80 · CSCA scores required"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "11 documents — study and research plan over 1,000 characters · 2 recommendation letters · medical form within 6 months · non-criminal record within 6 months · CSCA for bachelor's", "body": [
            _p("Complete the application form online, print and sign it, and upload the passport first page, notarised highest degree certificate, transcripts and language certificate. The passport must remain valid beyond the entry year; applicants in China add visa, residence permit and entry stamp pages. The study and research plan is written in Chinese or English in over 1,000 characters, with 2 recommendation letters. The Foreigner Physical Examination Form must be completed in English within 6 months with blood, ECG and chest X-ray reports and doctor and hospital signatures. The non-criminal record certificate is issued within 6 months before application. All documents and translations must be in Chinese or English; other languages need notarised translations."),
            _t(["No.", "Documents (11)"], [
                ["1", "Application form — completed online, printed and signed"],
                ["2", "Passport first page scan — valid beyond the entry year; applicants in China add visa, residence permit and entry stamp pages"],
                ["3", "Notarised highest degree certificate — pre-graduation or enrolment certificate for current students"],
                ["4", "Transcripts — from senior high school or bachelor's level, stamped by the academic office with grading scale notes"],
                ["5", "Language certificate — HSK report or IELTS, TOEFL report (per teaching language and level)"],
                ["6", "Study and research plan — Chinese or English, over 1,000 characters"],
                ["7", "2 recommendation letters"],
                ["8", "Foreigner Physical Examination Form copy — in English, within 6 months, with blood, ECG and chest X-ray reports, doctor and hospital signatures"],
                ["9", "Non-criminal record certificate — issued within 6 months before application"],
                ["10", "CV — portfolio for arts and design majors"],
                ["11", "Bachelor's applicants only: CSCA report"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Online application → document review → written test and interview → school academic review → university final review → admission notice and JW202 → X1 visa", "body": [
            _p("Apply through the university online application system for international students between 1 March and 30 May 2027 (Beijing time); self-funded, Mayor Scholarship and President Scholarship applications are made together. After the document review, applicants take a written test and interview, then pass school academic review and university final review; the scholarship grade is set and the admission notice and JW202 visa application form are issued. Admitted students obtain an X1 study visa and register on time."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Registration fee 300 RMB · master's tuition 25,000 RMB a year · double room 2,500 RMB a year · insurance 800 RMB a year", "body": [
            _t(["Item", "2027 standard"], [
                ["Registration (application) fee", "300 RMB (non-refundable)"],
                ["Bachelor's tuition", "15,000 RMB a year"],
                ["Master's tuition", "25,000 RMB a year"],
                ["MBA tuition", "30,000 RMB a year"],
                ["Chinese language tuition", "12,000 RMB a year"],
                ["Dormitory", "single 5,000 RMB a year · double 2,500 RMB a year (water and electricity billed separately)"],
                ["Insurance", "800 RMB a year"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chongqing Mayor Scholarship master's 30,000, PhD 34,000 RMB a year · President Scholarship full, half or one-third waiver · cannot be combined", "body": [
            _t(["Scholarship", "2027 standard"], [
                ["Chongqing Mayor Scholarship (bachelor's)", "25,000 RMB a year — under 25, CSCA scores required"],
                ["Chongqing Mayor Scholarship (master's)", "30,000 RMB a year — bachelor's degree, under 35"],
                ["Chongqing Mayor Scholarship (PhD)", "34,000 RMB a year — master's degree, under 40"],
                ["CTBU President Scholarship", "three tuition-waiver grades — first class full waiver, second half, third one-third"],
                ["Deadline", "30 May 2027 (Beijing time) — self-funded and both scholarships applied for together"],
                ["No duplication", "one scholarship only at a time · Mayor and President scholarships cannot be combined"],
                ["Chinese Government Scholarship", "CSC Type B per separate notice"],
            ]),
            _n("The Mayor Scholarship runs within the standard study period; the President Scholarship grade is written on the admission notice. Holders of other Chinese government scholarships may not apply for the Mayor or President Scholarship."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1952 · the only municipal public finance-and-economics university in Chongqing · 3 campuses, 2,896 mu · 19 teaching colleges, 76 undergraduate majors", "body": [
            _t(["Item", "Chongqing Technology and Business University (CTBU)"], [
                ["Location", "19 Xuefu Avenue, Nan'an District, Chongqing (Nan'an main campus) — Hualanhu and Chayuan campuses"],
                ["History", "founded 1952 → merged in 2002 from Yuzhou University and Chongqing Business College"],
                ["Standing", "the only municipal public finance-and-economics undergraduate university in Chongqing · National Central and Western University Basic Capacity Construction Project · Chongqing International Humanities Characteristic University"],
                ["Size", "3 campuses, 2,896 mu · 19 teaching colleges · 76 undergraduate majors · about 31,700 full-time students · 2,406 staff (1,761 full-time teachers)"],
                ["Degrees", "approved for doctoral degree awards in 2024 · 3 first-level doctoral disciplines (Applied Economics, Statistics, Business Administration) · 14 first-level master's disciplines · 24 professional master's degrees"],
                ["Disciplines", "Applied Economics and Business Administration are Chongqing first-class disciplines · 14 Chongqing key disciplines · Engineering, Chemistry, Materials Science and Environment/Ecology in ESI top 1%"],
                ["Distinction", "Applied Economics and Business Administration rank 1st and 2nd in Chongqing in the national discipline evaluation · Applied Economics postdoctoral research station"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/210", "label_zh": "다음 카페 요강 글 (V6Iw/210)", "label_en": "Cafe post (V6Iw/210)", "kind": "cafe"},
    ],
}


CQUPT = {
    "slug": "cqupt-grad-2027",
    "cat": "grad",
    "order": 211,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/211",
    "checked": "2026. 12. 29",
    "title_zh": "重庆邮电大学 2027-2028 年国际学生硕士·博士招生 — 自费 5 月 30 日截止，CSC 高水平 2 月 15 日（机构代码 10617），硕士学费 20,000 元/年，HSK 5 级 / IELTS 6.0·TOEFL 75",
    "title_en": "Chongqing University of Posts and Telecommunications 2027-2028 International Master's and PhD Admission — self-funded deadline 30 May 2027, CSC High-Level 15 February (agency code 10617), master's tuition 20,000 RMB a year, HSK Level 5 / IELTS 6.0, TOEFL 75",
    "crumb_zh": "重庆邮电大学 国际学生硕士·博士（2027-2028）",
    "crumb_en": "Chongqing University of Posts and Telecommunications — International Master's and PhD (2027-2028)",
    "eyebrow_zh": "重庆·南岸（崇文路 2 号，南山脚下，占地 3,800 亩）· 1950 年发端 → 1959 年重庆邮电学院 → 2006 年重庆邮电大学 → 2013 年博士学位授予单位 · 工业和信息化部与重庆市共建 · 中国四大邮电高校之一 · 「中国信息通信人才的摇篮」· 17 个学院 · 本科专业 60 余个 · 在校生 3 万余人（研究生 7,700 余人）· 教职工 2,100 余人 · 一级学科博士点 4 · 博士专业学位 1 · 一级学科硕士点 21 · 硕士专业学位 28 · 博士后流动站 2·工作站 10 · 工程·计算机科学·材料科学·化学 ESI 全球前 1%（计算机科学 1.62‰·工程 1.82‰）· 国家级一流本科专业 17 · 国家级特色专业 5 / 2027 年秋季（9 月）入学 · 硕士 3 年 · 博士 4 年 · 全日制 · 中文·英文授课 / 自费 2027-05-30 · CSC 高水平（B 类）2027-02-15 机构代码 10617 · 其他 CSC B 类 2027-03-30 · 市长·校长奖学金 2027-04-30 / 硕士 学士学位·35 岁以下 · 博士 硕士学位·40 岁以下 · 中文 HSK 5 级 · 英文 IELTS 6.0 或 TOEFL 75 / 注册费 400 元 · 学费 本科 15,000 · 硕士 20,000 · 博士 30,000 元/年 · 宿舍 普通房间约 5,000 · 2 人间套房约 6,700 · 单人 约 10,000 元/年 / 中国政府奖学金高水平（B 类）生活费 硕士 3,000·博士 3,500 元/月 · 重庆市市长奖学金 硕士 30,000·博士 35,000 元/年 · 校长奖学金 一等 10,000·二等 8,000 元/年",
    "eyebrow_en": "NAN'AN, CHONGQING (2 CHONGWEN ROAD, AT THE FOOT OF NANSHAN, 3,800 MU) · ORIGIN 1950 → 1959 CHONGQING INSTITUTE OF POSTS AND TELECOMMUNICATIONS → 2006 CQUPT → 2013 DOCTORAL DEGREE AWARD UNIT · CO-BUILT BY THE MINISTRY OF INDUSTRY AND INFORMATION TECHNOLOGY AND CHONGQING MUNICIPALITY · ONE OF CHINA'S FOUR GREAT POSTS AND TELECOMMUNICATIONS UNIVERSITIES · 'CRADLE OF CHINA'S INFORMATION AND COMMUNICATION TALENT' · 17 COLLEGES · 60+ UNDERGRADUATE MAJORS · 30,000+ STUDENTS (7,700+ GRADUATE) · 2,100+ STAFF · 4 FIRST-LEVEL DOCTORAL DISCIPLINES · 1 PROFESSIONAL DOCTORATE · 21 FIRST-LEVEL MASTER'S DISCIPLINES · 28 PROFESSIONAL MASTER'S DEGREES · 2 POSTDOCTORAL STATIONS, 10 WORKSTATIONS · ENGINEERING, COMPUTER SCIENCE, MATERIALS SCIENCE AND CHEMISTRY IN ESI TOP 1% (COMPUTER SCIENCE 1.62‰, ENGINEERING 1.82‰) · 17 NATIONAL FIRST-CLASS UNDERGRADUATE MAJORS · 5 NATIONAL CHARACTERISTIC MAJORS / ENTRY AUTUMN (SEPTEMBER) 2027 · MASTER'S 3 YEARS · PHD 4 YEARS · FULL-TIME · CHINESE AND ENGLISH TAUGHT / SELF-FUNDED 30 MAY 2027 · CSC HIGH-LEVEL (TYPE B) 15 FEBRUARY 2027 AGENCY CODE 10617 · OTHER CSC TYPE B 30 MARCH 2027 · MAYOR AND PRESIDENT SCHOLARSHIPS 30 APRIL 2027 / MASTER'S: BACHELOR'S DEGREE, UNDER 35 · PHD: MASTER'S DEGREE, UNDER 40 · CHINESE HSK LEVEL 5 · ENGLISH IELTS 6.0 OR TOEFL 75 / REGISTRATION FEE 400 RMB · TUITION BACHELOR'S 15,000, MASTER'S 20,000, PHD 30,000 RMB A YEAR · DORMITORY SHARED ABOUT 5,000, TWIN SUITE ABOUT 6,700, SINGLE ABOUT 10,000 RMB A YEAR / CSC HIGH-LEVEL (TYPE B) STIPEND MASTER'S 3,000, PHD 3,500 RMB A MONTH · CHONGQING MAYOR SCHOLARSHIP MASTER'S 30,000, PHD 35,000 RMB A YEAR · PRESIDENT SCHOLARSHIP FIRST CLASS 10,000, SECOND 8,000 RMB A YEAR",
    "h1_zh": "重庆邮电大学 2027-2028 年国际学生硕士·博士招生",
    "h1_en": "Chongqing University of Posts and Telecommunications: 2027-2028 International Master's and PhD Admission",
    "sub_zh": "重庆南岸 · 1950 年 · 工信部与重庆市共建 · 中国四大邮电高校之一 · 硕士 3 年·博士 4 年 · 自费 2027-05-30 · CSC 高水平 2027-02-15（10617）· 市长·校长奖学金 2027-04-30 · HSK 5 级 / IELTS 6.0·TOEFL 75 · 硕士学费 20,000 元/年",
    "sub_en": "Nan'an, Chongqing · since 1950 · co-built by MIIT and Chongqing · one of China's four great posts and telecom universities · master's 3 years, PhD 4 · self-funded deadline 30 May 2027 · CSC High-Level 15 February 2027 (10617) · Mayor and President scholarships 30 April 2027 · HSK Level 5 / IELTS 6.0, TOEFL 75 · master's tuition 20,000 RMB a year",
    "desc_zh": "重庆邮电大学 2027-2028 年国际学生硕士·博士招生：自费 2027 年 5 月 30 日截止，中国政府奖学金高水平（B 类）2 月 15 日截止（机构代码 10617），市长·校长奖学金 4 月 30 日截止。硕士 3 年、博士 4 年，中文 HSK 5 级，英文 IELTS 6.0 或 TOEFL 75。注册费 400 元，硕士学费 20,000 元/年。",
    "desc_en": "Chongqing University of Posts and Telecommunications 2027-2028 international master's and PhD admission: self-funded deadline 30 May 2027, CSC High-Level (Type B) 15 February (agency code 10617), Mayor and President scholarships 30 April. Master's 3 years, PhD 4 years; Chinese HSK Level 5, English IELTS 6.0 or TOEFL 75. Registration fee 400 RMB; master's tuition 20,000 RMB a year.",
    "lead_zh": "**重庆邮电大学（Chongqing University of Posts and Telecommunications, CQUPT）2027-2028 学年国际学生硕士·博士招生**。学校**1950 年**发端于交通部邮政总局旧地的邮政人员训练班，1959 年成立重庆邮电学院，2006 年定名重庆邮电大学，2013 年成为博士学位授予单位；2000 年由信息产业部下划重庆市管理，现由**工业和信息化部与重庆市共建**，是中国**四大邮电高校**之一。学校位于**重庆市南岸区崇文路 2 号**，占地 3,800 亩，设 17 个学院、本科专业 60 余个，在校生 3 万余人（研究生 7,700 余人），教职工 2,100 余人；一级学科博士点 4 个、博士专业学位 1 个、一级学科硕士点 21 个、硕士专业学位 28 个，博士后流动站 2 个、工作站 10 个；工程、计算机科学、材料科学、化学 4 个学科进入 ESI 全球前 1%（计算机科学 1.62‰、工程 1.82‰）。**2027-2028 学年**招收**硕士（3 年）与博士（4 年）**，**2027 年 9 月秋季学期**入学，全日制，中文·英文授课。**时间**：自费（本科·硕士·博士）**2027 年 5 月 30 日**截止；**中国政府奖学金高水平（B 类）2027 年 2 月 15 日**（机构代码 **10617**）；其他 CSC B 类 2027 年 3 月 30 日；重庆市市长奖学金与重庆邮电大学校长奖学金 2027 年 4 月 30 日。**资格**：非中国国籍、身心健康；硕士需学士学位或同等学历、35 岁以下；博士需硕士学位或同等学历、40 岁以下。**语言**：中文授课 **HSK 5 级**以上；英文授课 **IELTS 6.0 或 TOEFL 75** 以上（学校认可的其他英语成绩亦可）。**研究计划**：硕士 1,000 字以上、博士 1,500 字以上，含研究标题、研究简介、文献综述、研究方法与参考文献。**流程**：网上申请 → 材料审核与资格·学术评审 → 面试或笔试 → 邮件通知录取 → 录取通知书与签证申请表。**费用**：注册费 400 元；学费本科 15,000 元、硕士 20,000 元、博士 30,000 元（年）；宿舍普通房间约 5,000 元、2 人间套房约 6,700 元、单人 间（硕士·博士）约 10,000 元（年）；保险另行投保。**奖学金**：中国政府奖学金高水平（B 类，机构代码 10617，2 月 15 日截止）免学费·宿舍·保险，生活费硕士每月 3,000 元、博士每月 3,500 元；重庆市市长奖学金硕士 30,000 元、博士 35,000 元（年，最高 3 年·4 年）；校长奖学金一等 10,000 元、二等 8,000 元（年）。",
    "lead_en": "**Chongqing University of Posts and Telecommunications (CQUPT) 2027-2028 international master's and PhD admissions**. The university began in **1950** as a postal staff training class on the former site of the Ministry of Communications postal administration, became the Chongqing Institute of Posts and Telecommunications in 1959, took its present name in 2006 and became a doctoral degree-awarding institution in 2013; it is now **co-built by the Ministry of Industry and Information Technology and Chongqing Municipality** and is one of China's **four great posts and telecommunications universities**. It is at **2 Chongwen Road, Nan'an District, Chongqing**, covering 3,800 mu, with 17 colleges, more than 60 undergraduate majors, over 30,000 students (7,700+ graduate) and 2,100+ staff; it has 4 first-level doctoral disciplines, 1 professional doctorate, 21 first-level master's disciplines, 28 professional master's degrees, 2 postdoctoral stations and 10 workstations, and Engineering, Computer Science, Materials Science and Chemistry are in the ESI global top 1% (Computer Science 1.62‰, Engineering 1.82‰). **For 2027-2028** it admits **master's (3 years) and PhD (4 years)** students for entry in **September 2027**, full-time, taught in Chinese and English. **Dates**: self-funded (bachelor's, master's, PhD) **30 May 2027**; **Chinese Government Scholarship High-Level (Type B) 15 February 2027** (agency code **10617**); other CSC Type B 30 March 2027; Chongqing Mayor Scholarship and CQUPT President Scholarship 30 April 2027. **Eligibility**: non-Chinese nationals, physically and mentally healthy; master's requires a bachelor's degree or equivalent and under 35; PhD requires a master's degree or equivalent and under 40. **Language**: Chinese-taught **HSK Level 5** or above; English-taught **IELTS 6.0 or TOEFL 75** or above (other English scores accepted by the university are also accepted). **Research plan**: master's 1,000+ characters, PhD 1,500+ characters, covering the research title, introduction, literature review, methods and references. **Process**: online application → document review and qualification and academic assessment → interview or written test → admission notified by email → admission notice and visa application form. **Costs**: registration fee 400 RMB; tuition bachelor's 15,000, master's 20,000, PhD 30,000 RMB a year; dormitory shared room about 5,000, twin suite about 6,700, single room (master's and PhD) about 10,000 RMB a year; insurance taken out separately. **Scholarships**: Chinese Government Scholarship High-Level (Type B, agency code 10617, deadline 15 February) waives tuition, dormitory and insurance with a monthly stipend of 3,000 RMB (master's) or 3,500 RMB (PhD); Chongqing Mayor Scholarship 30,000 RMB (master's) or 35,000 RMB (PhD) a year, up to 3 or 4 years; President Scholarship first class 10,000 RMB and second class 8,000 RMB a year.",
    "tags_zh": [
        "2027 年秋季（9 月）入学 · 硕士 3 年 · 博士 4 年 · 全日制 · 中文·英文授课 · 自费截止 2027-05-30 · CSC 高水平（B 类）2027-02-15 机构代码 10617 · 其他 CSC B 类 2027-03-30 · 重庆市市长奖学金·校长奖学金 2027-04-30 · 网上申请 → 材料审核 → 面试或笔试 → 邮件通知 → 录取通知书·签证申请表",
        "非中国国籍 · 身心健康 · 硕士：学士学位或同等学历·35 岁以下 · 博士：硕士学位或同等学历·40 岁以下 · 中文授课 HSK 5 级 · 英文授课 IELTS 6.0 或 TOEFL 75 以上 · 研究计划：硕士 1,000 字以上·博士 1,500 字以上（标题·简介·文献·方法·参考文献）· 学习计划",
        "材料 11 项：护照与照片 · 最高学历公证 · 成绩单（学士及硕士阶段）· 研究计划 · 学习计划 · 推荐信 2 封 · 语言证明 · 外国人体格检查表（6 个月）· 无犯罪记录 · 经济担保 · 其他（获奖·论文）",
        "注册费 400 元 · 学费 本科 15,000 · 硕士 20,000 · 博士 30,000 元/年 · 宿舍 普通房间约 5,000·2 人间套房约 6,700·单人 约 10,000 元/年 · 保险另计 · 中国政府奖学金高水平（B 类）免学费·宿舍·保险 + 生活费 硕士 3,000·博士 3,500 元/月 · 重庆市市长奖学金 硕士 30,000·博士 35,000 元/年 · 校长奖学金 一等 10,000·二等 8,000 元/年",
    ],
    "tags_en": [
        "Entry autumn (September) 2027 · master's 3 years · PhD 4 years · full-time · Chinese and English taught · self-funded deadline 30 May 2027 · CSC High-Level (Type B) 15 February 2027 agency code 10617 · other CSC Type B 30 March 2027 · Chongqing Mayor and President scholarships 30 April 2027 · online application → document review → interview or written test → email notification → admission notice and visa form",
        "Non-Chinese nationality · physically and mentally healthy · master's: bachelor's degree or equivalent, under 35 · PhD: master's degree or equivalent, under 40 · Chinese-taught HSK Level 5 · English-taught IELTS 6.0 or TOEFL 75 or above · research plan master's 1,000+ characters, PhD 1,500+ (title, introduction, literature, methods, references) · study plan",
        "11 documents: passport and photo · notarised highest degree · transcripts (bachelor's and master's) · research plan · study plan · 2 recommendation letters · language certificate · Foreigner Physical Examination Form (6 months) · non-criminal record · financial guarantee · others (awards, papers)",
        "Registration fee 400 RMB · tuition bachelor's 15,000, master's 20,000, PhD 30,000 RMB a year · dormitory shared about 5,000, twin suite about 6,700, single about 10,000 RMB a year · insurance separate · CSC High-Level (Type B) waives tuition, dormitory and insurance plus stipend master's 3,000, PhD 3,500 RMB a month · Chongqing Mayor Scholarship master's 30,000, PhD 35,000 RMB a year · President Scholarship first class 10,000, second 8,000 RMB a year",
    ],
    "facts_zh": [
        ["学校", "**重庆邮电大学（Chongqing University of Posts and Telecommunications, CQUPT）** · 重庆市南岸区崇文路 2 号 — 南山脚下，占地 3,800 亩 · 1950 年发端 → 1959 年重庆邮电学院 → 2006 年重庆邮电大学 → 2013 年博士学位授予单位 · 工业和信息化部与重庆市共建 · 中国四大邮电高校之一 · 「中国信息通信人才的摇篮」· 17 个学院 · 本科专业 60 余个 · 在校生 3 万余人（研究生 7,700 余人）· 教职工 2,100 余人 · 一级学科博士点 4 · 博士专业学位 1 · 一级学科硕士点 21 · 硕士专业学位 28 · 博士后流动站 2·工作站 10 · 工程·计算机科学·材料科学·化学 ESI 全球前 1%（计算机科学 1.62‰·工程 1.82‰）· 国家级一流本科专业 17 · 国家级特色专业 5 · 重庆市一流学科 2 · 重庆市重点学科 16"],
        ["项目", "**2027-2028 学年国际学生硕士·博士** — 2027 年秋季（9 月）入学 · 硕士 3 年 · 博士 4 年 · 全日制 · 中文·英文授课"],
        ["申请时间", "**自费 2027-05-30 截止**（本科·硕士·博士）· **中国政府奖学金高水平（B 类）2027-02-15 截止 · 机构代码 10617** · 其他 CSC B 类 2027-03-30 · **重庆市市长奖学金·校长奖学金 2027-04-30** · 网上申请 → 材料审核·资格与学术评审 → 面试或笔试 → 邮件通知 → 录取通知书·签证申请表"],
        ["申请资格", "非中国国籍 · 身心健康 · **硕士**：学士学位或同等学历 · 35 岁以下 · **博士**：硕士学位或同等学历 · 40 岁以下 · **本科参考**：高中毕业 · 18~25 岁 · 中文 HSK 4 级 / 英文 IELTS 5.5·TOEFL 70 · CSCA 成绩"],
        ["语言", "**中文授课 HSK 5 级**以上 · **英文授课 IELTS 6.0 或 TOEFL 75** 以上（学校认可的其他英语成绩可）· 中文授课申请者中经学校认可的中文进修结业者可以证明替代 · **研究计划**：硕士 1,000 字以上 · 博士 1,500 字以上（研究标题·简介·文献综述·研究方法·参考文献）· **学习计划**：在校学习目标与计划"],
        ["申请材料", "**11 项**：① 护照复印件与护照照片（有效期至入学期间之后）② 最高学历公证（在校生附预毕业证明或在校证明）③ 成绩单（学士阶段；博士含硕士阶段，教务部门盖章，非中英文附公证翻译）④ 研究计划（中文或英文，硕士 1,000 字以上·博士 1,500 字以上）⑤ 学习计划（中文或英文）⑥ 推荐信 2 封（教授或副教授）⑦ 语言能力证明（HSK 或 IELTS·TOEFL 或相应语言结业证明）⑧ 外国人体格检查表（6 个月有效，项目齐全，医生·医院签名盖章）⑨ 无犯罪记录证明 ⑩ 经济担保材料（自费申请者本人或担保人的资金证明）⑪ 其他（获奖证明·发表论文等）"],
        ["费用", "**注册费 400 元** · 学费（年）**本科 15,000 元 · 硕士 20,000 元 · 博士 30,000 元** · 宿舍 **普通房间约 5,000 元 · 2 人间套房约 6,700 元 · 单人 间（硕士·博士）约 10,000 元/年** · 保险另行投保"],
        ["奖学金", "**中国政府奖学金高水平（B 类）** 机构代码 10617 · 2027-02-15 截止 — 学费·宿舍·保险免 + 生活费 硕士 月 3,000 元·博士 月 3,500 元 / **重庆市市长奖学金** 硕士 30,000 元/年（最高 3 年）· 博士 35,000 元/年（最高 4 年）· 2027-04-30 截止 / **重庆邮电大学校长奖学金** 一等 10,000 元/年 · 二等 8,000 元/年 · 2027-04-30 截止 / 其他 CSC B 类 2027-03-30 截止"],
    ],
    "facts_en": [
        ["University", "**Chongqing University of Posts and Telecommunications (CQUPT)** · 2 Chongwen Road, Nan'an District, Chongqing — at the foot of Nanshan, 3,800 mu · origin 1950 → 1959 Chongqing Institute of Posts and Telecommunications → 2006 CQUPT → 2013 doctoral degree award unit · co-built by the Ministry of Industry and Information Technology and Chongqing Municipality · one of China's four great posts and telecommunications universities · 'cradle of China's information and communication talent' · 17 colleges · 60+ undergraduate majors · 30,000+ students (7,700+ graduate) · 2,100+ staff · 4 first-level doctoral disciplines · 1 professional doctorate · 21 first-level master's disciplines · 28 professional master's degrees · 2 postdoctoral stations, 10 workstations · Engineering, Computer Science, Materials Science and Chemistry in ESI top 1% (Computer Science 1.62‰, Engineering 1.82‰) · 17 national first-class undergraduate majors · 5 national characteristic majors · 2 Chongqing first-class disciplines · 16 Chongqing key disciplines"],
        ["Programmes", "**2027-2028 international master's and PhD** — entry autumn (September) 2027 · master's 3 years · PhD 4 years · full-time · Chinese and English taught"],
        ["Timeline", "**Self-funded deadline 30 May 2027** (bachelor's, master's, PhD) · **CSC High-Level (Type B) 15 February 2027, agency code 10617** · other CSC Type B 30 March 2027 · **Chongqing Mayor and President scholarships 30 April 2027** · online application → document review and qualification and academic assessment → interview or written test → email notification → admission notice and visa form"],
        ["Eligibility", "Non-Chinese nationality · physically and mentally healthy · **master's**: bachelor's degree or equivalent, under 35 · **PhD**: master's degree or equivalent, under 40 · **bachelor's reference**: senior high school graduation · aged 18–25 · Chinese HSK Level 4 / English IELTS 5.5, TOEFL 70 · CSCA scores"],
        ["Language", "**Chinese-taught HSK Level 5** or above · **English-taught IELTS 6.0 or TOEFL 75** or above (other recognised English scores accepted) · Chinese-taught applicants who completed a recognised Chinese programme may substitute a certificate · **research plan**: master's 1,000+ characters, PhD 1,500+ (research title, introduction, literature review, methods, references) · **study plan**: study goals and plan during the programme"],
        ["Documents", "**11 items**: (1) passport copy and passport photo (valid beyond the study period) (2) notarised highest degree (pre-graduation or enrolment certificate for current students) (3) transcripts (bachelor's level; master's level also for PhD; academic office stamp; notarised translation for non-Chinese or non-English) (4) research plan in Chinese or English, master's 1,000+ characters, PhD 1,500+ (5) study plan in Chinese or English (6) 2 recommendation letters from professors or associate professors (7) language certificate (HSK, IELTS, TOEFL or equivalent completion certificate) (8) Foreigner Physical Examination Form (valid 6 months, complete items, doctor and hospital signature and stamp) (9) non-criminal record certificate (10) financial guarantee (applicant's or guarantor's funds for self-funded applicants) (11) others (awards, published papers, etc.)"],
        ["Costs", "**Registration fee 400 RMB** · tuition a year **bachelor's 15,000, master's 20,000, PhD 30,000 RMB** · dormitory **shared room about 5,000, twin suite about 6,700, single room (master's and PhD) about 10,000 RMB a year** · insurance taken out separately"],
        ["Scholarships", "**Chinese Government Scholarship High-Level (Type B)** agency code 10617 · deadline 15 February 2027 — tuition, dormitory and insurance waived plus stipend master's 3,000 RMB and PhD 3,500 RMB a month / **Chongqing Mayor Scholarship** master's 30,000 RMB a year (up to 3 years), PhD 35,000 RMB a year (up to 4 years) · deadline 30 April 2027 / **CQUPT President Scholarship** first class 10,000 RMB a year, second class 8,000 RMB a year · deadline 30 April 2027 / other CSC Type B deadline 30 March 2027"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 年秋季（9 月）入学 · 硕士 3 年 · 博士 4 年 · 自费 5 月 30 日 · CSC 高水平 2 月 15 日 · 市长·校长奖学金 4 月 30 日", "body": [
            _t(["项目", "2027-2028 学年标准"], [
                ["招生类别", "硕士 · 博士（2027 年秋季学期，9 月入学）"],
                ["自费截止", "2027 年 5 月 30 日 — 本科·硕士·博士自费"],
                ["CSC 高水平（B 类）", "2027 年 2 月 15 日截止 · 机构代码 10617"],
                ["其他 CSC B 类", "2027 年 3 月 30 日截止"],
                ["市长·校长奖学金", "2027 年 4 月 30 日截止"],
                ["学制", "硕士 3 年 · 博士 4 年（全日制）"],
                ["授课语言", "中文 · 英文"],
                ["申请方式", "学校国际学生网上申请系统在线申请"],
            ]),
            _t(["学院", "硕士招生专业", "授课语言"], [
                ["通信信息工程学院", "信息与通信工程", "英文"],
                ["经济管理学院", "管理科学与工程 · 会计学 · 数字经济", "中文·英文"],
                ["外国语学院", "翻译·口译", "英文"],
                ["现代邮政学院", "物流工程·管理", "英文"],
                ["网络空间安全与信息法学院", "网络与信息安全", "中文·英文"],
                ["自动化学院", "控制科学与工程 · 电气工程 · 仪器科学与技术", "中文·英文"],
                ["电子科学与工程学院", "集成电路工程 · 物理学", "中文·英文"],
                ["集成电路学院", "集成电路工程", "中文·英文"],
            ]),
            _p("硕士招生专业按学院列出的条目共 13 项（集成电路工程在电子科学与工程学院与集成电路学院两处开设）。专业具体条件与导师信息以申请系统为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "硕士 学士学位·35 岁以下 · 博士 硕士学位·40 岁以下 · 中文 HSK 5 级 · 英文 IELTS 6.0·TOEFL 75", "body": [
            _t(["项目", "2027-2028 学年标准"], [
                ["国籍·健康", "非中国国籍，身心健康"],
                ["硕士", "学士学位或同等学历 · 35 岁以下"],
                ["博士", "硕士学位或同等学历 · 40 岁以下"],
                ["中文授课", "HSK 5 级及以上"],
                ["英文授课", "IELTS 6.0 或 TOEFL 75 及以上（学校认可的其他英语成绩可）"],
                ["研究计划", "硕士 1,000 字以上 · 博士 1,500 字以上（标题·简介·文献·方法·参考文献）"],
                ["本科参考", "高中毕业 · 18~25 岁 · 中文 HSK 4 级 / 英文 IELTS 5.5·TOEFL 70 · CSCA 成绩"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "11 项材料 — 研究计划 硕士 1,000 字·博士 1,500 字 · 推荐信 2 封 · 体检表 6 个月 · 经济担保", "body": [
            _p("提交护照复印件与护照照片、最高学历公证、成绩单。在校生提交预毕业证明或在校证明；成绩单须涵盖本科阶段全部课程（博士另含硕士阶段），并经学校教务部门盖章。非中文或非英文材料附公证翻译。研究计划与学习计划用中文或英文撰写；推荐信 2 封由教授或副教授出具。外国人体格检查表 6 个月有效，检查项目不得遗漏，并经医生和医院签名盖章。另附无犯罪记录证明、自费申请者的经济担保材料及获奖、论文等补充材料。"),
            _t(["序号", "提交材料（11 项）"], [
                ["1", "护照复印件与护照照片 — 护照有效期至入学期间之后"],
                ["2", "最高学历证明 — 公证本；在校生附预毕业证明或在校证明"],
                ["3", "成绩单 — 学士阶段（博士含硕士阶段）全部课程，教务部门盖章；非中英文附公证翻译"],
                ["4", "研究计划 — 中文或英文，硕士 1,000 字以上 · 博士 1,500 字以上"],
                ["5", "学习计划 — 在校期间的学习目标与计划（中文或英文）"],
                ["6", "推荐信 2 封 — 教授或副教授"],
                ["7", "语言能力证明 — HSK 成绩单或 IELTS·TOEFL 成绩单（或相应语言结业证明）"],
                ["8", "外国人体格检查表 — 6 个月有效，项目齐全，医生·医院签名盖章"],
                ["9", "无犯罪记录证明"],
                ["10", "经济担保材料 — 自费申请者本人或担保人的资金证明"],
                ["11", "其他 — 获奖证明、发表论文等有助于申请的材料（符合者）"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "网上申请 → 材料审核·资格与学术评审 → 面试或笔试 → 邮件通知 → 录取通知书·签证申请表", "body": [
            _p("在学校国际学生网上申请系统提交申请。材料审核后，学校审核申请资格与学术能力，通过者参加面试或笔试；录取者以邮件收到通知，学校寄发录取通知书与签证申请表。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "注册费 400 元 · 硕士学费 20,000 元/年 · 博士 30,000 元/年 · 宿舍 2 人间套房约 6,700 元/年", "body": [
            _t(["项目", "2027-2028 学年标准"], [
                ["注册费", "400 元"],
                ["本科学费", "15,000 元/年"],
                ["硕士学费", "20,000 元/年"],
                ["博士学费", "30,000 元/年"],
                ["宿舍", "普通房间约 5,000 元/年 · 2 人间套房约 6,700 元/年 · 单人 间（硕士·博士）约 10,000 元/年"],
                ["保险", "另行投保"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "CSC 高水平（B 类）机构代码 10617 · 2 月 15 日截止 · 市长奖学金 硕士 30,000·博士 35,000 元/年 · 校长奖学金 一等 10,000·二等 8,000 元/年", "body": [
            _t(["奖学金", "2027-2028 学年标准"], [
                ["中国政府奖学金高水平（B 类）", "机构代码 10617 · 2027-02-15 截止 — 学费·宿舍·保险免，生活费 硕士 月 3,000 元·博士 月 3,500 元"],
                ["重庆市市长奖学金", "硕士 30,000 元/年（最高 3 年）· 博士 35,000 元/年（最高 4 年）· 2027-04-30 截止"],
                ["重庆邮电大学校长奖学金", "一等 10,000 元/年 · 二等 8,000 元/年 · 2027-04-30 截止"],
                ["其他 CSC B 类", "2027-03-30 截止 — 以学校公告为准"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1950 年发端 · 工信部与重庆市共建 · 中国四大邮电高校之一 · ESI 前 1% 4 个学科", "body": [
            _t(["项目", "重庆邮电大学（CQUPT）"], [
                ["位置", "重庆市南岸区崇文路 2 号 — 南山脚下，占地 3,800 亩"],
                ["沿革", "1950 年发端 → 1959 年重庆邮电学院成立 → 2006 年重庆邮电大学 → 2013 年博士学位授予单位"],
                ["地位", "工业和信息化部与重庆市共建 · 中国四大邮电高校之一 · 「中国信息通信人才的摇篮」"],
                ["规模", "17 个学院 · 本科专业 60 余个 · 在校生 3 万余人（研究生 7,700 余人）· 教职工 2,100 余人"],
                ["学位点", "一级学科博士点 4 · 博士专业学位 1 · 一级学科硕士点 21 · 硕士专业学位 28 · 博士后流动站 2·工作站 10"],
                ["学科", "工程·计算机科学·材料科学·化学 ESI 全球前 1%（计算机科学 1.62‰·工程 1.82‰）"],
                ["专业", "国家级一流本科专业 17 · 国家级特色专业 5 · 重庆市一流学科 2 · 重庆市重点学科 16"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "Entry September 2027 · master's 3 years · PhD 4 years · self-funded 30 May · CSC High-Level 15 February · Mayor and President scholarships 30 April", "body": [
            _t(["Item", "2027-2028 standard"], [
                ["Levels", "Master's · PhD (autumn semester 2027, September entry)"],
                ["Self-funded deadline", "30 May 2027 — bachelor's, master's and PhD self-funded"],
                ["CSC High-Level (Type B)", "15 February 2027 · agency code 10617"],
                ["Other CSC Type B", "30 March 2027"],
                ["Mayor and President scholarships", "30 April 2027"],
                ["Duration", "master's 3 years · PhD 4 years (full-time)"],
                ["Teaching language", "Chinese · English"],
                ["Application method", "university online application system for international students"],
            ]),
            _t(["School", "Master's majors", "Teaching language"], [
                ["School of Communications and Information Engineering", "Information and Communication Engineering", "English"],
                ["School of Economics and Management", "Management Science and Engineering · Accounting · Digital Economics", "Chinese and English"],
                ["School of Foreign Languages", "Translation and Interpreting", "English"],
                ["School of Modern Posts", "Logistics Engineering and Management", "English"],
                ["School of Cyberspace Security and Information Law", "Network and Information Security", "Chinese and English"],
                ["School of Automation", "Control Science and Engineering · Electrical Engineering · Instrument Science and Technology", "Chinese and English"],
                ["School of Electronic Science and Engineering", "Integrated Circuit Engineering · Physics", "Chinese and English"],
                ["School of Integrated Circuits", "Integrated Circuit Engineering", "Chinese and English"],
            ]),
            _p("The master's list contains 13 items by school (Integrated Circuit Engineering is offered in both the School of Electronic Science and Engineering and the School of Integrated Circuits). Specific conditions and supervisor information follow the application system."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Master's: bachelor's degree, under 35 · PhD: master's degree, under 40 · Chinese HSK Level 5 · English IELTS 6.0, TOEFL 75", "body": [
            _t(["Item", "2027-2028 standard"], [
                ["Nationality and health", "non-Chinese nationality, physically and mentally healthy"],
                ["Master's", "bachelor's degree or equivalent · under 35"],
                ["PhD", "master's degree or equivalent · under 40"],
                ["Chinese-taught", "HSK Level 5 or above"],
                ["English-taught", "IELTS 6.0 or TOEFL 75 or above (other English scores accepted by the university)"],
                ["Research plan", "master's 1,000+ characters · PhD 1,500+ characters (title, introduction, literature, methods, references)"],
                ["Bachelor's reference", "senior high school graduation · aged 18–25 · Chinese HSK Level 4 / English IELTS 5.5, TOEFL 70 · CSCA scores"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "11 documents — research plan master's 1,000, PhD 1,500 characters · 2 recommendation letters · medical form 6 months · financial guarantee", "body": [
            _p("Submit the passport copy and passport photo, notarised highest degree and transcripts. Current students submit a pre-graduation or enrolment certificate; transcripts must cover all bachelor's courses (master's courses as well for PhD) and be stamped by the academic office. Non-Chinese or non-English documents need notarised translations. The research plan and study plan are written in Chinese or English; 2 recommendation letters come from professors or associate professors. The Foreigner Physical Examination Form is valid 6 months, with all items completed and doctor and hospital signatures. Also submit the non-criminal record certificate, financial guarantee (self-funded applicants) and supplementary awards or papers."),
            _t(["No.", "Documents (11)"], [
                ["1", "Passport copy and passport photo — passport valid beyond the study period"],
                ["2", "Highest degree certificate — notarised; pre-graduation or enrolment certificate for current students"],
                ["3", "Transcripts — all bachelor's courses (master's also for PhD), academic office stamp; notarised translation for non-Chinese or non-English"],
                ["4", "Research plan — Chinese or English, master's 1,000+ characters · PhD 1,500+"],
                ["5", "Study plan — study goals and plan during the programme (Chinese or English)"],
                ["6", "2 recommendation letters — professors or associate professors"],
                ["7", "Language certificate — HSK report or IELTS, TOEFL report (or equivalent language completion certificate)"],
                ["8", "Foreigner Physical Examination Form — valid 6 months, complete items, doctor and hospital signature and stamp"],
                ["9", "Non-criminal record certificate"],
                ["10", "Financial guarantee — applicant's or guarantor's funds for self-funded applicants"],
                ["11", "Others — awards, published papers and other supporting materials (if applicable)"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Online application → document review and qualification and academic assessment → interview or written test → email notification → admission notice and visa form", "body": [
            _p("Apply on the university online application system for international students. After the document review the university assesses eligibility and academic ability, and those who pass take an interview or written test. Admitted applicants are notified by email and receive the admission notice and visa application form."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Registration fee 400 RMB · master's tuition 20,000 RMB a year · PhD 30,000 · twin suite about 6,700 RMB a year", "body": [
            _t(["Item", "2027-2028 standard"], [
                ["Registration fee", "400 RMB"],
                ["Bachelor's tuition", "15,000 RMB a year"],
                ["Master's tuition", "20,000 RMB a year"],
                ["PhD tuition", "30,000 RMB a year"],
                ["Dormitory", "shared room about 5,000 RMB a year · twin suite about 6,700 RMB a year · single room (master's and PhD) about 10,000 RMB a year"],
                ["Insurance", "taken out separately"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "CSC High-Level (Type B) agency code 10617 · deadline 15 February · Mayor Scholarship master's 30,000, PhD 35,000 RMB a year · President Scholarship 10,000 or 8,000 RMB a year", "body": [
            _t(["Scholarship", "2027-2028 standard"], [
                ["Chinese Government Scholarship High-Level (Type B)", "agency code 10617 · deadline 15 February 2027 — tuition, dormitory and insurance waived, stipend master's 3,000 and PhD 3,500 RMB a month"],
                ["Chongqing Mayor Scholarship", "master's 30,000 RMB a year (up to 3 years) · PhD 35,000 RMB a year (up to 4 years) · deadline 30 April 2027"],
                ["CQUPT President Scholarship", "first class 10,000 RMB a year · second class 8,000 RMB a year · deadline 30 April 2027"],
                ["Other CSC Type B", "deadline 30 March 2027 — per university notice"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Origin 1950 · co-built by MIIT and Chongqing · one of China's four great posts and telecom universities · 4 ESI top 1% disciplines", "body": [
            _t(["Item", "Chongqing University of Posts and Telecommunications (CQUPT)"], [
                ["Location", "2 Chongwen Road, Nan'an District, Chongqing — at the foot of Nanshan, 3,800 mu"],
                ["History", "origin 1950 → Chongqing Institute of Posts and Telecommunications founded 1959 → CQUPT 2006 → doctoral degree award unit 2013"],
                ["Standing", "co-built by the Ministry of Industry and Information Technology and Chongqing Municipality · one of China's four great posts and telecommunications universities · 'cradle of China's information and communication talent'"],
                ["Size", "17 colleges · 60+ undergraduate majors · 30,000+ students (7,700+ graduate) · 2,100+ staff"],
                ["Degrees", "4 first-level doctoral disciplines · 1 professional doctorate · 21 first-level master's disciplines · 28 professional master's degrees · 2 postdoctoral stations, 10 workstations"],
                ["Disciplines", "Engineering, Computer Science, Materials Science and Chemistry in ESI top 1% (Computer Science 1.62‰, Engineering 1.82‰)"],
                ["Majors", "17 national first-class undergraduate majors · 5 national characteristic majors · 2 Chongqing first-class disciplines · 16 Chongqing key disciplines"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/211", "label_zh": "다음 카페 요강 글 (V6Iw/211)", "label_en": "Cafe post (V6Iw/211)", "kind": "cafe"},
    ],
}


HUBU = {
    "slug": "hubu-grad-2027",
    "cat": "grad",
    "order": 212,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/212",
    "checked": "2026. 12. 29",
    "title_zh": "湖北大学 2027 年国际学生硕士·博士招生 — 硕士 52 个专业·博士 13 个专业，硕士学费 20,000·22,000 元/年，HSK 4 级 / IELTS 6.0·TOEFL 80",
    "title_en": "Hubei University 2027 International Master's and PhD Admission — 52 master's and 13 PhD majors, master's tuition 20,000 or 22,000 RMB a year, HSK Level 4 / IELTS 6.0, TOEFL 80",
    "crumb_zh": "湖北大学 国际学生硕士·博士（2027）",
    "crumb_en": "Hubei University — International Master's and PhD (2027)",
    "eyebrow_zh": "湖北·武汉（武昌校区·长江新区校区·汉口校区，3 个校区 1,500 余亩）· 1931 年湖北省立教育学院 → 1984 年湖北大学 → 2013 年省部共建 · 湖北省属重点综合性大学 · 湖北省「国内一流大学建设高校」· 27 个学科性学院 · 本科专业 68 个 · 本科生 2.4 万人·研究生 1.3 万人（2026 年 9 月）· 一级学科博士点 11 · 一级学科硕士点 34 · 硕士专业学位 25 · 博士后流动站 8 · 材料科学·化学·工程·植物学与动物学·环境/生态学·生物学与生物化学·地球科学·社会科学 8 个学科 ESI 全球前 1% · 生物学 湖北省「一流学科重点建设学科」 / 2027 年 9 月秋季入学 · 本科 4 年 · 硕士 3 年 · 博士 3 年（部分 4 年）· 非学历（语言进修 0.5·1 年，预科 1 年） / 招生简章未列申请截止日 — 以网上申请系统公告为准 · 流程：材料收集 → 在线申请 → 材料审核 → 在线面试 → 签证申请 → 入学报到 / 硕士：学士学位·35 岁以下 · 博士：硕士学位·40 岁以下 · 中文 HSK 4 级以上 · 英文 IELTS 6.0 或 TOEFL 80 以上 · 本科 30 岁以下·CSCA 成绩 / 注册费 400 元 · 硕士学费 文史·经管 20,000·理工 22,000 元/年 · 博士 文史·经管 24,000·理工 28,000 元/年 · 宿舍 A 型 1,000·B 型 800·C 型 600 元/月 · 医疗保险 400 元/学期·800 元/年 / 中国政府奖学金（全额）· 国际中文教师奖学金（全额）· 湖北省国际学生奖学金（全额或部分）· 湖北大学国际学生校内奖学金（部分）",
    "eyebrow_en": "WUCHANG, WUHAN, HUBEI (WUCHANG, YANGTZE RIVER NEW AREA AND HANKOU CAMPUSES, 3 CAMPUSES OVER 1,500 MU) · 1931 HUBEI PROVINCIAL COLLEGE OF EDUCATION → 1984 HUBEI UNIVERSITY → 2013 CO-BUILT BY PROVINCE AND MINISTRY · HUBEI PROVINCIAL KEY COMPREHENSIVE UNIVERSITY · HUBEI 'DOMESTIC FIRST-CLASS UNIVERSITY CONSTRUCTION' UNIVERSITY · 27 DISCIPLINARY SCHOOLS · 68 UNDERGRADUATE MAJORS · 24,000 UNDERGRADUATE AND 13,000 GRADUATE STUDENTS (SEPTEMBER 2026) · 11 FIRST-LEVEL DOCTORAL DISCIPLINES · 34 FIRST-LEVEL MASTER'S DISCIPLINES · 25 PROFESSIONAL MASTER'S DEGREES · 8 POSTDOCTORAL STATIONS · MATERIALS SCIENCE, CHEMISTRY, ENGINEERING, PLANT AND ANIMAL SCIENCE, ENVIRONMENT/ECOLOGY, BIOLOGY AND BIOCHEMISTRY, GEOSCIENCE AND SOCIAL SCIENCES IN ESI TOP 1% · BIOLOGY A HUBEI 'FIRST-CLASS KEY DISCIPLINE' / ENTRY AUTUMN SEPTEMBER 2027 · BACHELOR'S 4 YEARS · MASTER'S 3 YEARS · PHD 3 YEARS (SOME 4) · NON-DEGREE (LANGUAGE 0.5–1 YEAR, PREPARATORY 1 YEAR) / NO APPLICATION DEADLINE STATED IN THE GUIDE — FOLLOW THE ONLINE APPLICATION SYSTEM · PROCESS: DOCUMENT COLLECTION → ONLINE APPLICATION → DOCUMENT REVIEW → ONLINE INTERVIEW → VISA APPLICATION → REGISTRATION / MASTER'S: BACHELOR'S DEGREE, UNDER 35 · PHD: MASTER'S DEGREE, UNDER 40 · CHINESE HSK LEVEL 4 OR ABOVE · ENGLISH IELTS 6.0 OR TOEFL 80 OR ABOVE · BACHELOR'S UNDER 30 WITH CSCA SCORES / REGISTRATION FEE 400 RMB · MASTER'S TUITION HUMANITIES AND MANAGEMENT 20,000, SCIENCE AND ENGINEERING 22,000 RMB A YEAR · PHD HUMANITIES AND MANAGEMENT 24,000, SCIENCE AND ENGINEERING 28,000 RMB A YEAR · DORMITORY TYPE A 1,000, B 800, C 600 RMB A MONTH · MEDICAL INSURANCE 400 RMB A SEMESTER, 800 A YEAR / CHINESE GOVERNMENT SCHOLARSHIP (FULL) · INTERNATIONAL CHINESE LANGUAGE TEACHER SCHOLARSHIP (FULL) · HUBEI PROVINCIAL INTERNATIONAL STUDENT SCHOLARSHIP (FULL OR PARTIAL) · HUBEI UNIVERSITY INTERNATIONAL STUDENT SCHOLARSHIP (PARTIAL)",
    "h1_zh": "湖北大学 2027 年国际学生硕士·博士招生",
    "h1_en": "Hubei University: 2027 International Master's and PhD Admission",
    "sub_zh": "武汉 · 1931 年 · 湖北省属重点综合性大学 · 硕士 52 个专业·博士 13 个专业 · 硕士 3 年·博士 3 年（部分 4 年）· 中文 HSK 4 级 / 英文 IELTS 6.0·TOEFL 80 · 硕士学费 20,000·22,000 元/年 · 注册费 400 元 · 8 个 ESI 前 1% 学科",
    "sub_en": "Wuhan · since 1931 · Hubei provincial key comprehensive university · 52 master's and 13 PhD majors · master's 3 years, PhD 3 (some 4) · Chinese HSK Level 4 / English IELTS 6.0, TOEFL 80 · master's tuition 20,000 or 22,000 RMB a year · registration fee 400 RMB · 8 ESI top 1% disciplines",
    "desc_zh": "湖北大学 2027 年国际学生硕士·博士招生：硕士 52 个专业、博士 13 个专业，2027 年 9 月秋季入学。硕士 3 年，博士 3 年（管理哲学·拉丁美洲区域国别学 4 年）。中文授课 HSK 4 级以上，英文授课 IELTS 6.0 或 TOEFL 80 以上。硕士学费 20,000 或 22,000 元/年。招生简章未列申请截止日，以网上申请系统公告为准。",
    "desc_en": "Hubei University 2027 international master's and PhD admission: 52 master's and 13 PhD majors, entry September 2027. Master's 3 years, PhD 3 years (4 years for management philosophy and Latin American area studies). Chinese-taught HSK Level 4 or above; English-taught IELTS 6.0 or TOEFL 80 or above. Master's tuition 20,000 or 22,000 RMB a year. No application deadline is stated in the guide; follow the online application system.",
    "lead_zh": "**湖北大学（Hubei University）2027 年国际学生招生**。学校**1931 年**始建于武昌宝积庵，前身为湖北省立教育学院，历经国立湖北师范学院等校名，1984 年武汉师范学院改建为湖北大学，2013 年起由**湖北省人民政府与教育部共建**。学校位于**湖北省武汉市**，有武昌校区、长江新区校区、汉口校区 3 个校区，共 1,500 余亩。学校设 13 个学科门类、27 个学科性学院，本科专业 68 个，一级学科博士点 11 个、一级学科硕士点 34 个、硕士专业学位 25 个、博士后流动站 8 个；本科生 2.4 万人、研究生 1.3 万人（2026 年 9 月）。材料科学、化学、工程、植物学与动物学、环境/生态学、生物学与生物化学、地球科学、社会科学 8 个学科进入 ESI 全球前 1%，生物学为湖北省「一流学科重点建设学科」。**2027 年**招收**本科（4 年）、硕士（3 年）、博士（3 年，管理哲学与拉丁美洲区域国别学为 4 年）及非学历生**（语言进修 0.5·1 年，预科 1 年），**2027 年 9 月秋季学期**入学。**招生简章未列申请截止日**，只说明奖学金申请时段：中国政府奖学金·国际中文教师奖学金在春季学期，湖北省奖学金·校内奖学金在春·秋两季；具体日程以**网上申请系统公告**为准。**资格**：非中国国籍、身心健康、成绩与品行良好；硕士需**学士学位、35 岁以下**，博士需**硕士学位、40 岁以下**。**语言**：中文授课 **HSK 4 级**以上；英文授课 **IELTS 6.0 或 TOEFL 80** 以上。**本科**须高中毕业、30 岁以下，并提交 **CSCA 成绩证明**；非学历生高中毕业、45 岁以下。**流程**：材料收集 → 在线申请 → 材料审核 → 在线面试 → 签证申请 → 入学报到，全部在网上申请系统提交，无邮寄。**费用**：注册费 400 元；硕士学费文史·经管 20,000 元、理工 22,000 元，博士文史·经管 24,000 元、理工 28,000 元（年）；本科 18,000·20,000 元，非学历 7,000 元/学期或 14,000 元/年；宿舍 A 型 1,000 元、B 型 800 元、C 型 600 元（月）；医疗保险 400 元/学期或 800 元/年。**奖学金**：中国政府奖学金（本科·硕士·博士，全额）、国际中文教师奖学金（非学历·硕士，全额）、湖北省国际学生奖学金（全额或部分）、湖北大学国际学生校内奖学金（部分）。",
    "lead_en": "**Hubei University 2027 international admissions**. The university was founded in **1931** in Baijian'an, Wuchang, as the Hubei Provincial College of Education, passed through several names including the National Hubei Normal College, became Hubei University in 1984 when Wuhan Normal College was reorganised, and has been **co-built by the Hubei Provincial People's Government and the Ministry of Education since 2013**. It is in **Wuhan, Hubei**, with Wuchang, Yangtze River New Area and Hankou campuses covering over 1,500 mu. It has 13 discipline categories, 27 disciplinary schools, 68 undergraduate majors, 11 first-level doctoral disciplines, 34 first-level master's disciplines, 25 professional master's degrees and 8 postdoctoral stations; 24,000 undergraduates and 13,000 graduate students (September 2026). Materials Science, Chemistry, Engineering, Plant and Animal Science, Environment/Ecology, Biology and Biochemistry, Geoscience and Social Sciences are in the ESI global top 1%, and Biology is a Hubei 'first-class key discipline'. **For 2027** it admits **bachelor's (4 years), master's (3 years), PhD (3 years; 4 years for management philosophy and Latin American area studies) and non-degree students** (language study 0.5 or 1 year, preparatory 1 year) for entry in the **autumn semester, September 2027**. **The guide states no application deadline**; it gives scholarship application periods only — Chinese Government Scholarship and International Chinese Language Teacher Scholarship in the spring semester, Hubei provincial and university scholarships in spring and autumn — with the actual schedule per the **online application system**. **Eligibility**: non-Chinese nationals, physically and mentally healthy, good academic record and conduct; master's requires a **bachelor's degree and under 35**, PhD a **master's degree and under 40**. **Language**: Chinese-taught **HSK Level 4** or above; English-taught **IELTS 6.0 or TOEFL 80** or above. **Bachelor's** applicants need senior high school graduation, under 30, and **CSCA scores**; non-degree students senior high school graduation and under 45. **Process**: document collection → online application → document review → online interview → visa application → registration; everything is submitted in the online system, with no postal submission. **Costs**: registration fee 400 RMB; master's tuition 20,000 (humanities and management) or 22,000 (science and engineering) RMB a year, PhD 24,000 or 28,000; bachelor's 18,000 or 20,000; non-degree 7,000 RMB a semester or 14,000 a year; dormitory type A 1,000, B 800, C 600 RMB a month; medical insurance 400 RMB a semester or 800 a year. **Scholarships**: Chinese Government Scholarship (bachelor's, master's, PhD; full), International Chinese Language Teacher Scholarship (non-degree, master's; full), Hubei Provincial International Student Scholarship (full or partial) and Hubei University International Student Scholarship (partial).",
    "tags_zh": [
        "2027 年 9 月秋季入学 · 本科 4 年 · 硕士 3 年 · 博士 3 年（管理哲学·拉丁美洲区域国别学 4 年）· 非学历 0.5·1 年·预科 1 年 · 中文·英文·中英双语授课（按专业）· 在线申请 · 简章未列申请截止日 — 以网上申请系统公告为准 · 材料收集 → 在线申请 → 材料审核 → 在线面试 → 签证申请 → 入学报到",
        "硕士：学士学位·35 岁以下 · 博士：硕士学位·40 岁以下 · 中文 HSK 4 级及以上 · 英文 IELTS 6.0 或 TOEFL 80 以上 · 本科：高中毕业·30 岁以下·CSCA 成绩证明 · 非学历：高中毕业·45 岁以下",
        "材料（硕士·博士 8 项）：护照首页复印件 · 最高学历公证 · 成绩单 · 语言能力证明 · 学习（研究）计划 · 推荐信 · 《外国人体格检查表》复印件 · 无犯罪记录证明（全部在线提交，无邮寄）",
        "注册费 400 元 · 硕士学费 文史·经管 20,000 · 理工 22,000 元/年 · 博士 文史·经管 24,000 · 理工 28,000 元/年 · 本科 18,000·20,000 元/年 · 非学历 7,000 元/学期·14,000 元/年 · 宿舍 A 型 1,000·B 型 800·C 型 600 元/月 · 医疗保险 400 元/学期·800 元/年 · 中国政府奖学金·国际中文教师奖学金·湖北省国际学生奖学金·校内奖学金",
    ],
    "tags_en": [
        "Entry autumn September 2027 · bachelor's 4 years · master's 3 years · PhD 3 years (management philosophy and Latin American area studies 4 years) · non-degree 0.5–1 year, preparatory 1 year · Chinese, English or bilingual taught by major · online application · no deadline in the guide — follow the online application system · document collection → online application → document review → online interview → visa application → registration",
        "Master's: bachelor's degree, under 35 · PhD: master's degree, under 40 · Chinese HSK Level 4 or above · English IELTS 6.0 or TOEFL 80 or above · bachelor's: senior high school graduation, under 30, CSCA scores · non-degree: senior high school graduation, under 45",
        "Documents (master's and PhD, 8): passport first page copy · notarised highest degree · transcripts · language certificate · study (research) plan · recommendation letter · Foreigner Physical Examination Form copy · non-criminal record certificate (all online, no post)",
        "Registration fee 400 RMB · master's tuition humanities and management 20,000, science and engineering 22,000 RMB a year · PhD 24,000 or 28,000 · bachelor's 18,000 or 20,000 · non-degree 7,000 a semester or 14,000 a year · dormitory A 1,000, B 800, C 600 RMB a month · medical insurance 400 a semester or 800 a year · Chinese Government Scholarship, International Chinese Language Teacher Scholarship, Hubei provincial and university scholarships",
    ],
    "facts_zh": [
        ["学校", "**湖北大学（Hubei University）** · 湖北省武汉市武昌区 — 武昌·长江新区·汉口 3 个校区，1,500 余亩 · 1931 年湖北省立教育学院 → 1984 年湖北大学 → 2013 年省部共建 · 湖北省·教育部共建省属重点综合性大学 · 湖北省「国内一流大学建设高校」· 27 个学科性学院 · 本科专业 68 个 · 本科生 2.4 万人 · 研究生 1.3 万人（2026 年 9 月）· 一级学科博士点 11 · 一级学科硕士点 34 · 硕士专业学位 25 · 博士后流动站 8 · 材料科学·化学·工程·植物学与动物学·环境/生态学·生物学与生物化学·地球科学·社会科学 8 个学科 ESI 全球前 1% · 生物学 湖北省「一流学科重点建设学科」"],
        ["项目", "**2027 年国际学生招生** — 本科 4 年 · 硕士 3 年 · 博士 3 年（管理哲学·拉丁美洲区域国别学 4 年）· 非学历（语言进修 0.5·1 年 · 预科 1 年）· 2027 年 9 月秋季入学"],
        ["申请时间", "**招生简章未列申请截止日** — 以网上申请系统公告为准 · 奖学金申请时段：中国政府奖学金·国际中文教师奖学金 春季学期 / 湖北省·校内奖学金 春·秋季学期 · 流程：材料收集 → 在线申请 → 材料审核 → 在线面试 → 签证申请 → 入学报到"],
        ["申请资格", "非中国国籍 · 身心健康 · 学业成绩与品行良好 · **硕士**：学士学位 · 35 岁以下 · **博士**：硕士学位 · 40 岁以下 · **本科参考**：高中毕业 · 30 岁以下 · HSK 4 级（中文）/ IELTS 6.0·TOEFL 80（英文）· CSCA 成绩证明 · **非学历**：高中毕业 · 45 岁以下"],
        ["语言", "**中文授课 HSK 4 级**及以上 · **英文授课 IELTS 6.0 或 TOEFL 80** 以上 · 授课语言：中文 · 英文 · 中英双语（按专业）"],
        ["申请材料", "**硕士·博士 8 项**：① 护照首页复印件 ② 最高学历公证（应届生附预毕业证明或在校证明）③ 成绩单 ④ 语言能力证明 ⑤ 学习（研究）计划书 ⑥ 推荐信 ⑦ 《外国人体格检查表》复印件 ⑧ 无犯罪记录证明 · **本科 9 项**（加 CSCA 成绩证明）· **非学历 6 项** · 全部在网上申请系统提交，无邮寄"],
        ["费用", "**注册费 400 元** · **硕士学费 文史·经管 20,000 元/年 · 理工 22,000 元/年** · **博士 文史·经管 24,000 元/年 · 理工 28,000 元/年** · 本科 文史·经管 18,000·理工 20,000 元/年 · 非学历 7,000 元/学期·14,000 元/年 · 宿舍 **A 型 1,000 元 · B 型 800 元 · C 型 600 元/月** · 医疗保险 **400 元/学期·800 元/年**"],
        ["奖学金", "**中国政府奖学金** 本科·硕士·博士 · 全额 · 春季学期申请 ／ **国际中文教师奖学金** 非学历·硕士 · 全额 · 春季学期申请 ／ **湖北省国际学生奖学金** 非学历·本科·硕士·博士 所有专业 · 全额或部分 · 春·秋季学期申请 ／ **湖北大学国际学生校内奖学金** 所有专业 · 部分 · 春·秋季学期申请"],
    ],
    "facts_en": [
        ["University", "**Hubei University** · Wuchang District, Wuhan, Hubei — Wuchang, Yangtze River New Area and Hankou campuses, over 1,500 mu · 1931 Hubei Provincial College of Education → 1984 Hubei University → 2013 co-built by province and ministry · Hubei provincial key comprehensive university co-built with the Ministry of Education · Hubei 'domestic first-class university construction' university · 27 disciplinary schools · 68 undergraduate majors · 24,000 undergraduates · 13,000 graduate students (September 2026) · 11 first-level doctoral disciplines · 34 first-level master's disciplines · 25 professional master's degrees · 8 postdoctoral stations · Materials Science, Chemistry, Engineering, Plant and Animal Science, Environment/Ecology, Biology and Biochemistry, Geoscience and Social Sciences in ESI top 1% · Biology a Hubei 'first-class key discipline'"],
        ["Programmes", "**2027 international admissions** — bachelor's 4 years · master's 3 years · PhD 3 years (4 years for management philosophy and Latin American area studies) · non-degree (language study 0.5 or 1 year · preparatory 1 year) · entry autumn September 2027"],
        ["Timeline", "**No application deadline stated in the guide** — follow the online application system · scholarship application periods: Chinese Government Scholarship and International Chinese Language Teacher Scholarship in spring / Hubei provincial and university scholarships in spring and autumn · process: document collection → online application → document review → online interview → visa application → registration"],
        ["Eligibility", "Non-Chinese nationality · physically and mentally healthy · good academic record and conduct · **master's**: bachelor's degree, under 35 · **PhD**: master's degree, under 40 · **bachelor's reference**: senior high school graduation, under 30, HSK Level 4 (Chinese) / IELTS 6.0, TOEFL 80 (English), CSCA scores · **non-degree**: senior high school graduation, under 45"],
        ["Language", "**Chinese-taught HSK Level 4** or above · **English-taught IELTS 6.0 or TOEFL 80** or above · teaching languages: Chinese, English, bilingual (by major)"],
        ["Documents", "**Master's and PhD, 8 items**: (1) passport first page copy (2) notarised highest degree (pre-graduation or enrolment certificate for current students) (3) transcripts (4) language certificate (5) study (research) plan (6) recommendation letter (7) Foreigner Physical Examination Form copy (8) non-criminal record certificate · **bachelor's 9 items** (adding CSCA scores) · **non-degree 6 items** · all submitted online, no post"],
        ["Costs", "**Registration fee 400 RMB** · **master's tuition humanities and management 20,000, science and engineering 22,000 RMB a year** · **PhD humanities and management 24,000, science and engineering 28,000 RMB a year** · bachelor's humanities and management 18,000, science and engineering 20,000 · non-degree 7,000 RMB a semester or 14,000 a year · dormitory **type A 1,000, B 800, C 600 RMB a month** · medical insurance **400 RMB a semester, 800 a year**"],
        ["Scholarships", "**Chinese Government Scholarship** bachelor's, master's, PhD · full · spring semester application ／ **International Chinese Language Teacher Scholarship** non-degree, master's · full · spring application ／ **Hubei Provincial International Student Scholarship** non-degree, bachelor's, master's, PhD, all majors · full or partial · spring and autumn application ／ **Hubei University International Student Scholarship** all majors · partial · spring and autumn application"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 年 9 月入学 · 硕士 3 年·博士 3 年（部分 4 年）· 硕士 52 个专业·博士 13 个专业 · 简章未列申请截止日", "body": [
            _t(["项目", "2027 国际学生招生简章标准"], [
                ["招生类别", "本科 4 年 · 硕士 3 年 · 博士 3 年（部分 4 年）· 非学历（语言进修 0.5·1 年，预科 1 年）"],
                ["申请方式", "学校国际学生网上申请系统在线申请"],
                ["申请截止", "招生简章未单独标注 — 以网上申请系统公告为准"],
                ["入学时间", "9 月秋季学期入学"],
                ["授课语言", "中文 · 英文 · 中英双语（按专业）"],
                ["选拔流程", "材料收集 → 在线申请 → 材料审核 → 在线面试 → 签证申请 → 入学报到"],
                ["奖学金申请时段", "中国政府奖学金·国际中文教师奖学金 春季学期 · 湖北省·校内奖学金 春·秋季学期"],
            ]),
            _t(["硕士·人文社科", "2027 年招生专业"], [
                ["人文社科", "农村发展 · 中国哲学 · 伦理学 · 国际商务 · 工商管理学 · 法学 · 区域国别学"],
                ["教育", "教育学 · 心理学 · 应用心理 · 心理健康教育 · 国际中文教育 · 学科教学（英语）"],
                ["语言", "外国语言文学及应用语言学 · 英语语言文学"],
                ["历史", "中国史 · 世界史"],
                ["公共管理", "行政管理 · 社会医学与卫生事业管理 · 土地资源管理 · 旅游管理"],
                ["艺术", "美术与书法 · 设计"],
                ["理学", "数学 · 物理学 · 化学 · 自然地理学（中文·英文）· 地图学与地理信息系统 · 生态学"],
                ["生命·环境·药学", "植物学 · 动物学 · 微生物学 · 生物化学与分子生物学 · 遗传学 · 环境科学与工程 · 药物化学 · 药剂学 · 微生物与生化药学 · 药理学 · 精细化工与制药"],
                ["工学·信息", "材料科学与工程 · 材料与化工 · 微电子学与固体电子学 · 物理电子学 · 电路与系统 · 信息与通信工程 · 电子信息（人工智能·通信工程·控制工程）· 软件工程 · 网络空间安全"],
            ]),
            _t(["博士（13 个专业）", "2027 年招生专业"], [
                ["博士", "理论经济学 · 中国史 · 管理哲学 · 材料科学与工程 · 植物学 · 动物学 · 微生物学 · 生物化学与分子生物学 · 遗传学 · 生态学 · 纳米材料与器件 · 拉丁美洲区域国别学"],
            ]),
            _p("硕士共 52 个专业，学制均为 3 年。英文授课硕士专业为行政管理、社会医学与卫生事业管理、土地资源管理、植物学、动物学、微生物学、生物化学与分子生物学、遗传学、自然地理学；国际商务、教育学、心理学、应用心理、心理健康教育、外国语言文学及应用语言学、英语语言文学、学科教学（英语）、旅游管理为中英双语授课。博士 13 个专业中管理哲学与拉丁美洲区域国别学 4 年，其余 3 年；化学、生命科学、材料等多数学科为英文授课，理论经济学·中国史·拉丁美洲区域国别学等为中文授课。"),
            _n("招生简章写明博士 13 个专业，但原文列出的专业名为 12 个（理论经济学·中国史·管理哲学·材料科学与工程·植物学·动物学·微生物学·生物化学与分子生物学·遗传学·生态学·纳米材料与器件·拉丁美洲区域国别学）；其余专业以当年招生目录为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "硕士 学士学位·35 岁以下 · 博士 硕士学位·40 岁以下 · 中文 HSK 4 级 · 英文 IELTS 6.0·TOEFL 80", "body": [
            _t(["项目", "2027 国际学生招生简章标准"], [
                ["国籍·健康", "非中国国籍，身心健康，学业成绩与品行良好"],
                ["硕士", "学士学位 · 35 岁以下"],
                ["博士", "硕士学位 · 40 岁以下"],
                ["中文授课", "HSK 4 级及以上"],
                ["英文授课", "IELTS 6.0 以上或 TOEFL 80 以上"],
                ["本科参考", "高中毕业 · 30 岁以下 · HSK 4 级（中文）/ IELTS 6.0·TOEFL 80（英文）· CSCA 成绩证明"],
                ["非学历参考", "高中毕业 · 45 岁以下"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "硕士·博士 8 项 — 在线提交，无邮寄 · 本科 9 项（加 CSCA）· 非学历 6 项", "body": [
            _p("硕士与博士申请材料共 8 项：护照首页复印件、经公证的最高学历证明、成绩单、语言能力证明、学习（研究）计划书、推荐信、《外国人体格检查表》复印件、无犯罪记录证明。本科在此基础上增加 CSCA 成绩证明，共 9 项；非学历课程为 6 项。所有材料上传至网上申请系统，不接收邮寄材料。材料审核通过后进行在线面试。"),
            _t(["序号", "提交材料（硕士·博士）"], [
                ["1", "护照首页复印件"],
                ["2", "经公证的最高学历证明"],
                ["3", "成绩单"],
                ["4", "语言能力证明"],
                ["5", "学习（研究）计划书"],
                ["6", "推荐信"],
                ["7", "《外国人体格检查表》复印件"],
                ["8", "无犯罪记录证明"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "材料收集 → 在线申请 → 材料审核 → 在线面试 → 签证申请 → 入学报到", "body": [
            _p("在学校国际学生网上申请系统在线提交材料。材料审核通过后进行在线面试；录取者办理签证申请并入学报到。具体申请截止日程以网上申请系统公告为准。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "注册费 400 元 · 硕士学费 20,000~22,000 元/年 · 博士 24,000~28,000 元/年 · 宿舍 600~1,000 元/月 · 保险 800 元/年", "body": [
            _t(["项目", "2027 国际学生招生简章标准"], [
                ["硕士学费 · 文史·经管", "20,000 元/年"],
                ["硕士学费 · 理工", "22,000 元/年"],
                ["博士学费 · 文史·经管", "24,000 元/年"],
                ["博士学费 · 理工", "28,000 元/年"],
                ["本科学费", "文史·经管 18,000 元/年 · 理工 20,000 元/年"],
                ["非学历学费", "7,000 元/学期 · 14,000 元/年"],
                ["注册费", "400 元/人"],
                ["医疗保险", "400 元/学期 · 800 元/年"],
                ["宿舍", "A 型 1,000 元/月 · B 型 800 元/月 · C 型 600 元/月"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金（全额）· 国际中文教师奖学金（全额）· 湖北省国际学生奖学金（全额·部分）· 湖北大学国际学生校内奖学金（部分）", "body": [
            _t(["奖学金", "2027 国际学生招生简章标准"], [
                ["中国政府奖学金", "本科·硕士·博士 · 全额资助 · 春季学期申请"],
                ["国际中文教师奖学金", "非学历·硕士 · 全额资助 · 春季学期申请"],
                ["湖北省国际学生奖学金", "非学历·本科·硕士·博士，所有专业 · 全额或部分资助 · 春·秋季学期申请"],
                ["湖北大学国际学生校内奖学金", "所有专业 · 部分资助 · 春·秋季学期申请"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1931 年武昌 · 省部共建综合大学 · 3 个校区 1,500 余亩 · 8 个 ESI 前 1% 学科", "body": [
            _t(["项目", "湖北大学（Hubei University）"], [
                ["位置", "湖北省武汉市武昌区 — 武昌·长江新区·汉口 3 个校区，1,500 余亩"],
                ["沿革", "1931 年湖北省立教育学院 → 1984 年湖北大学 → 2013 年省部共建"],
                ["地位", "湖北省·教育部共建省属重点综合性大学 · 湖北省「国内一流大学建设高校」"],
                ["规模", "27 个学科性学院 · 本科专业 68 个 · 本科生 2.4 万人 · 研究生 1.3 万人（2026 年 9 月）"],
                ["学位点", "一级学科博士点 11 · 一级学科硕士点 34 · 硕士专业学位 25 · 博士后流动站 8"],
                ["学科", "材料科学·化学·工程·植物学与动物学·环境/生态学·生物学与生物化学·地球科学·社会科学 ESI 全球前 1%"],
                ["重点", "生物学 — 湖北省「一流学科重点建设学科」"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "Entry September 2027 · master's 3 years, PhD 3 (some 4) · 52 master's and 13 PhD majors · no deadline in the guide", "body": [
            _t(["Item", "2027 international admissions guide"], [
                ["Levels", "bachelor's 4 years · master's 3 years · PhD 3 years (some 4) · non-degree (language 0.5 or 1 year, preparatory 1 year)"],
                ["Application method", "university online application system for international students"],
                ["Application deadline", "not separately stated in the guide — follow the online application system"],
                ["Entry", "autumn semester, September"],
                ["Teaching languages", "Chinese · English · bilingual Chinese and English (by major)"],
                ["Process", "document collection → online application → document review → online interview → visa application → registration"],
                ["Scholarship periods", "Chinese Government Scholarship and International Chinese Language Teacher Scholarship spring semester · Hubei provincial and university scholarships spring and autumn"],
            ]),
            _t(["Master's — humanities", "2027 majors"], [
                ["Humanities and social sciences", "rural development · Chinese philosophy · ethics · international business · business administration · law · area studies"],
                ["Education", "education · psychology · applied psychology · mental health education · international Chinese language education · subject teaching (English)"],
                ["Languages", "foreign languages and applied linguistics · English language and literature"],
                ["History", "Chinese history · world history"],
                ["Public administration", "administrative management · social medicine and health service management · land resource management · tourism management"],
                ["Arts", "fine arts and calligraphy · design"],
                ["Science", "mathematics · physics · chemistry · physical geography (Chinese and English) · cartography and geographic information systems · ecology"],
                ["Life, environment, pharmacy", "botany · zoology · microbiology · biochemistry and molecular biology · genetics · environmental science and engineering · medicinal chemistry · pharmaceutics · microbiology and biochemical pharmacy · pharmacology · fine chemistry and pharmaceuticals"],
                ["Engineering and IT", "materials science and engineering · materials and chemical engineering · microelectronics and solid-state electronics · physical electronics · circuits and systems · information and communication engineering · electronic information (artificial intelligence, communication engineering, control engineering) · software engineering · cyberspace security"],
            ]),
            _t(["PhD (13 majors)", "2027 majors"], [
                ["PhD", "theoretical economics · Chinese history · management philosophy · materials science and engineering · botany · zoology · microbiology · biochemistry and molecular biology · genetics · ecology · nanomaterials and devices · Latin American area studies"],
            ]),
            _p("There are 52 master's majors, all 3 years. English-taught master's majors are administrative management, social medicine and health service management, land resource management, botany, zoology, microbiology, biochemistry and molecular biology, genetics and physical geography; international business, education, psychology, applied psychology, mental health education, foreign languages and applied linguistics, English language and literature, subject teaching (English) and tourism management are taught bilingually in Chinese and English. Among the 13 PhD majors, management philosophy and Latin American area studies take 4 years and the rest 3 years; chemistry, life sciences and materials are mostly English-taught, while theoretical economics, Chinese history and Latin American area studies are Chinese-taught."),
            _n("The guide states 13 PhD majors but lists 12 names (theoretical economics, Chinese history, management philosophy, materials science and engineering, botany, zoology, microbiology, biochemistry and molecular biology, genetics, ecology, nanomaterials and devices, Latin American area studies); remaining majors follow the annual catalogue."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Master's: bachelor's degree, under 35 · PhD: master's degree, under 40 · Chinese HSK Level 4 · English IELTS 6.0, TOEFL 80", "body": [
            _t(["Item", "2027 international admissions guide"], [
                ["Nationality and health", "non-Chinese nationality, physically and mentally healthy, good academic record and conduct"],
                ["Master's", "bachelor's degree · under 35"],
                ["PhD", "master's degree · under 40"],
                ["Chinese-taught", "HSK Level 4 or above"],
                ["English-taught", "IELTS 6.0 or TOEFL 80 or above"],
                ["Bachelor's reference", "senior high school graduation · under 30 · HSK Level 4 (Chinese) / IELTS 6.0, TOEFL 80 (English) · CSCA scores"],
                ["Non-degree reference", "senior high school graduation · under 45"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Master's and PhD 8 items — submitted online, no post · bachelor's 9 (adding CSCA) · non-degree 6", "body": [
            _p("Master's and PhD applications have 8 documents: passport first page copy, notarised highest degree, transcripts, language certificate, study (research) plan, recommendation letter, Foreigner Physical Examination Form copy and non-criminal record certificate. Bachelor's adds CSCA scores, 9 items; non-degree courses have 6. All documents are uploaded to the online application system and no postal submission is accepted. After the document review, applicants attend an online interview."),
            _t(["No.", "Documents (master's and PhD)"], [
                ["1", "Passport first page copy"],
                ["2", "Notarised highest degree certificate"],
                ["3", "Transcripts"],
                ["4", "Language certificate"],
                ["5", "Study (research) plan"],
                ["6", "Recommendation letter"],
                ["7", "Foreigner Physical Examination Form copy"],
                ["8", "Non-criminal record certificate"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Document collection → online application → document review → online interview → visa application → registration", "body": [
            _p("Submit documents online through the university application system for international students. After the document review, applicants attend an online interview; admitted students apply for a visa and register. The exact application deadline follows the announcement in the online application system."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Registration fee 400 RMB · master's tuition 20,000–22,000 RMB a year · PhD 24,000–28,000 · dormitory 600–1,000 RMB a month · insurance 800 RMB a year", "body": [
            _t(["Item", "2027 international admissions guide"], [
                ["Master's tuition — humanities and management", "20,000 RMB a year"],
                ["Master's tuition — science and engineering", "22,000 RMB a year"],
                ["PhD tuition — humanities and management", "24,000 RMB a year"],
                ["PhD tuition — science and engineering", "28,000 RMB a year"],
                ["Bachelor's tuition", "humanities and management 18,000 RMB a year · science and engineering 20,000"],
                ["Non-degree tuition", "7,000 RMB a semester · 14,000 RMB a year"],
                ["Registration fee", "400 RMB per person"],
                ["Medical insurance", "400 RMB a semester · 800 RMB a year"],
                ["Dormitory", "type A 1,000 RMB a month · type B 800 · type C 600"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese Government Scholarship (full) · International Chinese Language Teacher Scholarship (full) · Hubei Provincial International Student Scholarship (full or partial) · Hubei University scholarship (partial)", "body": [
            _t(["Scholarship", "2027 international admissions guide"], [
                ["Chinese Government Scholarship", "bachelor's, master's, PhD · full funding · spring semester application"],
                ["International Chinese Language Teacher Scholarship", "non-degree, master's · full funding · spring semester application"],
                ["Hubei Provincial International Student Scholarship", "non-degree, bachelor's, master's, PhD, all majors · full or partial funding · spring and autumn application"],
                ["Hubei University International Student Scholarship", "all majors · partial funding · spring and autumn application"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Wuchang since 1931 · province-ministry co-built comprehensive university · 3 campuses over 1,500 mu · 8 ESI top 1% disciplines", "body": [
            _t(["Item", "Hubei University"], [
                ["Location", "Wuchang District, Wuhan, Hubei — Wuchang, Yangtze River New Area and Hankou campuses, over 1,500 mu"],
                ["History", "1931 Hubei Provincial College of Education → 1984 Hubei University → 2013 co-built by province and ministry"],
                ["Standing", "Hubei provincial key comprehensive university co-built with the Ministry of Education · Hubei 'domestic first-class university construction' university"],
                ["Size", "27 disciplinary schools · 68 undergraduate majors · 24,000 undergraduates · 13,000 graduate students (September 2026)"],
                ["Degrees", "11 first-level doctoral disciplines · 34 first-level master's disciplines · 25 professional master's degrees · 8 postdoctoral stations"],
                ["Disciplines", "Materials Science, Chemistry, Engineering, Plant and Animal Science, Environment/Ecology, Biology and Biochemistry, Geoscience and Social Sciences in ESI top 1%"],
                ["Priority", "Biology — Hubei 'first-class key discipline'"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/212", "label_zh": "다음 카페 요강 글 (V6Iw/212)", "label_en": "Cafe post (V6Iw/212)", "kind": "cafe"},
    ],
}


PAGES = [CTBU, CQUPT, HUBU]
