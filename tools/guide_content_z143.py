# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-29 13:00 동기화분 (1)

- 天津财经大学 2027 国际学生 硕士 — 카페 V6Iw/223
- 北京外国语大学 国际组织学院 2027 国际事务硕士（MIA）— 카페 V6Iw/224

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


TUFE = {
    "slug": "tufe-grad-2027",
    "cat": "grad",
    "order": 223,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/223",
    "checked": "2026. 12. 29",
    "title_zh": "天津财经大学 2027 年国际学生硕士招生 — 5 月 30 日截止，11 个学院 21 个专业，学费 26,000 元/年（含保险费），HSK 5 级",
    "title_en": "Tianjin University of Finance and Economics 2027 International Master's Admission — deadline 30 May 2027, 21 majors in 11 schools, tuition 26,000 RMB a year including insurance, HSK Level 5",
    "crumb_zh": "天津财经大学 国际学生硕士（2027）",
    "crumb_en": "Tianjin University of Finance and Economics — International Master's (2027)",
    "eyebrow_zh": "天津·河西区（珠江道 25 号）· 1958 年以南开大学经济管理专业为基础组建 — 新中国最早建立的财经大学之一 · 天津市属重点大学 · 天津市高水平特色大学建设高校 · 校园约 1,400 亩 · 全日制在校生 16,000 余人 · 一级学科博士点 3（应用经济学·工商管理学·管理科学与工程）· 博士后科研流动站 · 一级学科硕士点 9 · 硕士专业学位授权点 16 · 国家级一流本科专业建设点 19 · 国家级特色专业 5 · 1996 年起招收留学生，60 余国 1 万余人 / 2027 · 硕士（学制 3 年）· 11 个学院 21 个专业 / 申请 5 月 30 日截止 — 天津财经大学国际学生服务平台在线申请 / 非中国国籍 · 50 周岁以下 · 身心健康 · 学士学位 · HSK 5 级及以上 · 一定的英语应用能力 / 学费 26,000 元/学年（含保险费）· 宿舍 24·36 元/天（年付）· 28·42 元/天（学期付）· 40·60 元/天（日付）· 材料 11 项（学习计划 1,000 字以上 · 推荐信 2 封 · 5 分钟中文自我介绍视频）/ 中国政府奖学金高水平（B 类·机构代码 10070）2027-02-20 截止",
    "eyebrow_en": "HEXI DISTRICT, TIANJIN (25 ZHUJIANG AVENUE) · FOUNDED 1958 ON THE ECONOMICS AND MANAGEMENT PROGRAMMES OF NANKAI UNIVERSITY — ONE OF THE FIRST FINANCE-AND-ECONOMICS UNIVERSITIES OF NEW CHINA · TIANJIN MUNICIPAL KEY UNIVERSITY · TIANJIN HIGH-LEVEL CHARACTERISTIC UNIVERSITY · ABOUT 1,400 MU CAMPUS · 16,000+ FULL-TIME STUDENTS · 3 FIRST-LEVEL DOCTORAL DISCIPLINES (APPLIED ECONOMICS, BUSINESS ADMINISTRATION, MANAGEMENT SCIENCE AND ENGINEERING) · POSTDOCTORAL RESEARCH STATION · 9 FIRST-LEVEL MASTER'S DISCIPLINES · 16 PROFESSIONAL MASTER'S DEGREES · 19 NATIONAL FIRST-CLASS UNDERGRADUATE MAJORS · 5 NATIONAL CHARACTERISTIC MAJORS · INTERNATIONAL STUDENTS SINCE 1996, 10,000+ FROM 60+ COUNTRIES / 2027 · MASTER'S (3 YEARS) · 21 MAJORS IN 11 SCHOOLS / APPLICATION DEADLINE 30 MAY — ONLINE VIA THE TUFE INTERNATIONAL STUDENT SERVICE PLATFORM / NON-CHINESE NATIONALITY · UNDER 50 · PHYSICALLY AND MENTALLY HEALTHY · BACHELOR'S DEGREE · HSK LEVEL 5 OR ABOVE · CERTAIN ENGLISH PROFICIENCY / TUITION 26,000 RMB A YEAR (INSURANCE INCLUDED) · DORMITORY 24·36 RMB A DAY (ANNUAL), 28·42 (SEMESTER), 40·60 (DAILY) · 11 DOCUMENTS (STUDY PLAN 1,000+ CHARACTERS · 2 RECOMMENDATION LETTERS · 5-MINUTE CHINESE SELF-INTRODUCTION VIDEO) / CHINESE GOVERNMENT SCHOLARSHIP HIGH-LEVEL (TYPE B, AGENCY CODE 10070) DEADLINE 20 FEBRUARY 2027",
    "h1_zh": "天津财经大学 2027 年国际学生硕士招生",
    "h1_en": "Tianjin University of Finance and Economics: 2027 International Master's Admission",
    "sub_zh": "天津 · 1958 年 · 天津市属重点大学 · 11 个学院 21 个专业 · 学制 3 年 · 5 月 30 日截止 · HSK 5 级及以上 · 学费 26,000 元/年（含保险）· CSC 高水平 2027-02-20（10070）",
    "sub_en": "Tianjin · since 1958 · Tianjin municipal key university · 21 majors in 11 schools · 3 years · deadline 30 May · HSK Level 5 or above · tuition 26,000 RMB a year (insurance included) · CSC High-Level 20 February 2027 (10070)",
    "desc_zh": "天津财经大学 2027 年国际学生硕士招生：11 个学院 21 个专业，学制 3 年，5 月 30 日截止。非中国国籍、50 周岁以下、学士学位、HSK 5 级及以上。学费 26,000 元/学年（含保险费）。材料 11 项，含 1,000 字以上学习计划、2 封推荐信、5 分钟中文自我介绍视频。",
    "desc_en": "Tianjin University of Finance and Economics 2027 international master's admission: 21 majors in 11 schools, 3 years, deadline 30 May. Non-Chinese nationals aged 50 or under with a bachelor's degree and HSK Level 5 or above. Tuition 26,000 RMB a year including insurance. 11 documents including a study plan of 1,000+ characters, 2 recommendation letters and a 5-minute Chinese self-introduction video.",
    "lead_zh": "**天津财经大学（Tianjin University of Finance and Economics, TUFE）2027 年国际学生硕士招生**。学校是**天津市属重点大学**、天津市高水平特色大学建设高校，**1958 年**以南开大学经济管理专业为基础组建，是新中国最早建立的财经大学之一，校区位于**天津市河西区珠江道 25 号**，约 1,400 亩，距北京高铁约 30 分钟。学校以经济学、管理学为主，文、法、理、工、艺术学协调发展，全日制在校生 16,000 余人；设**应用经济学、工商管理学、管理科学与工程 3 个一级学科博士点**及博士后科研流动站，一级学科硕士点 9 个、专业硕士学位授权点 16 个，国家级一流本科专业建设点 19 个、国家级特色专业 5 个。学校 1996 年起招收留学生，至今已有俄罗斯、哈萨克斯坦、泰国、越南、韩国、英国、美国、加蓬等 60 余国 1 万余人就读。**2027 学年**，学校在 **11 个学院**招收**国际学生硕士 21 个专业**，**学制 3 年**，通过**天津财经大学国际学生服务平台**在线申请，**2027 年 5 月 30 日**截止。**申请资格**：非中国国籍、**50 周岁以下**、身心健康、**学士学位**、**HSK 5 级及以上**（《国际汉语能力标准》5 级，含 5 级），并具备一定的英语应用能力。**材料 11 项**：护照首页、学士学位证书及公证件、本科全程成绩单及公证件、HSK 5 级及以上证书、**1,000 字以上学习计划**、**2 封教授推荐信**、**5 万元人民币以上资金证明**、6 个月内无犯罪记录证明、《外国人体格检查表》（中文或英文填写，入学前 6 个月内）、**约 5 分钟中文自我介绍视频**及其他材料。**费用**：**学费 26,000 元/学年（含保险费）**；宿舍**年付 24 或 36 元/天、学期付 28 或 42 元/天、日付 40 或 60 元/天**。**奖学金**：**中国政府奖学金高水平（B 类，机构代码 10070）2027 年 2 月 20 日**截止，中文授课，资助学费、住宿、综合医疗保险及生活费（硕士每月 3,000 元、博士每月 3,500 元）；须在学校平台与 CSC 系统两处同时申请。",
    "lead_en": "**Tianjin University of Finance and Economics (TUFE) 2027 international master's admission**. TUFE is a **Tianjin municipal key university** and a Tianjin high-level characteristic university, founded in **1958** on the economics and management programmes of Nankai University as one of the first finance-and-economics universities of New China. Its campus at **25 Zhujiang Avenue, Hexi District, Tianjin** covers about 1,400 mu, about 30 minutes from Beijing by high-speed rail. Economics and management lead, with literature, law, science, engineering and art developing alongside, and 16,000+ full-time students. It has **3 first-level doctoral disciplines — Applied Economics, Business Administration and Management Science and Engineering** — with a postdoctoral research station, 9 first-level master's disciplines, 16 professional master's degrees, 19 national first-class undergraduate majors and 5 national characteristic majors. The university has taken international students since 1996, with 10,000+ students from 60+ countries including Russia, Kazakhstan, Thailand, Vietnam, Korea, the United Kingdom, the United States and Gabon. **For 2027** it admits **international master's students in 21 majors across 11 schools**, a **3-year** programme, applied online through the **TUFE International Student Service Platform** with a deadline of **30 May 2027**. **Eligibility**: non-Chinese nationality, **under 50**, physically and mentally healthy, a **bachelor's degree**, **HSK Level 5 or above** (Level 5 of the Chinese Language Proficiency Scales for Speakers of Other Languages, inclusive) and a working command of English. **11 documents**: passport first page, bachelor's degree certificate and notarised copy, transcripts of all undergraduate years and notarised copy, HSK Level 5 or above certificate, **study plan of 1,000+ characters**, **2 professor recommendation letters**, **proof of funds of 50,000 RMB or more**, non-criminal record issued within 6 months, the **Foreigner Physical Examination Form** (in Chinese or English, completed within 6 months before entry) and a **Chinese self-introduction video of about 5 minutes**. **Costs**: **tuition 26,000 RMB a year including insurance**; dormitory **24 or 36 RMB a day on annual payment, 28 or 42 on semester payment, 40 or 60 on daily payment**. **Scholarship**: the **Chinese Government Scholarship High-Level programme (Type B, agency code 10070)** closes on **20 February 2027**; it is Chinese-taught and covers tuition, dormitory, comprehensive medical insurance and a stipend (master's 3,000, PhD 3,500 RMB a month), and you must apply both on the university platform and in the CSC system.",
    "tags_zh": [
        "2027 · 硕士（学制 3 年）· 11 个学院 21 个专业 · 申请 5 月 30 日截止 · 天津财经大学国际学生服务平台在线申请 · 材料审核 → 学校考核（时间另行通知）→ 录取通知书",
        "非中国国籍 · 50 周岁以下 · 身心健康 · 学士学位 · HSK 5 级及以上《国际汉语能力标准》· 一定的英语应用能力",
        "材料 11 项：护照首页 · 学士学位证书及公证件 · 本科全程成绩单及公证件 · HSK 5 级及以上证书 · 学习计划 1,000 字以上 · 教授推荐信 2 封 · 资金证明 5 万元以上 · 无犯罪记录 6 个月内 · 外国人体格检查表（6 个月内）· 5 分钟中文自我介绍视频 · 其他材料",
        "学费 26,000 元/学年（含保险费）· 宿舍 年付 24·36 元/天 · 学期付 28·42 元/天 · 日付 40·60 元/天 · 中国政府奖学金高水平 B 类·机构代码 10070·2027-02-20 截止 · 生活费 硕士每月 3,000 元",
    ],
    "tags_en": [
        "2027 · master's (3 years) · 21 majors in 11 schools · deadline 30 May · online via the TUFE International Student Service Platform · document review → university assessment (date notified separately) → admission notice",
        "Non-Chinese nationality · under 50 · physically and mentally healthy · bachelor's degree · HSK Level 5 or above · certain English proficiency",
        "11 documents: passport first page · bachelor's degree and notarised copy · all undergraduate transcripts and notarised copy · HSK Level 5 certificate · study plan 1,000+ characters · 2 professor recommendation letters · proof of funds 50,000 RMB+ · non-criminal record within 6 months · Foreigner Physical Examination Form (within 6 months) · 5-minute Chinese self-introduction video · other documents",
        "Tuition 26,000 RMB a year (insurance included) · dormitory 24·36 RMB a day annually, 28·42 semester, 40·60 daily · Chinese Government Scholarship High-Level Type B, agency code 10070, deadline 20 February 2027 · stipend about 3,000 RMB a month for master's",
    ],
    "facts_zh": [
        ["学校", "**天津财经大学（Tianjin University of Finance and Economics, TUFE）** · 天津市河西区珠江道 25 号 · 距北京高铁约 30 分钟 · 1958 年以南开大学经济管理专业为基础组建 — 新中国最早建立的财经大学之一 · 天津市属重点大学 · 天津市高水平特色大学建设高校 · 校园约 1,400 亩 · 全日制在校生 16,000 余人 · 一级学科博士点 3（应用经济学·工商管理学·管理科学与工程）及博士后流动站 · 一级学科硕士点 9 · 硕士专业学位授权点 16 · 国家级一流本科专业建设点 19 · 国家级特色专业 5 · 1996 年起招收留学生，60 余国 1 万余人"],
        ["项目", "**2027 年国际学生硕士** — 11 个学院 · 21 个专业 · 学制 3 年 · 中文授课"],
        ["申请时间", "**5 月 30 日截止**（在线申请平台关闭）· 天津财经大学国际学生服务平台在线提交 · 材料审核 → 学校考核（具体时间与方式另行通知）→ 录取通知书"],
        ["申请资格", "非中国国籍国民 · **50 周岁以下** · 身心健康 · 学士学位（本科毕业）· **HSK 5 级及以上**（《国际汉语能力标准》5 级含 5 级）· 具备一定的英语应用能力 · 学制 3 年"],
        ["申请材料", "**11 项**：① 护照首页 ② 学士学位证书原件及公证件（预毕业生交学校预毕业证明，录取后补交）③ 本科全程成绩单原件及公证件（预毕业生交至今成绩单）④ HSK 5 级及以上证书 ⑤ 学习计划 1,000 字以上 ⑥ 教授 2 人推荐信 ⑦ 资金证明 5 万元人民币以上（等值外币）存款证明 ⑧ 无犯罪记录证明（申请前 6 个月内签发）⑨《外国人体格检查表》（中文或英文，入学前 6 个月内检查）⑩ 约 5 分钟中文自我介绍视频 ⑪ 其他相关材料（获奖证书·论文·结业证书·在职证明等）"],
        ["费用", "**学费 26,000 元/学年（含保险费）** · 宿舍 年付 24·36 元/天 · 学期付 28·42 元/天 · 日付 40·60 元/天 · 以人民币计价"],
        ["奖学金", "**中国政府奖学金高水平（B 类）** 机构代码 10070 · **2027-02-20 截止** · 中文授课 · 学费·宿舍·综合医疗保险·生活费（硕士每月 3,000 元·博士每月 3,500 元）· 学校平台与 CSC 系统两处均须申请 · HSK 4 级但未达 HSK 5 级 180 分者先读 1 年汉语补习"],
    ],
    "facts_en": [
        ["University", "**Tianjin University of Finance and Economics (TUFE)** · 25 Zhujiang Avenue, Hexi District, Tianjin · about 30 minutes from Beijing by high-speed rail · founded 1958 on the economics and management programmes of Nankai University — one of the first finance-and-economics universities of New China · Tianjin municipal key university · Tianjin high-level characteristic university · about 1,400 mu campus · 16,000+ full-time students · 3 first-level doctoral disciplines (Applied Economics, Business Administration, Management Science and Engineering) with a postdoctoral station · 9 first-level master's disciplines · 16 professional master's degrees · 19 national first-class undergraduate majors · 5 national characteristic majors · international students since 1996, 10,000+ from 60+ countries"],
        ["Programmes", "**2027 international master's** — 11 schools · 21 majors · 3 years · Chinese-taught"],
        ["Timeline", "**Deadline 30 May** (online platform closes) · apply online via the TUFE International Student Service Platform · document review → university assessment (date and format notified separately) → admission notice"],
        ["Eligibility", "Non-Chinese nationals · **under 50** · physically and mentally healthy · bachelor's degree · **HSK Level 5 or above** · certain English proficiency · 3-year programme"],
        ["Documents", "**11 items**: ① passport first page ② bachelor's degree certificate and notarised copy (pre-graduates submit the school's pre-graduation certificate and complete the degree later) ③ transcripts of all undergraduate years and notarised copy (pre-graduates submit transcripts to date) ④ HSK Level 5 or above certificate ⑤ study plan of 1,000+ characters ⑥ 2 professor recommendation letters ⑦ deposit certificate of 50,000 RMB or more (or equivalent foreign currency) ⑧ non-criminal record issued within 6 months before application ⑨ Foreigner Physical Examination Form (Chinese or English, checked within 6 months before entry) ⑩ Chinese self-introduction video of about 5 minutes ⑪ other supporting documents (awards, papers, certificates, employment proof)"],
        ["Costs", "**Tuition 26,000 RMB a year (insurance included)** · dormitory 24·36 RMB a day on annual payment, 28·42 on semester payment, 40·60 on daily payment · priced in RMB"],
        ["Scholarship", "**Chinese Government Scholarship High-Level (Type B)** agency code 10070 · **deadline 20 February 2027** · Chinese-taught · tuition, dormitory, comprehensive medical insurance and stipend (master's 3,000, PhD 3,500 RMB a month) · apply both on the university platform and in the CSC system · HSK Level 4 below 180 at Level 5 must first take a one-year Chinese preparatory course"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 · 硕士（3 年）· 11 个学院 21 个专业 · 5 月 30 日截止 · 学费 26,000 元/年（含保险）", "body": [
            _t(["项目", "2027 天津财经大学国际学生硕士招生标准"], [
                ["招生类别", "硕士（学制 3 年）"],
                ["招生规模", "11 个学院 · 21 个专业"],
                ["授课语言", "中文（HSK 5 级及以上）"],
                ["申请截止", "5 月 30 日（在线申请平台关闭）"],
                ["学费", "26,000 元 / 学年（含保险费）"],
                ["宿舍", "24·36 元/天（年付）· 28·42 元/天（学期付）· 40·60 元/天（日付）"],
                ["申请方式", "天津财经大学国际学生服务平台在线提交"],
                ["审核流程", "材料审核 → 学校考核（时间与方式另行通知）→ 录取通知书"],
                ["学校地址", "天津市河西区珠江道 25 号"],
                ["奖学金", "中国政府奖学金高水平（B 类·机构代码 10070）2027-02-20 截止"],
            ]),
            _t(["学院", "硕士专业", "研究方向"], [
                ["001 经济学院", "理论经济学（020100）", "政治经济学 · 西方经济学 · 世界经济 · 人口、资源与环境经济学"],
                ["001 经济学院", "国际贸易学（020206）· 劳动经济学（020207）", "不区分研究方向"],
                ["002 财税与公共管理学院", "财政学（020203）· 公共管理学（120400）", "不区分研究方向"],
                ["003 金融学院", "金融学（020204）", "不区分研究方向"],
                ["004 商学院", "区域经济学（020202）· 产业经济学（020205）· 工商管理学（120200）", "不区分研究方向"],
                ["005 会计学院", "会计学（120201）", "不区分研究方向"],
                ["006 统计学院", "国民经济学（020201）· 统计学（020208）· 计量经济学（020209）", "不区分研究方向"],
                ["007 法学院", "法律经济学（0202Z1）· 法学（030100）", "法学 — 法律史 · 刑法学 · 民商法学 · 经济法学 · 国际法学"],
                ["008 马克思主义学院", "马克思主义理论（030500）", "不区分研究方向"],
                ["009 人文学院", "英语语言文学（050201）· 日语语言文学（050205）· 外国语言学及应用语言学（050211）", "不区分研究方向"],
                ["010 理工学院", "应用数学（070104）", "不区分研究方向"],
                ["011 管理科学与工程学院", "管理科学与工程（120100）", "不区分研究方向"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "非中国国籍 · 50 周岁以下 · 学士学位 · HSK 5 级及以上 · 一定的英语应用能力", "body": [
            _t(["项目", "2027 招生标准"], [
                ["国籍", "非中国国籍国民"],
                ["年龄", "50 周岁以下"],
                ["健康", "身心健康"],
                ["学历", "学士学位（本科毕业）— 学历与成绩证明须提交公证件"],
                ["中文", "HSK 5 级及以上 —《国际汉语能力标准》5 级（含 5 级）以上"],
                ["英语", "具备一定的英语应用能力"],
                ["学制", "硕士 3 年"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "材料 11 项 — 学习计划 1,000 字以上 · 推荐信 2 封 · 5 分钟中文自我介绍视频 · 资金证明 5 万元以上", "body": [
            _p("申请材料共 11 项：护照首页、学士学位证书及公证件、本科全程成绩单及公证件、HSK 5 级及以上证书、1,000 字以上学习计划、教授 2 人推荐信、5 万元以上资金证明、6 个月内无犯罪记录证明、《外国人体格检查表》、约 5 分钟中文自我介绍视频及其他相关材料。尚未毕业的申请人提交就读学校的预毕业证明与至今成绩单，录取后补交学位证书、公证件与完整成绩单。"),
            _t(["序号", "提交材料 11 项"], [
                ["1", "护照首页扫描件 — 有效期内的普通护照"],
                ["2", "学士学位证书原件与公证件扫描件（预毕业生：就读学校预毕业证明；录取后补交学士学位证书·公证件扫描件）"],
                ["3", "本科全程成绩单原件与公证件扫描件（预毕业生：至今成绩单；录取后补交完整成绩单）"],
                ["4", "HSK 5 级及以上证书"],
                ["5", "学习计划 — 自我介绍、以往学习经历、中国留学计划，1,000 字以上"],
                ["6", "教授 2 人推荐信"],
                ["7", "资金证明 — 5 万元人民币以上（等值外币）存款证明"],
                ["8", "无犯罪记录证明 — 申请前 6 个月内签发"],
                ["9", "《外国人体格检查表》— 中文或英文填写，入学前 6 个月内检查结果有效"],
                ["10", "约 5 分钟的中文自我介绍视频 — 基本信息、学术背景、核心经历、中文能力、跨文化适应力、留学动机、研究计划等"],
                ["11", "其他相关材料 — 获奖证书、发表论文、结业证书、在职证明等"],
            ]),
            _n("体格检查表、无犯罪记录证明、资金证明与自我介绍视频是韩国学生最容易漏交的四项，建议提前 2 个月开始准备。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 材料审核 → 学校考核 → 录取通知书", "body": [
            _p("在天津财经大学国际学生服务平台在线提交申请材料，**5 月 30 日截止**。学校收到材料后进行综合评估；通过材料审核的申请人参加学校组织的考核，具体时间与方式另行通知；考核通过后由学校发放录取通知书（入学许可）。"),
            _p("申请 **中国政府奖学金高水平（B 类·机构代码 10070）** 的申请人，须同时在天津财经大学国际学生服务平台与中国政府奖学金管理信息系统（CSC）两处申请，两系统填写内容须一致，**2027 年 2 月 20 日**截止。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 26,000 元/学年（含保险费）· 宿舍 24~60 元/天 · 按支付方式计价", "body": [
            _t(["项目", "2027 标准"], [
                ["学费", "26,000 元 / 学年（含保险费）"],
                ["宿舍 — 按年支付", "24 元 或 36 元 / 天"],
                ["宿舍 — 按学期支付", "28 元 或 42 元 / 天"],
                ["宿舍 — 按日支付", "40 元 或 60 元 / 天"],
                ["结算", "宿舍费按年付、学期付、日付三种方式中选定的方式结算"],
                ["货币", "以上均以人民币计价"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金高水平 B 类 · 机构代码 10070 · 2027-02-20 截止 · 生活费硕士每月 3,000 元", "body": [
            _t(["奖学金", "2027 标准"], [
                ["中国政府奖学金高水平（B 类）", "机构代码 10070 · 2027 年 2 月 20 日截止 · 中文授课 · 学费·宿舍·综合医疗保险·生活费（硕士每月 3,000 元·博士每月 3,500 元）"],
                ["申请系统", "天津财经大学国际学生服务平台与中国政府奖学金管理信息系统（CSC）两处均须申请，两系统内容须一致"],
                ["HSK 补充", "HSK 4 级但未达到 HSK 5 级 180 分者，须先读 1 年汉语补习课程"],
                ["选拔程序", "材料审核 → 学校笔试·面试 → 3 月底推荐名单 → 国家留学基金管理委员会评审 → 7 月底录取通知书·JW201"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1958 年 · 天津市属重点大学 · 3 个一级学科博士点 · 1996 年起招收留学生 — 60 余国 1 万余人", "body": [
            _t(["项目", "天津财经大学（TUFE）"], [
                ["位置", "天津市河西区珠江道 25 号 — 距北京高铁约 30 分钟"],
                ["创建", "1958 年 — 以南开大学经济管理专业为基础组建，新中国最早建立的财经大学之一"],
                ["性质", "以经济学、管理学为主，文学·法学·理学·工学·艺术学协调发展的多科性大学 · 天津市属重点大学 · 天津市高水平特色大学建设高校"],
                ["规模", "校园约 1,400 亩 · 全日制在校生 16,000 余人"],
                ["学位点", "应用经济学·工商管理学·管理科学与工程 3 个一级学科博士点及博士后科研流动站 · 一级学科硕士点 9 个 · 专业硕士学位授权点 16 个"],
                ["本科", "国家级一流本科专业建设点 19 个 · 国家级特色专业 5 个"],
                ["留学生", "1996 年起招收留学生 — 至今俄罗斯·哈萨克斯坦·泰国·越南·韩国·英国·美国·加蓬等 60 余国 1 万余人就读"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 · master's (3 years) · 21 majors in 11 schools · deadline 30 May · tuition 26,000 RMB a year (insurance included)", "body": [
            _t(["Item", "2027 TUFE international master's admissions standard"], [
                ["Level", "Master's (3 years)"],
                ["Scale", "11 schools · 21 majors"],
                ["Teaching language", "Chinese (HSK Level 5 or above)"],
                ["Deadline", "30 May (online platform closes)"],
                ["Tuition", "26,000 RMB a year (insurance included)"],
                ["Dormitory", "24·36 RMB a day (annual payment) · 28·42 (semester) · 40·60 (daily)"],
                ["Application", "Submitted online via the TUFE International Student Service Platform"],
                ["Process", "Document review → university assessment (date and format notified separately) → admission notice"],
                ["Address", "25 Zhujiang Avenue, Hexi District, Tianjin"],
                ["Scholarship", "Chinese Government Scholarship High-Level (Type B, agency code 10070) deadline 20 February 2027"],
            ]),
            _t(["School", "Master's majors", "Research directions"], [
                ["001 School of Economics", "Theoretical Economics (020100)", "Political economy · Western economics · World economy · Population, resources and environmental economics"],
                ["001 School of Economics", "International Trade (020206) · Labor Economics (020207)", "No separate directions"],
                ["002 School of Public Finance and Public Administration", "Public Finance (020203) · Public Administration (120400)", "No separate directions"],
                ["003 School of Finance", "Finance (020204)", "No separate directions"],
                ["004 Business School", "Regional Economics (020202) · Industrial Economics (020205) · Business Administration (120200)", "No separate directions"],
                ["005 School of Accounting", "Accounting (120201)", "No separate directions"],
                ["006 School of Statistics", "National Economics (020201) · Statistics (020208) · Econometrics (020209)", "No separate directions"],
                ["007 Law School", "Law and Economics (0202Z1) · Law (030100)", "Law — legal history · criminal law · civil and commercial law · economic law · international law"],
                ["008 School of Marxism", "Marxist Theory (030500)", "No separate directions"],
                ["009 School of Humanities", "English Language and Literature (050201) · Japanese Language and Literature (050205) · Foreign Linguistics and Applied Linguistics (050211)", "No separate directions"],
                ["010 School of Science", "Applied Mathematics (070104)", "No separate directions"],
                ["011 School of Management Science and Engineering", "Management Science and Engineering (120100)", "No separate directions"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Non-Chinese nationality · under 50 · bachelor's degree · HSK Level 5 or above · working English", "body": [
            _t(["Item", "2027 admissions standard"], [
                ["Nationality", "Non-Chinese national"],
                ["Age", "Under 50"],
                ["Health", "Physically and mentally healthy"],
                ["Education", "Bachelor's degree — degree and transcript documents must be notarised"],
                ["Chinese", "HSK Level 5 or above — Level 5 (inclusive) of the Chinese Language Proficiency Scales"],
                ["English", "A working command of English"],
                ["Duration", "Master's 3 years"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "11 documents — study plan 1,000+ characters · 2 recommendation letters · 5-minute Chinese self-introduction video · proof of funds 50,000 RMB+", "body": [
            _p("The 11 documents are the passport first page, bachelor's degree certificate and notarised copy, transcripts of all undergraduate years and notarised copy, HSK Level 5 or above certificate, a study plan of 1,000+ characters, 2 professor recommendation letters, proof of funds of 50,000 RMB or more, a non-criminal record issued within 6 months, the Foreigner Physical Examination Form, a Chinese self-introduction video of about 5 minutes, and other supporting documents. Applicants who have not yet graduated submit their school's pre-graduation certificate and transcripts to date, and complete the degree certificate, notarised copy and full transcripts after admission."),
            _t(["No.", "11 submitted documents"], [
                ["1", "Scanned passport first page — valid ordinary passport"],
                ["2", "Scanned bachelor's degree certificate and notarised copy (pre-graduates: pre-graduation certificate; complete the degree certificate and notarised copy after admission)"],
                ["3", "Scanned transcripts of all undergraduate years and notarised copy (pre-graduates: transcripts to date; complete full transcripts after admission)"],
                ["4", "HSK Level 5 or above certificate"],
                ["5", "Study plan — self-introduction, past learning experience and study plan in China, 1,000+ characters"],
                ["6", "2 professor recommendation letters"],
                ["7", "Proof of funds — deposit certificate of 50,000 RMB or more (or equivalent foreign currency)"],
                ["8", "Non-criminal record — issued within 6 months before application"],
                ["9", "Foreigner Physical Examination Form — in Chinese or English, examination within 6 months before entry"],
                ["10", "Chinese self-introduction video of about 5 minutes — basic details, academic background, key experience, Chinese ability, cross-cultural adaptability, motivation and research plan"],
                ["11", "Other supporting documents — awards, published papers, completion certificates, employment proof"],
            ]),
            _n("The medical form, non-criminal record, proof of funds and the video are the four items Korean applicants most often miss; start preparing about two months ahead."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Online application → document review → university assessment → admission notice", "body": [
            _p("Submit the application online through the TUFE International Student Service Platform by **30 May**. The university assesses the submitted documents comprehensively; applicants who pass the document review take part in the university's assessment, with the date and format notified separately; those who pass receive the admission notice."),
            _p("Applicants for the **Chinese Government Scholarship High-Level programme (Type B, agency code 10070)** must also apply in the China Scholarship Council (CSC) system with identical information; the deadline is **20 February 2027**."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition 26,000 RMB a year (insurance included) · dormitory 24–60 RMB a day · priced by payment method", "body": [
            _t(["Item", "2027 standard"], [
                ["Tuition", "26,000 RMB a year (insurance included)"],
                ["Dormitory — annual payment", "24 or 36 RMB a day"],
                ["Dormitory — semester payment", "28 or 42 RMB a day"],
                ["Dormitory — daily payment", "40 or 60 RMB a day"],
                ["Settlement", "Dormitory fees are settled by the chosen method: annual, semester or daily"],
                ["Currency", "All amounts are in RMB"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese Government Scholarship High-Level Type B · agency code 10070 · deadline 20 February 2027 · stipend 3,000 RMB a month for master's", "body": [
            _t(["Scholarship", "2027 standard"], [
                ["Chinese Government Scholarship High-Level (Type B)", "agency code 10070 · deadline 20 February 2027 · Chinese-taught · tuition, dormitory, comprehensive medical insurance and stipend (master's 3,000, PhD 3,500 RMB a month)"],
                ["Application systems", "apply both on the TUFE International Student Service Platform and in the China Scholarship Council (CSC) system; the two must match"],
                ["HSK condition", "HSK Level 4 but below 180 at Level 5 requires a one-year Chinese preparatory course first"],
                ["Selection", "document review → university written test and interview → recommendation list end of March → CSC review → admission notice and JW201 end of July"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1958 · Tianjin municipal key university · 3 first-level doctoral disciplines · international students since 1996 — 10,000+ from 60+ countries", "body": [
            _t(["Item", "Tianjin University of Finance and Economics (TUFE)"], [
                ["Location", "25 Zhujiang Avenue, Hexi District, Tianjin — about 30 minutes from Beijing by high-speed rail"],
                ["Founded", "1958 — built on the economics and management programmes of Nankai University; one of the first finance-and-economics universities of New China"],
                ["Character", "Economics and management lead, with literature, law, science, engineering and art developing alongside · Tianjin municipal key university · Tianjin high-level characteristic university"],
                ["Size", "about 1,400 mu campus · 16,000+ full-time students"],
                ["Degrees", "3 first-level doctoral disciplines (Applied Economics, Business Administration, Management Science and Engineering) with a postdoctoral research station · 9 first-level master's disciplines · 16 professional master's degrees"],
                ["Undergraduate", "19 national first-class undergraduate majors · 5 national characteristic majors"],
                ["International students", "Since 1996 — 10,000+ students from 60+ countries including Russia, Kazakhstan, Thailand, Vietnam, Korea, the UK, the US and Gabon"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/223", "label_zh": "다음 카페 요강 글 (V6Iw/223)", "label_en": "Cafe post (V6Iw/223)", "kind": "cafe"},
    ],
}


BFSU = {
    "slug": "bfsu-mia-2027",
    "cat": "grad",
    "order": 224,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/224",
    "checked": "2026. 12. 29",
    "title_zh": "北京外国语大学 2027 年国际组织学院国际事务硕士（MIA）国际学生招生 — 5 月 31 日截止，国际组织·外交事务·国际文化交流 3 个方向，学费 30,000 元/年，HSK 5 级 180 与 IELTS 6.5",
    "title_en": "Beijing Foreign Studies University 2027 Master of International Affairs (MIA), School of International Organizations — deadline 31 May 2027, 3 tracks, tuition 30,000 RMB a year, HSK Level 5 180 and IELTS 6.5",
    "crumb_zh": "北京外国语大学 国际组织学院 国际事务硕士（MIA，2027）",
    "crumb_en": "Beijing Foreign Studies University — School of International Organizations, MIA (2027)",
    "eyebrow_zh": "北京·海淀区西三环北路 19 号（西校区）· 1941 年延安建校 — 中国人民抗日军政大学第三分校俄文队 · 1994 年定名北京外国语大学 · 教育部直属 · 211 工程 · 985 优势学科创新平台 · 双一流（外国语言文学）· 开设外语 101 种 · 本科专业 125 个（国家级一流本科专业 54 个）· 一级学科博士点 5 个 · 博士专业学位点 1 个（翻译）· 一级学科硕士点 13 个 · 硕士专业学位点 10 个 · 本科 6,000 余人·研究生 4,500 余人·国际学生 1,400 余人 · 2025 QS 语言学第 18 位 · 2024 年来华留学生高等教育质量再认证 A 级 · 驻外大使 500 余人·总领事 150 余人 / 2027 国际事务硕士（MIA·专业代码 0355）· 学制 2 年 · 国际组织 · 外交事务 · 国际文化交流 3 个方向 / 申请 2027-05-31 截止 · 北京外国语大学国际学生在线服务系统 · 申请语言中文或英文 / 学士学位 · HSK 5 级 180 以上 · IELTS 6.5 或同等 · 面试合格 · 护照有效期至 2027-10-01 之后 / 学费 30,000 元/年（两年 60,000 元）· 申请费 800 元（不退）/ 国际组织学院 — 国内首个实体国际组织学院 · 国际组织人才培养 16 年 · 15 期硕士累计 460 余人",
    "eyebrow_en": "HAIDIAN DISTRICT, BEIJING (19 WEST THIRD RING NORTH ROAD, WEST CAMPUS) · FOUNDED 1941 IN YAN'AN AS THE RUSSIAN TEAM OF THE 3RD BRANCH OF THE CHINESE PEOPLE'S ANTI-JAPANESE MILITARY AND POLITICAL UNIVERSITY · NAMED BEIJING FOREIGN STUDIES UNIVERSITY IN 1994 · UNDER THE MINISTRY OF EDUCATION · PROJECT 211 · 985 DISCIPLINE INNOVATION PLATFORM · DOUBLE FIRST-CLASS (FOREIGN LANGUAGES AND LITERATURE) · 101 FOREIGN LANGUAGES TAUGHT · 125 UNDERGRADUATE MAJORS (54 NATIONAL FIRST-CLASS) · 5 FIRST-LEVEL DOCTORAL DISCIPLINES · 1 PROFESSIONAL DOCTORATE (TRANSLATION) · 13 FIRST-LEVEL MASTER'S DISCIPLINES · 10 PROFESSIONAL MASTER'S DEGREES · 6,000+ UNDERGRADUATES, 4,500+ GRADUATES, 1,400+ INTERNATIONAL STUDENTS · QS 2025 LINGUISTICS 18TH · 2024 QUALITY RECERTIFICATION GRADE A · 500+ AMBASSADORS AND 150+ CONSULS-GENERAL / 2027 MASTER OF INTERNATIONAL AFFAIRS (MIA, CODE 0355) · 2 YEARS · 3 TRACKS: INTERNATIONAL ORGANIZATIONS, DIPLOMATIC AFFAIRS, INTERNATIONAL CULTURAL EXCHANGE / APPLICATION DEADLINE 31 MAY 2027 · BFSU INTERNATIONAL STUDENT ONLINE SERVICE SYSTEM · APPLY IN CHINESE OR ENGLISH / BACHELOR'S DEGREE · HSK LEVEL 5 180+ · IELTS 6.5 OR EQUIVALENT · INTERVIEW PASS · PASSPORT VALID AFTER 1 OCTOBER 2027 / TUITION 30,000 RMB A YEAR (60,000 FOR TWO YEARS) · APPLICATION FEE 800 RMB (NON-REFUNDABLE) / SCHOOL OF INTERNATIONAL ORGANIZATIONS — CHINA'S FIRST SUBSTANTIVE SCHOOL OF INTERNATIONAL ORGANIZATIONS · 16 YEARS TRAINING INTERNATIONAL ORGANIZATION TALENT · 460+ STUDENTS ACROSS 15 MASTER'S COHORTS",
    "h1_zh": "北京外国语大学 国际组织学院 2027 年国际事务硕士（MIA）国际学生招生",
    "h1_en": "Beijing Foreign Studies University: 2027 Master of International Affairs (MIA) at the School of International Organizations",
    "sub_zh": "北京 · 1941 年 · 教育部直属·211·双一流 · 国际组织学院 · MIA 学制 2 年 · 3 个方向 · 2027-05-31 截止 · HSK 5 级 180 + IELTS 6.5 · 学费 30,000 元/年 · 申请费 800 元",
    "sub_en": "Beijing · since 1941 · Ministry of Education · Project 211 · Double First-Class · School of International Organizations · MIA 2 years · 3 tracks · deadline 31 May 2027 · HSK Level 5 180 + IELTS 6.5 · tuition 30,000 RMB a year · application fee 800 RMB",
    "desc_zh": "北京外国语大学国际组织学院 2027 年国际事务硕士（MIA）国际学生招生：国际组织、外交事务、国际文化交流 3 个方向，学制 2 年，2027 年 5 月 31 日截止。要求学士学位、HSK 5 级 180 分以上、IELTS 6.5 或同等英语水平并通过面试。学费 30,000 元/年，申请费 800 元不退。",
    "desc_en": "Beijing Foreign Studies University, School of International Organizations, 2027 Master of International Affairs (MIA) for international students: three tracks in international organizations, diplomatic affairs and international cultural exchange; 2 years; deadline 31 May 2027. Requires a bachelor's degree, HSK Level 5 180+, IELTS 6.5 or equivalent and a passed interview. Tuition 30,000 RMB a year; application fee 800 RMB non-refundable.",
    "lead_zh": "**北京外国语大学（Beijing Foreign Studies University, BFSU）国际组织学院 2027 年国际事务硕士（Master of International Affairs, MIA）国际学生招生**。国际事务硕士是国家新设的专业硕士学位（代码 0355），由**国内首个实体国际组织学院**——北外国际组织学院运营，**2024 年**获批学位点后首次招收国际学生。学院以政治学及相关学科为基础，培养面向国际组织、政府部门、教育科研机构、涉外企业与涉外社会组织所需的国际事务人才。学校是**教育部直属、211 工程、985 优势学科创新平台、双一流**高校，**1941 年**创建于延安，1994 年定名，开设外语 101 种，覆盖与中国建交的 183 个国家的官方语言；2025 QS 世界大学学科排名语言学第 18 位，已培养驻外大使 500 余名、总领事 150 余名，被称为「共和国外交官的摇篮」。**2027 年 MIA** 设**国际组织、外交事务、国际文化交流 3 个方向**，**学制 2 年**，2027 年 9 月入学，授课语言为**中文或中英双语**，申请语言可选中文或英文。**申请**通过北外国际学生在线服务系统，**2027 年 5 月 31 日**截止。**资格**：学士学位（不限专业）、**HSK 5 级 180 分以上**（成绩有效 2 年）、**IELTS 6.5 或同等英语水平**、面试合格；护照须在 **2027 年 10 月 1 日**之后仍有效。**材料**：护照照片页、学士学位证书、本科成绩单、HSK 5 级与 IELTS 成绩、**1,500 字以上研究计划**（中文或英文）、**2 封推荐信**（相关领域教授或副教授）、简历、担保书、入学承诺书、学术成果及其他证明，所有证明须为清晰彩色扫描件。**课程**：必修 7 门（政治学导论、全球治理：理论与实践、国际事务研究方法、国际公共政策、国际组织理论与实践、国际文化交流理论、国际事务与全球治理专题）与选修 12 门。**费用**：**学费 30,000 元/年（两年 60,000 元）**，**申请费 800 元（不退）**。",
    "lead_en": "**Beijing Foreign Studies University (BFSU), School of International Organizations — 2027 Master of International Affairs (MIA) for international students**. The MIA is a newly established professional master's degree in China (code 0355), run by BFSU's School of International Organizations, the country's first substantive school of its kind, which first admitted international students after the degree was approved in **2024**. Built on politics and related disciplines, it trains international affairs professionals for international organizations, government ministries, education and research institutions, and enterprises and social organizations with overseas portfolios. BFSU is a **Ministry of Education-affiliated, Project 211, 985 Discipline Innovation Platform and Double First-Class** university, founded in **1941 in Yan'an** and named in 1994. It teaches 101 foreign languages covering the official languages of 183 countries with diplomatic ties to China; it ranked 18th in Linguistics in the 2025 QS World University Rankings by Subject and has produced 500+ ambassadors and 150+ consuls-general, earning the name 'cradle of diplomats of the Republic'. The **2027 MIA** offers **three tracks — International Organizations, Diplomatic Affairs and International Cultural Exchange** — over **2 years** starting in September 2027; teaching is in **Chinese or Chinese-English bilingual**, and you may apply in Chinese or English. Applications go through the BFSU International Student Online Service System, **closing 31 May 2027**. **Eligibility**: a bachelor's degree (any major), **HSK Level 5 180 or above** (score valid for 2 years), **IELTS 6.5 or equivalent**, and a passed admission interview; your passport must remain valid after **1 October 2027**. **Documents**: passport photo page, bachelor's degree, undergraduate transcripts, HSK Level 5 and IELTS scores, a **research plan of 1,500+ characters** (Chinese or English), **2 recommendation letters** from a professor or associate professor in a related field, CV, guarantee letter, enrolment pledge, academic achievements and other proof — all certificates as clear colour scans, not photographs. **Curriculum**: 7 compulsory courses (Introduction to Political Science; Global Governance: Theory and Practice; Research Methods for International Affairs; International Public Policy; International Organizations: Theory and Practice; Theory of International Cultural Exchange; Special Topics in International Affairs and Global Governance) and 12 electives. **Costs**: **tuition 30,000 RMB a year (60,000 RMB for two years)** and a **non-refundable application fee of 800 RMB**.",
    "tags_zh": [
        "2027 · 国际事务硕士（MIA·专业代码 0355）· 国际组织学院 · 学制 2 年 · 国际组织 · 外交事务 · 国际文化交流 3 个方向 · 申请 2027-05-31 截止 · 申请语言中文或英文",
        "学士学位（不限专业）· HSK 5 级 180 分以上（有效 2 年）· IELTS 6.5 或同等 · 面试合格 · 护照有效期至 2027-10-01 之后 · 2027 年秋季（9 月）入学",
        "材料：护照照片页 · 学士学位证书 · 本科成绩单 · HSK 5 级与 IELTS 成绩 · 研究计划 1,500 字以上 · 推荐信 2 封（教授·副教授）· 简历 · 担保书 · 入学承诺书 · 学术成果 · 清晰彩色扫描件",
        "学费 30,000 元/年（两年 60,000 元）· 申请费 800 元（不退）· 必修 7 门 · 选修 12 门 · 国际组织学院 — 国内首个实体国际组织学院",
    ],
    "tags_en": [
        "2027 · Master of International Affairs (MIA, code 0355) · School of International Organizations · 2 years · 3 tracks: international organizations, diplomatic affairs, international cultural exchange · deadline 31 May 2027 · apply in Chinese or English",
        "Bachelor's degree (any major) · HSK Level 5 180+ (valid 2 years) · IELTS 6.5 or equivalent · interview pass · passport valid after 1 October 2027 · entry September 2027",
        "Documents: passport photo page · bachelor's degree · undergraduate transcripts · HSK Level 5 and IELTS scores · research plan 1,500+ characters · 2 recommendation letters (professor or associate professor) · CV · guarantee letter · enrolment pledge · academic achievements · clear colour scans",
        "Tuition 30,000 RMB a year (60,000 for two years) · application fee 800 RMB (non-refundable) · 7 compulsory courses · 12 electives · School of International Organizations — China's first substantive school of its kind",
    ],
    "facts_zh": [
        ["学校", "**北京外国语大学（Beijing Foreign Studies University, BFSU）** · 北京市海淀区西三环北路 19 号（西校区）· 1941 年延安创建 — 中国人民抗日军政大学第三分校俄文队，中国共产党创办的第一所外国语高等学校 · 1954 年北京外国语学院 → 1959 年合并北京俄语学院 → 1994 年北京外国语大学 · 教育部直属 · 211 工程 · 985 优势学科创新平台 · 双一流（外国语言文学）· 开设外语 101 种，覆盖 183 个建交国官方语言 · 本科专业 125 个·国家级一流本科专业 54 个 · 一级学科博士点 5 个·博士专业学位点 1 个（翻译）· 一级学科硕士点 13 个·硕士专业学位点 10 个 · 本科 6,000 余人·研究生 4,500 余人·国际学生 1,400 余人 · 2025 QS 语言学第 18 位 · 2024 年来华留学生高等教育质量再认证 A 级 · 驻外大使 500 余人·总领事 150 余人"],
        ["项目", "**2027 年国际事务硕士（Master of International Affairs, MIA·专业代码 0355）** — 国际组织学院 · 学制 2 年 · 国际组织 · 外交事务 · 国际文化交流 3 个方向 · 授课语言 中文或中英双语 · 申请语言 中文或英文 · 2027 年秋季（9 月）入学"],
        ["申请时间", "**2027-05-31 截止** · 北京外国语大学国际学生在线服务系统 · 材料审核 → 入学面试（面试成绩须合格）→ 录取"],
        ["申请资格", "学士学位持有者（专业不限）· 非中国国籍 · 护照 2027-10-01 之后仍有效 · **HSK 5 级 180 分以上**（成绩有效 2 年）· **IELTS 6.5 或同等英语水平** · 面试成绩合格 · 其他满足北外国际学生入学规定"],
        ["申请材料", "护照照片页 · 学士学位证书 · 本科成绩单 · HSK 5 级与 IELTS 成绩 · **研究计划 1,500 字以上**（中文或英文）· **推荐信 2 封**（相关领域教授或副教授）· 简历 · 担保书 · 入学承诺书 · 学术成果 · 其他证明 — 全部须清晰彩色扫描件，不收拍照件"],
        ["课程与费用", "**必修 7 门**（政治学导论·全球治理：理论与实践·国际事务研究方法·国际公共政策·国际组织理论与实践·国际文化交流理论·国际事务与全球治理专题）· **选修 12 门** · **学费 30,000 元/年**（两年 60,000 元）· **申请费 800 元（不退）**"],
        ["学院", "**国际组织学院** — 国内首个实体国际组织学院 · 国际组织人才培养 16 年 · 15 期硕士累计 460 余人入学·毕业生约 330 人 · 每年在校生 110 人左右 · 法国·瑞士·美国·肯尼亚·智利等 30 个国家和地区国际组织实习 390 余人次·实习比例近 100% · 2022 年全国高校黄大年式教师团队 · 2023 年联合国教科文组织前总干事伊琳娜·博科娃任名誉院长"],
    ],
    "facts_en": [
        ["University", "**Beijing Foreign Studies University (BFSU)** · 19 West Third Ring North Road, Haidian District, Beijing (West Campus) · founded 1941 in Yan'an as the Russian team of the 3rd Branch of the Chinese People's Anti-Japanese Military and Political University, the first foreign-language higher school founded by the CPC · 1954 Beijing Foreign Languages Institute → 1959 merged with Beijing Russian Institute → 1994 Beijing Foreign Studies University · under the Ministry of Education · Project 211 · 985 Discipline Innovation Platform · Double First-Class (Foreign Languages and Literature) · 101 foreign languages, covering the official languages of 183 countries with diplomatic ties · 125 undergraduate majors, 54 national first-class · 5 first-level doctoral disciplines, 1 professional doctorate (translation) · 13 first-level master's disciplines, 10 professional master's degrees · 6,000+ undergraduates, 4,500+ graduates, 1,400+ international students · QS 2025 Linguistics 18th · 2024 quality recertification Grade A · 500+ ambassadors and 150+ consuls-general"],
        ["Programme", "**2027 Master of International Affairs (MIA, code 0355)** — School of International Organizations · 2 years · 3 tracks: International Organizations, Diplomatic Affairs, International Cultural Exchange · teaching in Chinese or Chinese-English bilingual · apply in Chinese or English · entry September 2027"],
        ["Timeline", "**Deadline 31 May 2027** · BFSU International Student Online Service System · document review → admission interview (must pass) → admission"],
        ["Eligibility", "Bachelor's degree holder (any major) · non-Chinese nationality · passport valid after 1 October 2027 · **HSK Level 5 180 or above** (valid 2 years) · **IELTS 6.5 or equivalent** · passed interview · other BFSU international student rules"],
        ["Documents", "passport photo page · bachelor's degree · undergraduate transcripts · HSK Level 5 and IELTS scores · **research plan 1,500+ characters** (Chinese or English) · **2 recommendation letters** (professor or associate professor in a related field) · CV · guarantee letter · enrolment pledge · academic achievements · other proof — all clear colour scans; photographs not accepted"],
        ["Curriculum and fees", "**7 compulsory courses** (Introduction to Political Science; Global Governance: Theory and Practice; Research Methods for International Affairs; International Public Policy; International Organizations: Theory and Practice; Theory of International Cultural Exchange; Special Topics in International Affairs and Global Governance) · **12 electives** · **tuition 30,000 RMB a year** (60,000 for two years) · **application fee 800 RMB (non-refundable)**"],
        ["School", "**School of International Organizations** — China's first substantive school of international organizations · 16 years training international organization talent · 460+ admitted across 15 master's cohorts, about 330 graduates · about 110 students a year · 390+ internship placements at international organizations in 30 countries and regions including France, Switzerland, the US, Kenya and Chile, internship rate near 100% · 2022 national Huang Danian-style teaching team · 2023 former UNESCO Director-General Irina Bokova appointed honorary dean"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 国际事务硕士（MIA·代码 0355）· 学制 2 年 · 国际组织·外交事务·国际文化交流 3 个方向 · 5 月 31 日截止 · 学费 30,000 元/年", "body": [
            _t(["项目", "2027 北外国际组织学院国际事务硕士（MIA）招生标准"], [
                ["招生类别", "国际事务专业硕士（Master of International Affairs, MIA）· 专业代码 0355 · 学制 2 年"],
                ["专业方向", "国际组织 · 外交事务 · 国际文化交流 3 个方向"],
                ["授课语言", "中文 或 中英双语（申请语言可选中文或英文）"],
                ["申请资格", "学士学位 · HSK 5 级 180 分以上 · IELTS 6.5 或同等 · 面试合格"],
                ["申请截止", "2027 年 5 月 31 日"],
                ["学费", "30,000 元 / 年（2 年共 60,000 元）"],
                ["申请费", "800 元（不退）"],
                ["入学时间", "2027 年秋季（9 月）"],
                ["校区", "北京市海淀区西三环北路 19 号（西校区）"],
                ["课程结构", "必修 7 门 · 选修 12 门"],
            ]),
            _t(["类型", "课程"], [
                ["必修 7 门", "政治学导论 · 全球治理：理论与实践 · 国际事务研究方法 · 国际公共政策 · 国际组织理论与实践 · 国际文化交流理论 · 国际事务与全球治理专题"],
                ["选修 12 门", "国际经济组织 · 人口与全球社会治理 · 科技创新与全球事务 · 联合国教科文组织与文化治理 · 外交外事调查研究 · 国际气候谈判 · 项目评估实务 · 海外利益保护研究 · 中国国际交流史 · 国际文化交流危机管理 · 国际谈判理论与实践 · 国际文化交流案例研究"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "学士学位 · HSK 5 级 180 分以上 · IELTS 6.5 或同等 · 面试合格 · 护照 2027-10-01 后仍有效", "body": [
            _t(["项目", "2027 申请资格"], [
                ["学历", "学士学位持有者（专业不限）"],
                ["中文", "HSK 5 级 180 分以上（成绩有效期 2 年）"],
                ["英文", "IELTS 6.5 分 或 同等英语水平"],
                ["面试", "入学面试成绩合格"],
                ["国籍·护照", "非中国国籍的外籍人士 · 有效外国护照 · 2027 年 10 月 1 日之后仍然有效"],
                ["其他", "满足北京外国语大学国际学生入学规定的其余条件"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "研究计划 1,500 字以上 · 推荐信 2 封 · 担保书 · 入学承诺书 · 全部彩色扫描件", "body": [
            _p("通过北京外国语大学国际学生在线服务系统提交申请，申请语言可选中文或英文。材料包括护照照片页、学士学位证书、本科成绩单、HSK 5 级与 IELTS 成绩、研究计划、推荐信 2 封、简历、担保书、入学承诺书、学术成果及其他证明。研究计划 1,500 字以上，用中文或英文撰写；推荐信须由相关领域教授或副教授 2 人出具。担保书与入学承诺书从申请网站下载表格，签名后上传。所有证明须为清晰的彩色扫描件，不收拍照文件。"),
            _t(["类别", "提交材料"], [
                ["护照", "护照照片页"],
                ["学历", "学士学位证书 · 本科成绩单"],
                ["语言", "HSK 5 级成绩（180 分以上）· IELTS 6.5 或同等英语成绩"],
                ["研究计划", "1,500 字以上 — 中文或英文"],
                ["推荐信", "2 封 — 相关领域教授或副教授"],
                ["其他", "简历 · 担保书（网站表格签名）· 入学承诺书（网站表格签名）· 学术成果 · 其他条件证明"],
                ["格式", "全部清晰彩色扫描件 — 不收拍照件"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 材料审核 → 入学面试 → 录取 · 2027-05-31 截止", "body": [
            _p("在北外国际学生在线服务系统提交申请，申请语言为中文或英文，**2027 年 5 月 31 日**截止。材料审核通过者参加入学面试，面试成绩合格方为最终录取。其余细则按北京外国语大学国际学生入学规定执行。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 30,000 元/年（两年 60,000 元）· 申请费 800 元（不退）· 学制 2 年", "body": [
            _t(["项目", "2027 标准（元）"], [
                ["学费", "30,000 元 / 年 — 2 年共 60,000 元"],
                ["申请费", "800 元（不退）"],
                ["授课语言", "中文 或 中英双语"],
                ["学制", "2 年"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1941 年延安建校 · 教育部直属·211·双一流 · 开设外语 101 种 · 国际组织学院 — 国内首个实体国际组织学院", "body": [
            _t(["项目", "北京外国语大学（BFSU）"], [
                ["位置", "北京市海淀区西三环北路 19 号（西校区）"],
                ["创建", "1941 年延安 — 中国人民抗日军政大学第三分校俄文队 · 1954 年北京外国语学院 → 1959 年合并北京俄语学院 → 1994 年北京外国语大学"],
                ["地位", "教育部直属 · 211 工程 · 985 优势学科创新平台 · 双一流（外国语言文学）"],
                ["语种", "开设外语 101 种 — 覆盖与中国建交的 183 个国家的官方语言"],
                ["学科", "本科专业 125 个 · 国家级一流本科专业 54 个 · 一级学科博士点 5 个 · 博士专业学位点 1 个（翻译）· 一级学科硕士点 13 个 · 硕士专业学位点 10 个"],
                ["规模", "本科 6,000 余人 · 研究生 4,500 余人 · 国际学生 1,400 余人"],
                ["评价", "外国语言文学为国家双一流学科 · 2025 QS 世界大学学科排名语言学第 18 位 · 2024 年来华留学生高等教育质量再认证 A 级"],
                ["校友", "驻外大使 500 余人 · 总领事 150 余人 — 「共和国外交官的摇篮」"],
            ]),
            _t(["项目", "国际组织学院"], [
                ["性质", "国内首个实体国际组织学院 — 国际组织与全球治理人才培养·研究"],
                ["培养成果", "国际组织人才培养 16 年 · 15 期硕士累计 460 余人入学 · 毕业生约 330 人 · 每年在校生约 110 人"],
                ["国际组织实习", "法国·瑞士·美国·肯尼亚·智利等 30 个国家和地区国际组织实习 390 余人次 · 实习比例近 100%"],
                ["师资", "2022 年「全球治理与国际组织人才培养教师团队」入选全国高校黄大年式教师团队"],
                ["名誉院长", "2023 年联合国教科文组织前总干事伊琳娜·博科娃（Irina Bokova）任名誉院长"],
                ["学位点", "国际事务专业硕士（MIA，代码 0355）— 2024 年新设"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 MIA (code 0355) · 2 years · three tracks: international organizations, diplomatic affairs, international cultural exchange · deadline 31 May · tuition 30,000 RMB a year", "body": [
            _t(["Item", "2027 BFSU School of International Organizations MIA admissions standard"], [
                ["Level", "Master of International Affairs (MIA) · code 0355 · 2 years"],
                ["Tracks", "International Organizations · Diplomatic Affairs · International Cultural Exchange"],
                ["Teaching language", "Chinese or Chinese-English bilingual (apply in Chinese or English)"],
                ["Eligibility", "Bachelor's degree · HSK Level 5 180+ · IELTS 6.5 or equivalent · passed interview"],
                ["Deadline", "31 May 2027"],
                ["Tuition", "30,000 RMB a year (60,000 RMB for two years)"],
                ["Application fee", "800 RMB (non-refundable)"],
                ["Entry", "Autumn 2027 (September)"],
                ["Campus", "19 West Third Ring North Road, Haidian District, Beijing (West Campus)"],
                ["Structure", "7 compulsory courses · 12 electives"],
            ]),
            _t(["Type", "Courses"], [
                ["7 compulsory courses", "Introduction to Political Science · Global Governance: Theory and Practice · Research Methods for International Affairs · International Public Policy · International Organizations: Theory and Practice · Theory of International Cultural Exchange · Special Topics in International Affairs and Global Governance"],
                ["12 electives", "International Economic Organizations · Population and Global Social Governance · Science and Technology Innovation and Global Affairs · UNESCO and Cultural Governance · Diplomatic and Foreign Affairs Research · International Climate Negotiation · Project Evaluation Practice · Overseas Interest Protection Research · History of China's International Exchanges · Crisis Management in International Cultural Exchange · International Negotiation: Theory and Practice · Case Studies in International Cultural Exchange"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Bachelor's degree · HSK Level 5 180+ · IELTS 6.5 or equivalent · passed interview · passport valid after 1 October 2027", "body": [
            _t(["Item", "2027 eligibility"], [
                ["Education", "Bachelor's degree holder (any major)"],
                ["Chinese", "HSK Level 5 180 or above (score valid for 2 years)"],
                ["English", "IELTS 6.5 or equivalent English proficiency"],
                ["Interview", "A passed admission interview"],
                ["Nationality and passport", "Non-Chinese national with a valid foreign passport, valid beyond 1 October 2027"],
                ["Other", "All remaining BFSU international student admission requirements"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Research plan 1,500+ characters · 2 recommendation letters · guarantee letter · enrolment pledge · all colour scans", "body": [
            _p("Apply through the BFSU International Student Online Service System, in Chinese or English. Documents: passport photo page, bachelor's degree, undergraduate transcripts, HSK Level 5 and IELTS scores, research plan, 2 recommendation letters, CV, guarantee letter, enrolment pledge, academic achievements and other proof. The research plan is 1,500+ characters, in Chinese or English; the 2 recommendation letters come from professors or associate professors in a related field. Download the guarantee letter and enrolment pledge from the application site, sign and upload. Every certificate must be a clear colour scan; photographs are not accepted."),
            _t(["Category", "Documents"], [
                ["Passport", "passport photo page"],
                ["Education", "bachelor's degree · undergraduate transcripts"],
                ["Language", "HSK Level 5 score (180+) · IELTS 6.5 or equivalent English score"],
                ["Research plan", "1,500+ characters — Chinese or English"],
                ["Recommendation", "2 letters — professor or associate professor in a related field"],
                ["Other", "CV · guarantee letter (site form, signed) · enrolment pledge (site form, signed) · academic achievements · proof of other conditions"],
                ["Format", "clear colour scans only — no photographs"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Online application → document review → admission interview → admission · deadline 31 May 2027", "body": [
            _p("Submit the application in the BFSU International Student Online Service System in Chinese or English by **31 May 2027**. Applicants who pass the document review take the admission interview, and must pass the interview for final admission. All other details follow BFSU's international student admission regulations."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition 30,000 RMB a year (60,000 for two years) · application fee 800 RMB (non-refundable) · 2 years", "body": [
            _t(["Item", "2027 standard (RMB)"], [
                ["Tuition", "30,000 RMB a year — 60,000 RMB for two years"],
                ["Application fee", "800 RMB (non-refundable)"],
                ["Teaching language", "Chinese or Chinese-English bilingual"],
                ["Duration", "2 years"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1941 in Yan'an · Ministry of Education · Project 211 · Double First-Class · 101 foreign languages · School of International Organizations — China's first substantive school of its kind", "body": [
            _t(["Item", "Beijing Foreign Studies University (BFSU)"], [
                ["Location", "19 West Third Ring North Road, Haidian District, Beijing (West Campus)"],
                ["Founded", "1941 in Yan'an — Russian team of the 3rd Branch of the Chinese People's Anti-Japanese Military and Political University · 1954 Beijing Foreign Languages Institute → 1959 merged with Beijing Russian Institute → 1994 Beijing Foreign Studies University"],
                ["Status", "under the Ministry of Education · Project 211 · 985 Discipline Innovation Platform · Double First-Class (Foreign Languages and Literature)"],
                ["Languages", "101 foreign languages taught — covering the official languages of 183 countries with diplomatic ties to China"],
                ["Disciplines", "125 undergraduate majors · 54 national first-class undergraduate majors · 5 first-level doctoral disciplines · 1 professional doctorate (translation) · 13 first-level master's disciplines · 10 professional master's degrees"],
                ["Size", "6,000+ undergraduates · 4,500+ graduate students · 1,400+ international students"],
                ["Standing", "Foreign Languages and Literature is a national Double First-Class discipline · 18th in Linguistics in the QS 2025 subject rankings · Grade A in the 2024 quality recertification"],
                ["Alumni", "500+ ambassadors and 150+ consuls-general — 'cradle of diplomats of the Republic'"],
            ]),
            _t(["Item", "School of International Organizations"], [
                ["Character", "China's first substantive school of international organizations — training and research in international organizations and global governance"],
                ["Record", "16 years training international organization talent · 460+ admitted across 15 master's cohorts · about 330 graduates · about 110 students a year"],
                ["Internships", "390+ internship placements at international organizations in 30 countries and regions including France, Switzerland, the US, Kenya and Chile · internship rate near 100%"],
                ["Faculty", "2022: the Global Governance and International Organization Talent Training team was named a national Huang Danian-style teaching team"],
                ["Honorary dean", "2023: Irina Bokova, former UNESCO Director-General, appointed honorary dean"],
                ["Degree", "Master of International Affairs (MIA, code 0355) — newly approved in 2024"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/224", "label_zh": "다음 카페 요강 글 (V6Iw/224)", "label_en": "Cafe post (V6Iw/224)", "kind": "cafe"},
    ],
}


PAGES = [TUFE, BFSU]
