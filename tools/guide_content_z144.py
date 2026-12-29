# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-29 13:00 동기화분 (2)

- 北京印刷学院 2027 国际学生 硕士 — 카페 V6Iw/225
- 中国科学技术大学 2027 国际学生 硕士 — 카페 V6Iw/226

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


BIGC = {
    "slug": "bigc-grad-2027",
    "cat": "grad",
    "order": 225,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/225",
    "checked": "2026. 12. 29",
    "title_zh": "北京印刷学院 2027 年国际学生硕士招生 — 6 月 30 日截止，中文授课 6 个·英文授课 5 个共 11 个专业，学费 22,000 元/年，第一年学费住宿保险全免奖学金",
    "title_en": "Beijing Institute of Graphic Communication 2027 International Master's Admission — deadline 30 June 2027, 11 majors (6 Chinese-taught, 5 English-taught), tuition 22,000 RMB a year, first-year tuition, dormitory and insurance covered by scholarship",
    "crumb_zh": "北京印刷学院 国际学生硕士（2027）",
    "crumb_en": "Beijing Institute of Graphic Communication — International Master's (2027)",
    "eyebrow_zh": "北京·大兴区（主校区兴华大街（二段）1 号 · 北校区·西校区）· 1958 年文化部文化学院起步 → 1978 年国务院批准成立北京印刷学院 → 2000 年起北京市属 · 北京市人民政府与国家新闻出版署共建的全日制高水平特色型大学 · 全国唯一以出版为学科特色的高校 · 教学机构 12 个·本科专业 28 个 · 一级学科硕士点 11 个·专业硕士点 8 个 · 2024 年博士学位授予单位（出版专业博士）· 博士后科研工作站 · 国家级一流本科专业建设点 8 个 · 设计学·新闻传播学 北京高精尖学科 · 中国印刷博物馆·中国版本图书馆在校内 / 2027 硕士（学制 2 年）· 中文授课 6 个 · 英文授课 5 个 共 11 个专业 / 申请 2026-11-10 ~ 2027-06-30 · 北京印刷学院国际学生申请网站 / 硕士学位 · 35 周岁以下 · 本科 GPA 3.0 以上 · 中文授课 HSK 4 级 / 英文授课 IELTS 5.5 以上 / 学费 22,000 元/学年 · 住宿 2 人间 32 元/床·天（11,520 元/年）· 3 人间 16 元/床·天（5,760 元/年）· 申请费 600 元（不退）· 保险 800 元/年 · 签证相关 400 元/年 / 奖学金 — 中文授课 1 年级 学费·住宿·保险全免 · 英文授课 1 年级 学费·保险全免",
    "eyebrow_en": "DAXING DISTRICT, BEIJING (1 XINGHUA STREET SECTION 2, MAIN CAMPUS · NORTH AND WEST CAMPUSES) · FROM THE MINISTRY OF CULTURE'S CULTURE INSTITUTE IN 1958 → APPROVED BY THE STATE COUNCIL IN 1978 AS BEIJING INSTITUTE OF GRAPHIC COMMUNICATION → MUNICIPAL SINCE 2000 · FULL-TIME HIGH-LEVEL CHARACTERISTIC UNIVERSITY CO-BUILT BY THE BEIJING MUNICIPAL GOVERNMENT AND THE NATIONAL PRESS AND PUBLICATION ADMINISTRATION · THE ONLY HIGHER INSTITUTION IN CHINA WITH PUBLISHING AS ITS DISCIPLINARY FEATURE · 12 TEACHING UNITS · 28 UNDERGRADUATE MAJORS · 11 FIRST-LEVEL MASTER'S DISCIPLINES · 8 PROFESSIONAL MASTER'S DEGREES · DOCTORAL DEGREE AWARDING UNIT SINCE 2024 (PUBLISHING) · POSTDOCTORAL RESEARCH WORKSTATION · 8 NATIONAL FIRST-CLASS UNDERGRADUATE MAJORS · DESIGN AND JOURNALISM AND COMMUNICATION ARE BEIJING HIGH-PRECISION DISCIPLINES · CHINA PRINTING MUSEUM AND CHINA ACADEMY OF PUBLISHING LIBRARY ON CAMPUS / 2027 MASTER'S (2 YEARS) · 11 MAJORS: 6 CHINESE-TAUGHT AND 5 ENGLISH-TAUGHT / APPLICATION 10 NOVEMBER 2026 – 30 JUNE 2027 · BIGC INTERNATIONAL STUDENT APPLICATION SITE / MASTER'S APPLICANTS: BACHELOR'S DEGREE · UNDER 35 · UNDERGRADUATE GPA 3.0+ · CHINESE-TAUGHT HSK LEVEL 4 / ENGLISH-TAUGHT IELTS 5.5+ / TUITION 22,000 RMB A YEAR · DORMITORY DOUBLE 32 RMB PER BED A DAY (11,520 A YEAR), TRIPLE 16 RMB (5,760 A YEAR) · APPLICATION FEE 600 RMB (NON-REFUNDABLE) · INSURANCE 800 RMB A YEAR · VISA-RELATED 400 RMB A YEAR / SCHOLARSHIP — CHINESE-TAUGHT YEAR 1: TUITION, DORMITORY AND INSURANCE FULLY COVERED · ENGLISH-TAUGHT YEAR 1: TUITION AND INSURANCE FULLY COVERED",
    "h1_zh": "北京印刷学院 2027 年国际学生硕士招生",
    "h1_en": "Beijing Institute of Graphic Communication: 2027 International Master's Admission",
    "sub_zh": "北京·大兴 · 1958 年 · 北京市与国家新闻出版署共建 · 全国唯一以出版为学科特色的高校 · 中文授课 6 个·英文授课 5 个 共 11 个专业 · 学制 2 年 · 2026-11-10 ~ 2027-06-30 · HSK 4 级 / IELTS 5.5 · 学费 22,000 元/年 · 第一年奖学金全免",
    "sub_en": "Daxing, Beijing · since 1958 · co-built by the Beijing municipal government and the National Press and Publication Administration · China's only publishing-specialty university · 11 majors (6 Chinese-taught, 5 English-taught) · 2 years · 10 November 2026 – 30 June 2027 · HSK Level 4 / IELTS 5.5 · tuition 22,000 RMB a year · first-year scholarship",
    "desc_zh": "北京印刷学院 2027 年国际学生硕士招生：中文授课 6 个、英文授课 5 个，共 11 个专业，学制 2 年，2027 年 6 月 30 日截止。学士学位、35 周岁以下、GPA 3.0 以上，中文授课 HSK 4 级或英文授课 IELTS 5.5。学费 22,000 元/年，申请费 600 元。中文授课第一年学费、住宿、保险全免。",
    "desc_en": "Beijing Institute of Graphic Communication 2027 international master's admission: 11 majors (6 Chinese-taught, 5 English-taught) over 2 years, deadline 30 June 2027. Bachelor's degree, under 35, GPA 3.0+; HSK Level 4 for Chinese-taught or IELTS 5.5 for English-taught. Tuition 22,000 RMB a year, application fee 600 RMB. Chinese-taught students get tuition, dormitory and insurance fully covered in year one.",
    "lead_zh": "**北京印刷学院（Beijing Institute of Graphic Communication, BIGC）2027 年国际学生硕士招生**。学校是**北京市人民政府与国家新闻出版署共建**的全日制高水平特色型大学，以**出版与传播、印刷与包装、设计与艺术**为特色，是全国唯一以出版为学科特色的高校；前身是 **1958 年**文化部创办的文化学院，**1978 年**经国务院批准成立北京印刷学院，2000 年起为北京市属高校，主校区在**北京市大兴区兴华大街（二段）1 号**。学校设教学机构 12 个、本科专业 28 个，一级学科硕士点 11 个、专业硕士点 8 个，**2024 年**获批博士学位授予单位（出版专业博士）并设有博士后科研工作站；有国家级一流本科专业建设点 8 个（编辑出版学、印刷工程、视觉传达设计、数字媒体艺术、数字出版、机械工程、动画、网络与新媒体），设计学、新闻传播学为北京高精尖学科。校园内有中国印刷博物馆、中国版本图书馆（中宣部出版数据中心）。**2027 年国际学生硕士**涵盖**中文授课 6 个专业**（机械工程、信息与通信工程、轻工技术与工程、新闻传播学、设计、出版）与**英文授课 5 个专业**（机械工程、信息与通信工程、轻工技术与工程、设计、新闻传播学），共 11 个专业，**学制 2 年**。**申请** 2026 年 11 月 10 日至 **2027 年 6 月 30 日**，在北京印刷学院国际学生申请网站在线提交。**资格**：非中国国籍、有效外国护照、身体健康、遵守中国法律与校规；**学士学位**（或同等学历）、**35 周岁以下**、**本科 GPA 3.0 以上**；中文授课 **HSK 4 级**（新 HSK 4 级）以上，英文授课 **IELTS 5.5** 以上或同等证明；6 个月内体检报告与无犯罪记录证明。**流程**：在线申请 → 材料综合评估 → 面试 → 预录取通知 → 预缴申请费 600 元与住宿费 5,760 元 → 录取通知书·JW202 → 签证。**费用**：**学费 22,000 元/学年**（中文·英文授课相同）、申请费 600 元（不退）、住宿 2 人间 32 元/床·天（11,520 元/年）或 3 人间 16 元/床·天（5,760 元/年）、保险 800 元/年、签证相关 400 元/年。**奖学金**：**中文授课**一年级**学费、校内住宿费、保险费全免**，二年级在学年平均 60 分以上可申请（一等 学费·住宿·保险全免，二等 学费·住宿全免）；**英文授课**一年级**学费、保险费全免**（住宿自费），二年级平均 70 分以上可申请（一等 学费·保险全免，二等 学费全免）。",
    "lead_en": "**Beijing Institute of Graphic Communication (BIGC) 2027 international master's admission**. BIGC is a full-time high-level characteristic university co-built by the **Beijing Municipal Government and the National Press and Publication Administration**, with strengths in **publishing and communication, printing and packaging, and design and art** — the only higher institution in China whose disciplinary feature is publishing. Its roots go back to the **Ministry of Culture's Culture Institute in 1958**; it became BIGC by State Council approval in **1978**, has been municipal since 2000, and its main campus is at **1 Xinghua Street (Section 2), Daxing District, Beijing**. It has 12 teaching units, 28 undergraduate majors, 11 first-level master's disciplines and 8 professional master's degrees, became a **doctoral degree awarding unit in 2024** (professional doctorate in publishing) and runs a postdoctoral research workstation. There are 8 national first-class undergraduate majors (editing and publishing, printing engineering, visual communication design, digital media art, digital publishing, mechanical engineering, animation, network and new media), and Design and Journalism and Communication are Beijing high-precision disciplines. The China Printing Museum and the China Academy of Publishing Library (the Publicity Department's publishing data centre) are on campus. The **2027 international master's** offers **6 Chinese-taught majors** (mechanical engineering; information and communication engineering; light industry technology and engineering; journalism and communication; design; publishing) and **5 English-taught majors** (mechanical engineering; information and communication engineering; light industry technology and engineering; design; journalism and communication) — 11 in all, over **2 years**. **Applications run from 10 November 2026 to 30 June 2027** online at the BIGC international student application site. **Eligibility**: non-Chinese nationality, valid foreign passport, good health, observance of Chinese law and school rules; **bachelor's degree** (or equivalent), **under 35**, **undergraduate GPA 3.0 or higher**; **HSK Level 4** (new HSK Level 4) or above for Chinese-taught, **IELTS 5.5** or equivalent for English-taught; a medical report and non-criminal record within 6 months. **Process**: online application → comprehensive document assessment → interview → pre-admission notice → prepay the 600 RMB application fee and 5,760 RMB dormitory fee → admission notice and JW202 → visa. **Costs**: **tuition 22,000 RMB a year** (same for Chinese- and English-taught), application fee 600 RMB (non-refundable), dormitory double 32 RMB per bed a day (11,520 RMB a year) or triple 16 RMB (5,760 RMB a year), insurance 800 RMB a year, visa-related 400 RMB a year. **Scholarship**: Chinese-taught students have **tuition, on-campus dormitory and insurance fully covered in year one**, and may apply in year two with an average of 60 or more (first class: tuition, dormitory and insurance; second class: tuition and dormitory). English-taught students have **tuition and insurance fully covered in year one** (dormitory self-funded), and may apply in year two with an average of 70 or more (first class: tuition and insurance; second class: tuition only).",
    "tags_zh": [
        "2027 · 硕士（学制 2 年）· 11 个专业 — 中文授课 6 个（机械工程·信息与通信工程·轻工技术与工程·新闻传播学·设计·出版）· 英文授课 5 个（机械工程·信息与通信工程·轻工技术与工程·设计·新闻传播学）· 申请 2026-11-10 ~ 2027-06-30",
        "非中国国籍·有效外国护照·身体健康 · 学士学位·35 周岁以下·本科 GPA 3.0 以上 · 中文授课 HSK 4 级（新 HSK 4 级）以上 · 英文授课 IELTS 5.5 以上或同等 · 6 个月内体检报告·无犯罪记录证明",
        "材料：护照复印件 · 证件照片 · 最高学历证书复印件 · 成绩单 · 语言证明 · 简历 · 推荐信 2 封（副教授以上）· 外国人体格检查表 · 无犯罪记录证明 · 经济能力证明 3,000 美元以上（本人或父母名义·6 个月内·附银行流水）· 签证复印件（如需）",
        "学费 22,000 元/学年（中文·英文授课相同）· 住宿 2 人间 32 元/床·天（11,520 元/年）· 3 人间 16 元/床·天（5,760 元/年）· 申请费 600 元（不退）· 保险 800 元/年 · 签证相关 400 元/年 · 奖学金：中文授课 1 年级 学费·住宿·保险全免 · 英文授课 1 年级 学费·保险全免",
    ],
    "tags_en": [
        "2027 · master's (2 years) · 11 majors — 6 Chinese-taught (mechanical engineering, information and communication engineering, light industry technology and engineering, journalism and communication, design, publishing) · 5 English-taught (mechanical engineering, information and communication engineering, light industry technology and engineering, design, journalism and communication) · application 10 November 2026 – 30 June 2027",
        "Non-Chinese nationality · valid foreign passport · good health · bachelor's degree · under 35 · undergraduate GPA 3.0+ · Chinese-taught HSK Level 4 (new HSK Level 4) or above · English-taught IELTS 5.5 or equivalent · medical report and non-criminal record within 6 months",
        "Documents: passport copy · ID photo · highest degree certificate copy · transcripts · language certificate · CV · 2 recommendation letters (associate professor or above) · Foreigner Physical Examination Form · non-criminal record · proof of funds of 3,000 USD+ (own or parent's name, within 6 months, with bank statement) · visa copy if applicable",
        "Tuition 22,000 RMB a year (same for Chinese- and English-taught) · dormitory double 32 RMB per bed a day (11,520 a year) · triple 16 RMB (5,760 a year) · application fee 600 RMB (non-refundable) · insurance 800 RMB a year · visa-related 400 RMB a year · scholarship: Chinese-taught year 1 tuition, dormitory and insurance covered · English-taught year 1 tuition and insurance covered",
    ],
    "facts_zh": [
        ["学校", "**北京印刷学院（Beijing Institute of Graphic Communication, BIGC）** · 北京市大兴区主校区兴华大街（二段）1 号 · 北校区·西校区 · 1958 年文化部文化学院起步 → 1978 年国务院批准成立 → 2000 年起北京市属 · 北京市人民政府与国家新闻出版署共建的全日制高水平特色型大学 · 全国唯一以出版为学科特色的高校 · 出版与传播·印刷与包装·设计与艺术 3 个特色领域 · 教学机构 12 个·本科专业 28 个 · 一级学科硕士点 11 个·专业硕士点 8 个 · 2024 年博士学位授予单位（出版专业博士）· 博士后科研工作站 · 国家级一流本科专业建设点 8 个 · 设计学·新闻传播学 北京高精尖学科 · 中国印刷博物馆·中国版本图书馆在校内"],
        ["项目", "**2027 年国际学生硕士** — 共 11 个专业：**中文授课 6 个**（机械工程·信息与通信工程·轻工技术与工程·新闻传播学·设计·出版）· **英文授课 5 个**（机械工程·信息与通信工程·轻工技术与工程·设计·新闻传播学）· 学制 2 年"],
        ["申请时间", "**2026-11-10 ~ 2027-06-30**（北京印刷学院国际学生申请网站在线申请）· 在线申请 → 材料综合评估 → 面试 → 预录取通知 → 预缴申请费 600 元·住宿费 5,760 元 → 录取通知书·JW202 → 签证 · 面试日程以邮件与申请网站站内信通知"],
        ["申请资格", "非中国国籍 · 有效外国护照 · 身体健康 · 遵守中国法律和学校规定 · **学士学位**（或同等学历）· **35 周岁以下** · **本科 GPA 3.0 以上** · 中文授课 **HSK 4 级（新 HSK 4 级）以上** · 英文授课 **IELTS 5.5 以上**或同等英语能力证明 · 6 个月内体格检查报告 · 6 个月内无犯罪记录证明"],
        ["申请材料", "护照复印件 · 证件照片 · 最高学历证书复印件 · 成绩单（GPA 3.0 以上）· 语言证明 · 简历 · 推荐信 2 封（相关领域副教授以上）· 外国人体格检查表 · 无犯罪记录证明 · **经济能力证明 3,000 美元以上**（本人或父母名义·6 个月内签发·附银行流水）· 签证复印件（如需）· 原件的原件或公证件"],
        ["费用", "**学费 22,000 元/学年**（中文·英文授课相同）· **申请费（注册费）600 元（不退）** · 住宿 2 人间 32 元/床·天（年 11,520 元）· 3 人间 16 元/床·天（年 5,760 元）· 住宿费按 3 人间 5,760 元预缴·按实际入住结算 · 保险 800 元/年 · 签证相关 400 元/年"],
        ["奖学金", "**中文授课 1 年级** 学费·校内住宿费·保险费全免 · 2 年级 学年平均 60 分以上可申请：1 等 学费·住宿·保险全免 / 2 等 学费·住宿全免（保险自费）· **英文授课 1 年级** 学费·保险费全免（住宿自费）· 2 年级 平均 70 分以上可申请：1 等 学费·保险全免 / 2 等 学费全免（住宿·保险自费）· 成绩未达标准（60 分·英文授课 70 分）者全部费用自理"],
    ],
    "facts_en": [
        ["University", "**Beijing Institute of Graphic Communication (BIGC)** · main campus 1 Xinghua Street (Section 2), Daxing District, Beijing · North and West Campuses · from the Ministry of Culture's Culture Institute in 1958 → State Council approval in 1978 → municipal since 2000 · full-time high-level characteristic university co-built by the Beijing Municipal Government and the National Press and Publication Administration · the only higher institution in China with publishing as its disciplinary feature · three features: publishing and communication, printing and packaging, design and art · 12 teaching units, 28 undergraduate majors · 11 first-level master's disciplines, 8 professional master's degrees · doctoral degree awarding unit since 2024 (professional doctorate in publishing) · postdoctoral research workstation · 8 national first-class undergraduate majors · Design and Journalism and Communication are Beijing high-precision disciplines · China Printing Museum and China Academy of Publishing Library on campus"],
        ["Programme", "**2027 international master's** — 11 majors: **6 Chinese-taught** (mechanical engineering, information and communication engineering, light industry technology and engineering, journalism and communication, design, publishing) · **5 English-taught** (mechanical engineering, information and communication engineering, light industry technology and engineering, design, journalism and communication) · 2 years"],
        ["Timeline", "**10 November 2026 – 30 June 2027** (apply online at the BIGC international student application site) · online application → comprehensive document assessment → interview → pre-admission notice → prepay 600 RMB application fee and 5,760 RMB dormitory fee → admission notice and JW202 → visa · interview schedule sent by email and application site message"],
        ["Eligibility", "Non-Chinese nationality · valid foreign passport · good health · observance of Chinese law and school rules · **bachelor's degree** (or equivalent) · **under 35** · **undergraduate GPA 3.0 or higher** · Chinese-taught **HSK Level 4 (new HSK Level 4) or above** · English-taught **IELTS 5.5 or above** or equivalent · medical report within 6 months · non-criminal record within 6 months"],
        ["Documents", "passport copy · ID photo · highest degree certificate copy · transcripts (GPA 3.0+) · language certificate · CV · 2 recommendation letters (associate professor or above in a related field) · Foreigner Physical Examination Form · non-criminal record · **proof of funds of 3,000 USD or more** (own or parent's name, issued within 6 months, with bank statement) · visa copy if applicable · originals or notarised copies"],
        ["Costs", "**Tuition 22,000 RMB a year** (same for Chinese- and English-taught) · **application (registration) fee 600 RMB, non-refundable** · dormitory double 32 RMB per bed a day (11,520 a year), triple 16 RMB (5,760 a year) · prepay dormitory at the 3-bed rate of 5,760 RMB and settle by actual room type · insurance 800 RMB a year · visa-related 400 RMB a year"],
        ["Scholarship", "**Chinese-taught year 1**: tuition, on-campus dormitory and insurance fully covered · year 2, apply with an annual average of 60+: first class tuition, dormitory and insurance; second class tuition and dormitory (insurance self-funded) · **English-taught year 1**: tuition and insurance fully covered (dormitory self-funded) · year 2, apply with an average of 70+: first class tuition and insurance; second class tuition only (dormitory and insurance self-funded) · below the threshold (60, or 70 for English-taught) all costs are self-funded"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 硕士（2 年）· 11 个专业 — 中文授课 6 个 · 英文授课 5 个 · 申请 2026-11-10 ~ 2027-06-30 · 学费 22,000 元/年", "body": [
            _t(["项目", "2027 北京印刷学院国际学生硕士招生标准"], [
                ["招生类别", "硕士（中文授课 或 英文授课，学制 2 年）"],
                ["招生专业", "11 个 — 中文授课 6 个 · 英文授课 5 个"],
                ["申请资格", "非中国国籍 · 有效外国护照 · 身体健康 · 学士学位 · 35 周岁以下"],
                ["语言", "中文授课 HSK 4 级 · 英文授课 IELTS 5.5 以上或同等英语证明"],
                ["申请期间", "2026 年 11 月 10 日 ~ 2027 年 6 月 30 日"],
                ["学费", "22,000 元 / 学年（中文·英文授课相同）"],
                ["住宿", "2 人间 11,520 元/年 · 3 人间 5,760 元/年"],
                ["奖学金", "1 年级 学费·住宿·保险全免（中文授课）· 学费·保险全免（英文授课）"],
                ["位置", "北京市大兴区"],
            ]),
            _t(["授课语言", "专业 · 开设学院", "学制"], [
                ["中文授课", "机械工程 — 机电工程学院", "2 年"],
                ["中文授课", "信息与通信工程 — 信息工程学院", "2 年"],
                ["中文授课", "轻工技术与工程 — 印刷与包装工程学院", "2 年"],
                ["中文授课", "新闻传播学 — 新闻传播学院", "2 年"],
                ["中文授课", "设计 — 设计艺术学院", "2 年"],
                ["中文授课", "出版 — 出版学院", "2 年"],
                ["英文授课", "机械工程 — 机电工程学院", "2 年"],
                ["英文授课", "信息与通信工程 — 信息工程学院", "2 年"],
                ["英文授课", "轻工技术与工程 — 印刷与包装工程学院", "2 年"],
                ["英文授课", "设计 — 设计艺术学院", "2 年"],
                ["英文授课", "新闻传播学 — 新闻传播学院", "2 年"],
            ]),
            _n("英文授课不设出版专业；两种授课语言均按专业分别开设中文班与英文班，学制均为 2 年。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "学士学位 · 35 周岁以下 · 本科 GPA 3.0 以上 · HSK 4 级 或 IELTS 5.5 · 6 个月内体检·无犯罪记录", "body": [
            _t(["项目", "2027 招生标准"], [
                ["国籍", "非中华人民共和国国籍的外国国籍者 · 持有有效外国护照"],
                ["健康", "身体健康 — 入学前 6 个月内体格检查报告"],
                ["学历", "学士学位（或同等学历）"],
                ["年龄", "35 周岁以下"],
                ["成绩", "本科平均 GPA 3.0 以上"],
                ["中文授课", "HSK 4 级（新 HSK 4 级）以上"],
                ["英文授课", "IELTS 5.5 分以上 或 同等英语能力证明"],
                ["品行", "遵守中国法律与学校规定 · 6 个月内无犯罪记录证明"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "护照·学历·成绩单（GPA 3.0）·语言证明·推荐信 2 封·体检表·无犯罪记录·经济能力证明 3,000 美元以上", "body": [
            _p("在申请网站填写申请表并上传：护照复印件、证件照片、最高学历证书复印件、成绩单、语言证明、简历、推荐信 2 封、外国人体格检查表、无犯罪记录证明、经济能力证明等。经济能力证明须为申请人本人或父母名义、6 个月内签发并附银行交易明细，金额 3,000 美元以上。推荐信由相关领域副教授以上 2 人出具；推荐信及其他证明须提交原件或公证件。"),
            _t(["类别", "提交材料"], [
                ["1", "护照复印件"],
                ["2", "证件照片"],
                ["3", "最高学历证书复印件（学士学位）"],
                ["4", "成绩单 — 本科 GPA 3.0 以上"],
                ["5", "语言证明 — HSK 4 级 或 IELTS 5.5 以上 / 同等英语证明"],
                ["6", "简历"],
                ["7", "推荐信 2 封 — 相关领域副教授以上"],
                ["8", "外国人体格检查表 — 6 个月内"],
                ["9", "无犯罪记录证明 — 6 个月内"],
                ["10", "经济能力证明 — 3,000 美元以上，本人或父母名义，6 个月内签发，附银行交易明细"],
                ["11", "签证复印件（如需）"],
                ["格式", "推荐信及其他证明须为原件或公证件"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 材料综合评估 → 面试 → 预录取 → 预缴费用 → 录取通知书·JW202 → 签证", "body": [
            _p("在北京印刷学院国际学生申请网站在线申请，期间为 2026 年 11 月 10 日至 2027 年 6 月 30 日。流程为：在线申请 → 材料综合评估 → 面试 → 预录取通知 → 缴纳申请费 600 元与住宿费 5,760 元 → 发放录取通知书与 JW202 → 办理签证。面试日程通过电子邮件和申请网站站内信通知。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 22,000 元/年 · 申请费 600 元（不退）· 住宿 5,760~11,520 元/年 · 保险 800 元/年 · 签证 400 元/年", "body": [
            _t(["项目", "2027 标准（元）"], [
                ["学费 — 硕士", "22,000 元 / 学年（中文·英文授课相同）"],
                ["住宿 — 2 人间", "32 元 / 床·天（年 11,520 元）"],
                ["住宿 — 3 人间", "16 元 / 床·天（年 5,760 元）"],
                ["申请费（注册费）", "600 元（不退）"],
                ["住宿费预缴", "5,760 元（按 3 人间预缴，实际入住类型结算）"],
                ["保险", "800 元 / 年"],
                ["签证", "400 元 / 年"],
                ["宿舍设施", "空调 · 书桌 · 衣柜 · 网络 · 24 小时热水浴室 · 公共厨房 · 洗衣房"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中文授课 1 年级 学费·住宿·保险全免 · 英文授课 1 年级 学费·保险全免 · 2 年级 成绩达标可续申", "body": [
            _p("北京印刷学院为国际学生硕士提供大幅减免第一学年费用的奖学金。中文授课一年级资助学费、校内住宿费与保险费；二年级起按一年级成绩申请，学年平均 60 分以上具备申请资格。英文授课一年级资助学费与保险费（住宿费自理）；二年级平均 70 分以上可申请。成绩未达标准者所有费用由本人负担。"),
            _t(["奖学金", "2027 标准"], [
                ["中文授课 — 1 年级", "学费 · 校内住宿费 · 保险费 全额"],
                ["中文授课 — 2 年级", "学年平均 60 分以上可申请 — 1 等 学费·住宿·保险全免 / 2 等 学费·住宿全免（保险自费）"],
                ["英文授课 — 1 年级", "学费 · 保险费 全免（住宿费自费）"],
                ["英文授课 — 2 年级", "学年平均 70 分以上可申请 — 1 等 学费·保险全免 / 2 等 学费全免（住宿·保险自费）"],
                ["成绩未达", "平均 60 分（英文授课 70 分）未满 — 全部费用自理"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1958 年出版·印刷特色大学 · 2024 年博士学位授予单位 · 全国唯一以出版为学科特色的高校", "body": [
            _t(["项目", "北京印刷学院（BIGC）"], [
                ["位置", "北京市大兴区 — 主校区兴华大街（二段）1 号，北校区·西校区"],
                ["创建", "1958 年文化部文化学院起步 → 1978 年国务院批准成立北京印刷学院 → 2000 年划归北京市"],
                ["性质", "北京市人民政府与国家新闻出版署共建的全日制高水平特色型大学 — 全国唯一以出版为学科特色的高校"],
                ["学科", "出版与传播 · 印刷与包装 · 设计与艺术 3 个领域特色，工·文·艺·经·管·理·法协调发展"],
                ["学位点", "一级学科硕士点 11 个 · 专业硕士点 8 个 · 2024 年博士学位授予单位（出版专业博士）· 博士后科研工作站"],
                ["规模", "教学机构 12 个 · 本科专业 28 个 · 全日制本科生·研究生·留学生·继续教育学生 1 万余人"],
                ["特色", "国家级一流本科专业建设点 8 个（编辑出版学·印刷工程·视觉传达设计·数字媒体艺术·数字出版·机械工程·动画·网络与新媒体）· 设计学·新闻传播学 北京高精尖学科"],
                ["校区", "校园内有中国印刷博物馆、中国版本图书馆（中宣部出版数据中心）"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 master's (2 years) · 11 majors — 6 Chinese-taught · 5 English-taught · application 10 November 2026 – 30 June 2027 · tuition 22,000 RMB a year", "body": [
            _t(["Item", "2027 BIGC international master's admissions standard"], [
                ["Level", "Master's (Chinese-taught or English-taught, 2 years)"],
                ["Majors", "11 — 6 Chinese-taught · 5 English-taught"],
                ["Eligibility", "non-Chinese nationality · valid foreign passport · good health · bachelor's degree · under 35"],
                ["Language", "Chinese-taught HSK Level 4 · English-taught IELTS 5.5+ or equivalent"],
                ["Application period", "10 November 2026 – 30 June 2027"],
                ["Tuition", "22,000 RMB a year (same for Chinese- and English-taught)"],
                ["Dormitory", "double 11,520 RMB a year · triple 5,760 RMB a year"],
                ["Scholarship", "year 1 tuition, dormitory and insurance covered (Chinese-taught) · tuition and insurance covered (English-taught)"],
                ["Location", "Daxing District, Beijing"],
            ]),
            _t(["Teaching language", "Major · School", "Duration"], [
                ["Chinese-taught", "Mechanical Engineering — School of Mechanical and Electrical Engineering", "2 years"],
                ["Chinese-taught", "Information and Communication Engineering — School of Information Engineering", "2 years"],
                ["Chinese-taught", "Light Industry Technology and Engineering — School of Printing and Packaging Engineering", "2 years"],
                ["Chinese-taught", "Journalism and Communication — School of Journalism and Communication", "2 years"],
                ["Chinese-taught", "Design — School of Design and Art", "2 years"],
                ["Chinese-taught", "Publishing — School of Publishing", "2 years"],
                ["English-taught", "Mechanical Engineering — School of Mechanical and Electrical Engineering", "2 years"],
                ["English-taught", "Information and Communication Engineering — School of Information Engineering", "2 years"],
                ["English-taught", "Light Industry Technology and Engineering — School of Printing and Packaging Engineering", "2 years"],
                ["English-taught", "Design — School of Design and Art", "2 years"],
                ["English-taught", "Journalism and Communication — School of Journalism and Communication", "2 years"],
            ]),
            _n("Publishing is not offered in the English-taught track; each taught language opens separate Chinese and English classes by major, both 2 years."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Bachelor's degree · under 35 · GPA 3.0+ · HSK Level 4 or IELTS 5.5 · medical and non-criminal record within 6 months", "body": [
            _t(["Item", "2027 admissions standard"], [
                ["Nationality", "Foreign national, not a Chinese citizen · valid foreign passport"],
                ["Health", "good health — medical report within 6 months before entry"],
                ["Education", "bachelor's degree (or equivalent)"],
                ["Age", "under 35"],
                ["Grades", "undergraduate average GPA 3.0 or higher"],
                ["Chinese-taught", "HSK Level 4 (new HSK Level 4) or above"],
                ["English-taught", "IELTS 5.5 or above, or equivalent English proof"],
                ["Conduct", "observes Chinese law and school rules · non-criminal record within 6 months"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "passport · degree · transcripts (GPA 3.0) · language proof · 2 recommendation letters · medical form · non-criminal record · proof of funds 3,000 USD+", "body": [
            _p("Fill in the application form on the application site and upload the passport copy, ID photo, highest degree certificate copy, transcripts, language certificate, CV, 2 recommendation letters, Foreigner Physical Examination Form, non-criminal record and proof of funds. Proof of funds must be in the applicant's or a parent's name, issued within 6 months with bank transaction details, and at least 3,000 USD. Recommendation letters come from 2 associate professors or above in a related field; the letters and other certificates must be originals or notarised copies."),
            _t(["Category", "Documents"], [
                ["1", "passport copy"],
                ["2", "ID photo"],
                ["3", "highest degree certificate copy (bachelor's degree)"],
                ["4", "transcripts — undergraduate GPA 3.0 or higher"],
                ["5", "language certificate — HSK Level 4 or IELTS 5.5+ / equivalent English proof"],
                ["6", "CV"],
                ["7", "2 recommendation letters — associate professor or above in a related field"],
                ["8", "Foreigner Physical Examination Form — within 6 months"],
                ["9", "non-criminal record — within 6 months"],
                ["10", "proof of funds — 3,000 USD or more, own or parent's name, issued within 6 months, with bank transaction details"],
                ["11", "visa copy (if applicable)"],
                ["Format", "recommendation letters and other certificates as originals or notarised copies"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Online application → comprehensive document assessment → interview → pre-admission → prepay → admission notice and JW202 → visa", "body": [
            _p("Apply online at the BIGC international student application site from 10 November 2026 to 30 June 2027. The order is: online application → comprehensive document assessment → interview → pre-admission notice → payment of the 600 RMB application fee and 5,760 RMB dormitory fee → admission notice and JW202 → visa. Interview schedules are sent by email and through the application site message box."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition 22,000 RMB a year · application fee 600 RMB (non-refundable) · dormitory 5,760–11,520 RMB a year · insurance 800 · visa 400", "body": [
            _t(["Item", "2027 standard (RMB)"], [
                ["Tuition — master's", "22,000 RMB a year (same for Chinese- and English-taught)"],
                ["Dormitory — double", "32 RMB per bed a day (11,520 RMB a year)"],
                ["Dormitory — triple", "16 RMB per bed a day (5,760 RMB a year)"],
                ["Application (registration) fee", "600 RMB (non-refundable)"],
                ["Dormitory prepayment", "5,760 RMB (paid at the triple rate, settled by the actual room type)"],
                ["Insurance", "800 RMB a year"],
                ["Visa", "400 RMB a year"],
                ["Room facilities", "air conditioning · desk · wardrobe · internet · 24-hour hot water bathroom · shared kitchen · laundry room"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese-taught year 1: tuition, dormitory and insurance covered · English-taught year 1: tuition and insurance covered · year 2 renewable on grades", "body": [
            _p("BIGC offers international master's students a scholarship that covers most of the first-year costs. Chinese-taught students receive tuition, on-campus dormitory and insurance in year one, and apply from year two on their first-year grades with an annual average of 60 or more. English-taught students receive tuition and insurance in year one (dormitory self-funded) and may apply from year two with an average of 70 or more. Students below the threshold bear all costs."),
            _t(["Scholarship", "2027 standard"], [
                ["Chinese-taught — year 1", "tuition · on-campus dormitory · insurance, fully covered"],
                ["Chinese-taught — year 2", "apply with an annual average of 60+ — first class tuition, dormitory and insurance · second class tuition and dormitory (insurance self-funded)"],
                ["English-taught — year 1", "tuition · insurance, fully covered (dormitory self-funded)"],
                ["English-taught — year 2", "apply with an annual average of 70+ — first class tuition and insurance · second class tuition only (dormitory and insurance self-funded)"],
                ["Below the threshold", "average under 60 (70 for English-taught) — all costs self-funded"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Publishing and printing specialty university since 1958 · doctoral degree awarding unit 2024 · China's only higher institution with publishing as its disciplinary feature", "body": [
            _t(["Item", "Beijing Institute of Graphic Communication (BIGC)"], [
                ["Location", "Daxing District, Beijing — main campus 1 Xinghua Street (Section 2), with North and West Campuses"],
                ["Founded", "from the Ministry of Culture's Culture Institute in 1958 → approved by the State Council in 1978 as BIGC → municipal since 2000"],
                ["Character", "full-time high-level characteristic university co-built by the Beijing Municipal Government and the National Press and Publication Administration — the only higher institution in China with publishing as its disciplinary feature"],
                ["Disciplines", "publishing and communication · printing and packaging · design and art, with engineering, arts, humanities, economics, management, science and law developing together"],
                ["Degrees", "11 first-level master's disciplines · 8 professional master's degrees · doctoral degree awarding unit since 2024 (professional doctorate in publishing) · postdoctoral research workstation"],
                ["Size", "12 teaching units · 28 undergraduate majors · 10,000+ full-time undergraduate, graduate, international and continuing-education students"],
                ["Distinctives", "8 national first-class undergraduate majors (editing and publishing · printing engineering · visual communication design · digital media art · digital publishing · mechanical engineering · animation · network and new media) · Design and Journalism and Communication are Beijing high-precision disciplines"],
                ["Campus", "China Printing Museum and the China Academy of Publishing Library (the Publicity Department's publishing data centre) are on campus"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/225", "label_zh": "다음 카페 요강 글 (V6Iw/225)", "label_en": "Cafe post (V6Iw/225)", "kind": "cafe"},
    ],
}


USTC = {
    "slug": "ustc-grad-2027",
    "cat": "grad",
    "order": 226,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/226",
    "checked": "2026. 12. 29",
    "title_zh": "中国科学技术大学 2027 年国际学生硕士招生 — 3 月 31 日截止，70 个硕士项目，学费大多 30,000 元/年，HSK 4 级，不必提前联系导师",
    "title_en": "University of Science and Technology of China 2027 International Master's Admission — deadline 31 March 2027, 70 master's projects, tuition mostly 30,000 RMB a year, HSK Level 4, no need to contact a supervisor in advance",
    "crumb_zh": "中国科学技术大学 国际学生硕士（2027）",
    "crumb_en": "University of Science and Technology of China — International Master's (2027)",
    "eyebrow_zh": "安徽·合肥（主校区金寨路 96 号）· 1958 年 9 月北京创建（首任校长郭沫若）→ 1970 年初迁至合肥 · 中国科学院所属 — 全院办校·所系结合 · 985 工程·211 工程首批 · 2017·2022 两次双一流 · 11 个一流学科（数学·物理学·化学·天文学·地球物理学·生物学·科学技术史·材料科学与工程·计算机科学与技术·核科学与技术·安全科学与工程）· 35 个学院（含 8 个科教融合学院）· 苏州高等研究院·上海研究院·北京研究院·先进技术研究院·国际金融研究院·附属第一医院（安徽省立医院）· 校训「红专并进、理实交融」 / 2027 国际学生硕士 · 70 个项目 · 学制 2~3 年 · 中文·英文（部分项目英文授课） / 申请 2026-10-25 ~ 2027-03-31 · 在线考核 2027 年 1 月~4 月 · 录取 2027 年 6 月或 7 月 / 学士学位（2027 年 7 月前取得）· HSK 4 级以上 / 英文授课 IELTS·TOEFL 等 · 免导师预先联系 / 学费 多数 30,000 元/年 · 软件工程硕士项目全程 100,000 元 · MBA 全程 150,000 元 · 保险强制 / 奖学金 CAS-ANSO · 中国政府奖学金 · 中国科学技术大学奖学金",
    "eyebrow_en": "HEFEI, ANHUI (96 JINZHAI ROAD, MAIN CAMPUS) · FOUNDED SEPTEMBER 1958 IN BEIJING (FIRST PRESIDENT GUO MORUO) → MOVED TO HEFEI IN EARLY 1970 · AFFILIATED WITH THE CHINESE ACADEMY OF SCIENCES — 'THE WHOLE ACADEMY RUNS THE SCHOOL', INSTITUTE-DEPARTMENT INTEGRATION · FIRST COHORT OF PROJECT 985 AND 211 · DOUBLE FIRST-CLASS IN 2017 AND 2022 · 11 FIRST-CLASS DISCIPLINES (MATHEMATICS, PHYSICS, CHEMISTRY, ASTRONOMY, GEOPHYSICS, BIOLOGY, HISTORY OF SCIENCE AND TECHNOLOGY, MATERIALS SCIENCE AND ENGINEERING, COMPUTER SCIENCE AND TECHNOLOGY, NUCLEAR SCIENCE AND TECHNOLOGY, SAFETY SCIENCE AND ENGINEERING) · 35 SCHOOLS (INCLUDING 8 SCIENCE-EDUCATION INTEGRATION SCHOOLS) · SUZHOU ADVANCED RESEARCH INSTITUTE, SHANGHAI INSTITUTE, BEIJING INSTITUTE, INSTITUTE OF ADVANCED TECHNOLOGY, INTERNATIONAL INSTITUTE OF FINANCE, FIRST AFFILIATED HOSPITAL (ANHUI PROVINCIAL HOSPITAL) · MOTTO: 'RED AND EXPERT, THEORY AND PRACTICE' / 2027 INTERNATIONAL MASTER'S · 70 PROJECTS · 2–3 YEARS · CHINESE AND ENGLISH (SOME PROJECTS IN ENGLISH) / APPLICATION 25 OCTOBER 2026 – 31 MARCH 2027 · ONLINE ASSESSMENT JANUARY–APRIL 2027 · RESULTS JUNE OR JULY 2027 / BACHELOR'S DEGREE (BY JULY 2027) · HSK LEVEL 4 OR ABOVE / ENGLISH-TAUGHT: IELTS, TOEFL OR OTHER · NO NEED TO CONTACT A SUPERVISOR IN ADVANCE / TUITION MOSTLY 30,000 RMB A YEAR · SOFTWARE ENGINEERING MASTER'S PROJECT 100,000 RMB IN TOTAL · MBA 150,000 RMB IN TOTAL · INSURANCE COMPULSORY / SCHOLARSHIPS: CAS-ANSO · CHINESE GOVERNMENT SCHOLARSHIP · USTC SCHOLARSHIP",
    "h1_zh": "中国科学技术大学 2027 年国际学生硕士招生",
    "h1_en": "University of Science and Technology of China: 2027 International Master's Admission",
    "sub_zh": "合肥 · 1958 年 · 中国科学院所属·985·211·双一流 · 70 个硕士项目 · 学制 2~3 年 · 2026-10-25 ~ 2027-03-31 · HSK 4 级 · 学费多数 30,000 元/年 · 免导师预先联系 · 奖学金 3 种",
    "sub_en": "Hefei · since 1958 · Chinese Academy of Sciences · Project 985 · Project 211 · Double First-Class · 70 master's projects · 2–3 years · 25 October 2026 – 31 March 2027 · HSK Level 4 · tuition mostly 30,000 RMB a year · no supervisor contact needed · 3 scholarships",
    "desc_zh": "中国科学技术大学 2027 年国际学生硕士招生：70 个硕士项目，学制 2~3 年，2026 年 10 月 25 日至 2027 年 3 月 31 日申请。学士学位（2027 年 7 月前取得），中文授课 HSK 4 级以上，英文授课提交英语能力证明。学费大多 30,000 元/年，申请阶段不必提前联系导师。",
    "desc_en": "University of Science and Technology of China 2027 international master's admission: 70 master's projects over 2–3 years, apply 25 October 2026 to 31 March 2027. Bachelor's degree (by July 2027), HSK Level 4+ for Chinese-taught, English proof for English-taught. Tuition mostly 30,000 RMB a year; no need to contact a supervisor in advance.",
    "lead_zh": "**中国科学技术大学（University of Science and Technology of China, USTC）2027 年国际学生硕士招生**。学校是**中国科学院所属**的理工科研究型大学，以「全院办校、所系结合」的方式与中国科学院各研究所共建学科、联合培养；**1958 年 9 月**为「两弹一星」事业在北京创建，首任校长郭沫若，**1970 年初**迁至**安徽省合肥市**（主校区金寨路 96 号）。学校是 **985 工程、211 工程**首批高校，**2017、2022 两次**入选「世界一流大学和一流学科」建设高校，数学、物理学、化学、天文学、地球物理学、生物学、科学技术史、材料科学与工程、计算机科学与技术、核科学与技术、安全科学与工程 11 个学科入选一流学科；设 35 个学院（含 8 个科教融合学院），以及苏州高等研究院、上海研究院、北京研究院、先进技术研究院、国际金融研究院、附属第一医院（安徽省立医院）。**2027 年国际学生硕士**设 **70 个硕士项目**，涵盖数学、物理学、化学、材料科学与工程、电子信息、计算机科学与技术、地球物理学、环境科学与工程等，**学制 2 年或 3 年**，部分项目**英文授课**；网上申请 **2026 年 10 月 25 日至 2027 年 3 月 31 日**。**申请阶段不必提前联系导师**；材料审核通过后，**2027 年 1 月至 4 月**参加各学院组织的在线考核（在线面试，部分学院加在线笔试），**2027 年 6 月或 7 月**公布结果。**资格**：非中国国籍、有效普通外国护照、身体健康、品行端正、无犯罪记录；**学士学位**（或同等学历，**2027 年 7 月前**取得，在读生交预毕业证明）；中文授课 **HSK 4 级**以上（母语为中文或高中·大学中文授课可申请免试），英文授课提交 **IELTS、TOEFL** 等有效英语成绩。**材料 8 项**：护照信息页（有效期至 **2028 年 9 月**）、**1,000 字以上研究计划**、简历、**推荐信 2 封**（教授或副教授，附电话与邮箱）、《外国人体格检查表》（6 个月内）、语言证明、学士学位证书与成绩单、无犯罪记录证明。**费用**：多数硕士项目**学费 30,000 元/学年**，软件工程硕士项目全程 100,000 元，MBA 全程 150,000 元；须参加中国国内综合医疗保险，未参保不予注册。**奖学金**：CAS-ANSO 奖学金、中国政府奖学金、中国科学技术大学奖学金三种，条件与期限以各奖学金单独公告为准。",
    "lead_en": "**University of Science and Technology of China (USTC) 2027 international master's admission**. USTC is a science and engineering research university **affiliated with the Chinese Academy of Sciences (CAS)**, building disciplines and training students jointly with CAS institutes under the 'whole academy runs the school, institute-department integration' model. It was founded in **September 1958 in Beijing** for China's 'two bombs, one satellite' programme, with Guo Moruo as first president, and moved to **Hefei, Anhui** in early 1970 (main campus at 96 Jinzhai Road). USTC was in the **first cohort of Project 985 and Project 211**, was named a Double First-Class university in both **2017 and 2022**, and has 11 first-class disciplines: Mathematics, Physics, Chemistry, Astronomy, Geophysics, Biology, History of Science and Technology, Materials Science and Engineering, Computer Science and Technology, Nuclear Science and Technology, and Safety Science and Engineering. It has 35 schools (including 8 science-education integration schools) plus the Suzhou Advanced Research Institute, Shanghai Institute, Beijing Institute, Institute of Advanced Technology, International Institute of Finance and the First Affiliated Hospital (Anhui Provincial Hospital). The **2027 international master's** offers **70 projects** across mathematics, physics, chemistry, materials science and engineering, electronic information, computer science and technology, geophysics, environmental science and engineering and more, over **2 or 3 years**, with **some projects taught in English**. Applications run online from **25 October 2026 to 31 March 2027**. **You do not need to contact a supervisor in advance**; after the document review, **online assessment runs from January to April 2027** (online interviews by school, with an online written test added by some schools), and results come out in **June or July 2027**. **Eligibility**: non-Chinese nationality, valid ordinary foreign passport, good health, good conduct, no criminal record; a **bachelor's degree** (or equivalent, obtained by **July 2027**; current students submit a pre-graduation certificate); **HSK Level 4** or above for Chinese-taught (waivable if Chinese is your native language or your high school or university teaching was in Chinese), and valid **IELTS or TOEFL** scores for English-taught. **8 documents**: passport information page (valid until **September 2028**), **research plan of 1,000+ characters**, CV, **2 recommendation letters** (professor or associate professor, with phone and email), Foreigner Physical Examination Form (within 6 months), language proof, bachelor's degree certificate and transcripts, and non-criminal record. **Costs**: most master's projects charge **30,000 RMB a year**; the software engineering master's project is 100,000 RMB in total and the MBA 150,000 RMB in total. Comprehensive medical insurance in China is compulsory and registration is refused without it. **Scholarships**: CAS-ANSO, Chinese Government Scholarship and USTC scholarship — conditions and durations are announced separately for each.",
    "tags_zh": [
        "2027 · 国际学生硕士 · 70 个项目 · 学制 2~3 年 · 中文·英文（部分项目英文授课）· 申请 2026-10-25 ~ 2027-03-31 · 在线考核 2027 年 1~4 月 · 录取 2027 年 6 月或 7 月 · 免导师预先联系",
        "非中国国籍·有效普通外国护照·身体健康·品行端正·无犯罪记录 · 学士学位（2027 年 7 月前取得）· 中文授课 HSK 4 级以上（中文母语·中文授课可申请免试）· 英文授课 IELTS·TOEFL 等有效英语成绩",
        "材料 8 项：护照信息页（有效期至 2028 年 9 月）· 研究计划 1,000 字以上 · 简历 · 推荐信 2 封（教授·副教授·附电话邮箱）· 外国人体格检查表（6 个月内）· 语言证明 · 学士学位证书与成绩单 · 无犯罪记录证明",
        "学费 多数 30,000 元/学年 · 软件工程硕士项目全程 100,000 元 · MBA 全程 150,000 元 · 综合医疗保险强制 · 奖学金 CAS-ANSO·中国政府奖学金·中国科学技术大学奖学金 · 1958 年·中科院所属·985·211·双一流·11 个一流学科",
    ],
    "tags_en": [
        "2027 · international master's · 70 projects · 2–3 years · Chinese and English (some projects in English) · application 25 October 2026 – 31 March 2027 · online assessment January–April 2027 · results June or July 2027 · no supervisor contact needed",
        "Non-Chinese nationality · valid ordinary foreign passport · good health · good conduct · no criminal record · bachelor's degree (by July 2027) · Chinese-taught HSK Level 4+ (waivable for native or Chinese-taught) · English-taught valid IELTS, TOEFL or other English score",
        "8 documents: passport information page (valid until September 2028) · research plan 1,000+ characters · CV · 2 recommendation letters (professor or associate professor, with phone and email) · Foreigner Physical Examination Form (within 6 months) · language proof · bachelor's degree and transcripts · non-criminal record",
        "Tuition mostly 30,000 RMB a year · software engineering master's project 100,000 RMB in total · MBA 150,000 RMB in total · comprehensive medical insurance compulsory · scholarships CAS-ANSO, Chinese Government Scholarship, USTC scholarship · 1958 · affiliated with CAS · Project 985 · Project 211 · Double First-Class · 11 first-class disciplines",
    ],
    "facts_zh": [
        ["学校", "**中国科学技术大学（University of Science and Technology of China, USTC）** · 安徽省合肥市 — 主校区金寨路 96 号 · 1958 年 9 月北京创建（首任校长郭沫若）→ 1970 年初迁至合肥 · 中国科学院所属 — 全院办校·所系结合 · 985 工程·211 工程首批 · 2017 年·2022 年两次双一流 · 11 个一流学科（数学·物理学·化学·天文学·地球物理学·生物学·科学技术史·材料科学与工程·计算机科学与技术·核科学与技术·安全科学与工程）· 35 个学院（含 8 个科教融合学院）· 苏州高等研究院·上海研究院·北京研究院·先进技术研究院·国际金融研究院·附属第一医院 · 校训「红专并进、理实交融」"],
        ["项目", "**2027 年国际学生硕士** — 70 个项目 · 数学·物理学·化学·材料科学与工程·电子信息·计算机科学与技术·地球物理学·环境科学与工程等 · 学制 2~3 年 · 中文授课与英文授课（部分项目英文授课）· 中文·英文两份 2027 国际硕士专业目录分别公布"],
        ["申请时间", "**2026-10-25 ~ 2027-03-31**（国际学生在线申请系统）· 材料审核 → **在线考核 2027 年 1~4 月**（各学院在线面试，部分学院加在线笔试）· **录取结果 2027 年 6 月或 7 月** · 入学前须办理 X1 签证（凭录取通知书与 JW201/JW202）"],
        ["申请资格", "非中国国籍 · 有效普通外国护照 · 身体健康 · 品行端正 · 无犯罪记录 · 遵守中国法律与学校规定 · **学士学位**或同等学历（**2027 年 7 月前**取得，在读生交预毕业证明）· 中文授课 **HSK 4 级以上**（中文母语或高中·大学中文授课可申请免试）· 英文授课 IELTS·TOEFL 等有效英语成绩（英语母语免试）· **申请阶段不必提前联系导师**"],
        ["申请材料", "**8 项**：① 普通护照信息页 — 有效期至 2028 年 9 月（有中国签证·居留许可页一并提供）② 研究计划书 — 1,000 字以上 ③ 简历 ④ 推荐信 2 封 — 教授或副教授，写明推荐人电话·邮箱 ⑤《外国人体格检查表》— 签发 6 个月内，含照片·印章 ⑥ 语言证明 — HSK 4 级以上或 IELTS·TOEFL 等 ⑦ 学士学位证书·成绩单（经教育部或同等机构认证；硕士持有者另交硕士证明·成绩单）⑧ 无犯罪记录证明 · 在读生交预毕业证明·在职者交在职证明与单位同意书 · 非中·英文材料附公证译文 · 学校可另行要求经济担保"],
        ["费用", "**多数硕士项目 30,000 元/学年** · **软件工程硕士项目 全程 100,000 元** · **MBA 全程 150,000 元** · 中国国内综合医疗保险强制加入（未参保不予注册）· 宿舍按经费类型与房源由学校统一安排（未安排者自行解决）"],
        ["奖学金", "**CAS-ANSO 奖学金**（中国科学院—一带一路国际科学组织联盟）· **中国政府奖学金** · **中国科学技术大学奖学金** — 条件与期限以各奖学金单独公告为准"],
    ],
    "facts_en": [
        ["University", "**University of Science and Technology of China (USTC)** · Hefei, Anhui — main campus 96 Jinzhai Road · founded September 1958 in Beijing (first president Guo Moruo) → moved to Hefei in early 1970 · affiliated with the Chinese Academy of Sciences — the whole academy runs the school, institute-department integration · first cohort of Project 985 and Project 211 · Double First-Class in 2017 and 2022 · 11 first-class disciplines (Mathematics, Physics, Chemistry, Astronomy, Geophysics, Biology, History of Science and Technology, Materials Science and Engineering, Computer Science and Technology, Nuclear Science and Technology, Safety Science and Engineering) · 35 schools (including 8 science-education integration schools) · Suzhou Advanced Research Institute, Shanghai Institute, Beijing Institute, Institute of Advanced Technology, International Institute of Finance, First Affiliated Hospital · motto: red and expert, theory and practice"],
        ["Programmes", "**2027 international master's** — 70 projects · mathematics, physics, chemistry, materials science and engineering, electronic information, computer science and technology, geophysics, environmental science and engineering and more · 2–3 years · Chinese-taught and English-taught (some projects in English) · separate 2027 Chinese-taught and English-taught master's catalogues published"],
        ["Timeline", "**25 October 2026 – 31 March 2027** (international student online application system) · document review → **online assessment January–April 2027** (online interview by school, some schools add an online written test) · **results June or July 2027** · entry on an X1 visa with the admission notice and JW201/JW202"],
        ["Eligibility", "non-Chinese nationality · valid ordinary foreign passport · good health · good conduct · no criminal record · observes Chinese law and school rules · **bachelor's degree** or equivalent (by **July 2027**; current students submit a pre-graduation certificate) · Chinese-taught **HSK Level 4 or above** (waivable if Chinese is your native language or your high school or university teaching was in Chinese) · English-taught valid IELTS, TOEFL or other score (waivable for native English speakers) · **no need to contact a supervisor in advance**"],
        ["Documents", "**8 items**: ① ordinary passport information page — valid until September 2028 (include Chinese visa and residence permit pages) ② research plan — 1,000+ characters ③ CV ④ 2 recommendation letters — professor or associate professor, with the recommender's phone and email ⑤ Foreigner Physical Examination Form — issued within 6 months, with photo and seal ⑥ language proof — HSK Level 4 or above, or IELTS, TOEFL etc. ⑦ bachelor's degree certificate and transcripts (recognised or verified; master's holders also submit master's proof and transcripts) ⑧ non-criminal record · current students submit a pre-graduation certificate; employed applicants submit employment proof and employer consent · notarised translations for documents not in Chinese or English · the university may also request proof of financial support"],
        ["Costs", "**most master's projects 30,000 RMB a year** · **software engineering master's project 100,000 RMB in total** · **MBA 150,000 RMB in total** · Chinese comprehensive medical insurance compulsory (no registration without it) · dormitory allocated by the university according to funding type and room supply (otherwise self-arranged)"],
        ["Scholarships", "**CAS-ANSO Scholarship** (Chinese Academy of Sciences — Alliance of International Science Organizations) · **Chinese Government Scholarship** · **USTC Scholarship** — conditions and durations per each scholarship's separate notice"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 国际学生硕士 · 70 个项目 · 学制 2~3 年 · 中文·英文（部分英文授课）· 2026-10-25 ~ 2027-03-31", "body": [
            _t(["项目", "2027 中国科学技术大学国际学生硕士招生标准"], [
                ["招生类别", "硕士 — 国际学生 70 个项目 · 学制 2~3 年"],
                ["授课语言", "中文 · 英文（部分项目英文授课）"],
                ["申请资格", "非中国国籍 · 学士学位（2027 年 7 月前）· 健康 · 无犯罪记录"],
                ["语言", "中文授课 HSK 4 级以上 · 英文授课 英语能力证明"],
                ["申请时间", "2026 年 10 月 25 日 ~ 2027 年 3 月 31 日"],
                ["在线考核", "2027 年 1 月 ~ 4 月（部分学院加在线笔试）"],
                ["录取结果", "2027 年 6 月或 7 月"],
                ["学费", "大多 30,000 元/年 · 软件工程硕士项目全程 100,000 元 · MBA 全程 150,000 元"],
                ["位置", "安徽省合肥市"],
            ]),
            _t(["项目", "2027 国际学生硕士招生领域"], [
                ["代表领域", "数学 · 物理学 · 化学 · 材料科学与工程 · 电子信息 · 计算机科学与技术 · 地球物理学 · 环境科学与工程"],
                ["专业目录", "中文授课、英文授课两份「2027 国际硕士专业目录」分别公布 — 选英文授课须在英文目录中确认专业"],
                ["学制", "硕士 2 年 或 3 年"],
                ["授课语言", "中文授课（HSK 4 级以上）· 英文授课（英语能力证明）— 部分项目英文授课"],
                ["考核", "材料审核后在线考核 — 各学院在线面试，部分学院加在线笔试"],
            ]),
            _n("学校网页公告说明：2027 年国际学生硕士申请阶段不必提前联系导师，通过材料审核与在线考核选拔。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "学士学位（2027 年 7 月前）· HSK 4 级以上 或 英文英语能力证明 · 免导师预先联系 · 2027 年 1~4 月在线考核", "body": [
            _t(["项目", "2027 招生标准"], [
                ["国籍", "非中华人民共和国国籍的外国国籍者 · 有效普通外国护照"],
                ["学历", "学士学位或同等学历 — 2027 年 7 月前取得（在读生交预毕业证明）"],
                ["语言 — 中文授课", "HSK 4 级以上 — 中文母语或高中·大学授课语言为中文者可申请免试"],
                ["语言 — 英文授课", "有效 IELTS·TOEFL 成绩或其他英语能力证明（英语母语免试）"],
                ["健康·品行", "身体健康 · 品行端正 · 无犯罪记录 · 遵守中国法律与学校规定"],
                ["导师", "申请阶段不必提前联系导师"],
            ]),
            _p("考核方式为各学院在线考核：各学院组织在线面试，部分学院增加在线笔试。考核时间与方式通过电子邮件通知。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "8 项 — 研究计划 1,000 字以上 · 推荐信 2 封（附电话邮箱）· 体检表 6 个月内 · 护照有效期至 2028 年 9 月", "body": [
            _p("在国际学生在线申请系统上传 8 项材料：普通护照信息页、研究计划书、简历、推荐信 2 封、《外国人体格检查表》、语言证明、学士学位证书与成绩单、无犯罪记录证明。研究计划 1,000 字以上；推荐信由教授或副教授出具 2 封，写明推荐人电话与邮箱；体检表使用签发 6 个月以内的《外国人体格检查表》，含照片与印章。在读生交预毕业证明，在职者交在职证明与单位同意书；非中文·英文材料须附公证译文；学校认为必要时可要求追加经济担保材料。"),
            _t(["序号", "提交材料"], [
                ["1", "普通护照信息页 — 有效期至 2028 年 9 月（有中国签证·居留许可页一并提供）"],
                ["2", "研究计划书 — 1,000 字以上"],
                ["3", "简历"],
                ["4", "推荐信 2 封 — 教授或副教授，写明推荐人电话·邮箱"],
                ["5", "《外国人体格检查表》— 签发 6 个月内，含照片·印章"],
                ["6", "语言证明 — HSK 4 级以上 或 IELTS·TOEFL 等英语成绩"],
                ["7", "学士学位证书·成绩单 — 经教育部或该国同等机构认证（硕士持有者另交硕士证明·成绩单）"],
                ["8", "无犯罪记录证明"],
            ]),
            _n("追加材料：在读生预毕业证明 · 在职者在职证明与单位同意书 · 非中英文材料公证译文 · 学校要求的其他证明。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 2026-10-25 ~ 2027-03-31 → 材料审核 → 在线考核 2027 年 1~4 月 → 录取 2027 年 6 月或 7 月", "body": [
            _p("在学校国际学生在线申请系统提交申请，期间为 2026 年 10 月 25 日至 2027 年 3 月 31 日。材料审核通过后，2027 年 1 月至 4 月由各学院组织在线考核（在线面试，部分学院加在线笔试），考核通知经电子邮件发送。录取结果于 2027 年 6 月或 7 月公布；录取后凭录取通知书与 JW201/JW202 办理 X1 签证，并在规定时间内完成注册。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "多数硕士项目 30,000 元/年 · 软件工程硕士项目全程 100,000 元 · MBA 全程 150,000 元 · 综合医疗保险强制", "body": [
            _t(["项目", "2027 标准"], [
                ["学费 — 大多数硕士项目", "30,000 元 / 学年"],
                ["学费 — 软件工程硕士项目", "100,000 元 / 全程"],
                ["学费 — MBA", "150,000 元 / 全程"],
                ["保险", "中国国内综合医疗保险强制加入 — 未参保不予注册"],
                ["宿舍", "按经费类型与宿舍资源由学校统一分配（未获分配者自行解决）"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "CAS-ANSO 奖学金 · 中国政府奖学金 · 中国科学技术大学奖学金 — 条件与期限以各奖学金公告为准", "body": [
            _p("国际学生硕士可申请的奖学金分为 CAS-ANSO 奖学金（中国科学院—一带一路国际科学组织联盟）、中国政府奖学金、中国科学技术大学奖学金三种。各奖学金的申请条件、资助内容与期限另行公布，申请前须查阅各奖学金公告。"),
            _t(["奖学金", "说明"], [
                ["CAS-ANSO 奖学金", "中国科学院—一带一路国际科学组织联盟（ANSO）奖学金 — 条件与期限见单独公告"],
                ["中国政府奖学金", "中国政府奖学金 — 条件与期限见单独公告"],
                ["中国科学技术大学奖学金", "学校自设奖学金 — 条件与期限见单独公告"],
                ["申请前确认", "各奖学金具体申请条件·程序·资助内容以各奖学金公告为准"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1958 年北京创建 · 1970 年迁至合肥 · 中国科学院所属 · 985·211·双一流 · 11 个一流学科", "body": [
            _t(["项目", "中国科学技术大学（USTC）"], [
                ["位置", "安徽省合肥市 — 主校区金寨路 96 号"],
                ["创建", "1958 年 9 月北京创建（首任校长郭沫若）→ 1970 年初迁至合肥"],
                ["所属", "中国科学院所属 —「全院办校、所系结合」办学模式"],
                ["地位", "985 工程·211 工程首批高校 · 2017 年·2022 年两次双一流建设高校"],
                ["一流学科", "数学·物理学·化学·天文学·地球物理学·生物学·科学技术史·材料科学与工程·计算机科学与技术·核科学与技术·安全科学与工程 11 个"],
                ["构成", "35 个学院（含 8 个科教融合学院）· 苏州高等研究院·上海研究院·北京研究院·先进技术研究院·国际金融研究院·附属第一医院"],
                ["校风", "校训「红专并进、理实交融」— 1958 年为「两弹一星」事业创建的理工科研究型大学"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 international master's · 70 projects · 2–3 years · Chinese and English (some in English) · 25 October 2026 – 31 March 2027", "body": [
            _t(["Item", "2027 USTC international master's admissions standard"], [
                ["Level", "Master's — 70 projects for international students · 2–3 years"],
                ["Teaching language", "Chinese · English (some projects in English)"],
                ["Eligibility", "non-Chinese nationality · bachelor's degree (by July 2027) · good health · no criminal record"],
                ["Language", "Chinese-taught HSK Level 4 or above · English-taught English proficiency proof"],
                ["Application period", "25 October 2026 – 31 March 2027"],
                ["Online assessment", "January–April 2027 (some schools add an online written test)"],
                ["Results", "June or July 2027"],
                ["Tuition", "mostly 30,000 RMB a year · software engineering master's project 100,000 RMB in total · MBA 150,000 RMB in total"],
                ["Location", "Hefei, Anhui"],
            ]),
            _t(["Item", "2027 international master's fields"], [
                ["Main fields", "mathematics · physics · chemistry · materials science and engineering · electronic information · computer science and technology · geophysics · environmental science and engineering"],
                ["Catalogues", "two separate 2027 international master's catalogues, Chinese-taught and English-taught — to study in English, confirm the major in the English catalogue"],
                ["Duration", "2 years or 3 years"],
                ["Teaching language", "Chinese-taught (HSK Level 4 or above) · English-taught (English proficiency proof) — some projects in English"],
                ["Assessment", "online assessment after document review — online interview by school, with an online written test added by some schools"],
            ]),
            _n("The university notice states that applicants for the 2027 international master's do not need to contact a supervisor in advance; selection is by document review and online assessment."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Bachelor's degree (by July 2027) · HSK Level 4+ or English proof · no supervisor contact needed · online assessment January–April 2027", "body": [
            _t(["Item", "2027 admissions standard"], [
                ["Nationality", "foreign national, not a Chinese citizen · valid ordinary foreign passport"],
                ["Education", "bachelor's degree or equivalent — obtained by July 2027 (current students submit a pre-graduation certificate)"],
                ["Language — Chinese-taught", "HSK Level 4 or above — waivable if Chinese is your native language or the teaching language of your high school or university was Chinese"],
                ["Language — English-taught", "valid IELTS or TOEFL score or other English proficiency proof (waivable for native English speakers)"],
                ["Health and conduct", "good health · good conduct · no criminal record · observes Chinese law and school rules"],
                ["Supervisor", "no need to contact a supervisor in advance"],
            ]),
            _p("Assessment is run online by each school: an online interview, with an online written test added by some schools. Dates and format are sent by email."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "8 items — research plan 1,000+ characters · 2 recommendation letters (with phone and email) · medical form within 6 months · passport valid to September 2028", "body": [
            _p("Upload 8 items in the international student online application system: ordinary passport information page, research plan, CV, 2 recommendation letters, Foreigner Physical Examination Form, language proof, bachelor's degree certificate and transcripts, and non-criminal record. The research plan is 1,000+ characters; the 2 recommendation letters come from a professor or associate professor and state the recommender's phone and email; the medical form is the Foreigner Physical Examination Form issued within 6 months, with photo and seal. Current students submit a pre-graduation certificate; employed applicants submit employment proof and employer consent; documents not in Chinese or English need a notarised translation; the university may ask for proof of financial support if needed."),
            _t(["No.", "Submitted documents"], [
                ["1", "ordinary passport information page — valid until September 2028 (include Chinese visa and residence permit pages)"],
                ["2", "research plan — 1,000+ characters"],
                ["3", "CV"],
                ["4", "2 recommendation letters — professor or associate professor, with phone and email"],
                ["5", "Foreigner Physical Examination Form — issued within 6 months, with photo and seal"],
                ["6", "language proof — HSK Level 4 or above, or IELTS, TOEFL and other English scores"],
                ["7", "bachelor's degree certificate and transcripts — recognised or verified by the Ministry of Education or an equivalent body (master's holders also submit master's proof and transcripts)"],
                ["8", "non-criminal record"],
            ]),
            _n("Additional: pre-graduation certificate for current students · employment proof and employer consent for employed applicants · notarised translations for other languages · other proof the university requests."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Online application 25 October 2026 – 31 March 2027 → document review → online assessment January–April 2027 → results June or July 2027", "body": [
            _p("Apply in the university's international student online application system between 25 October 2026 and 31 March 2027. After the document review, each school runs an online assessment from January to April 2027 (an online interview, with an online written test added by some schools), notified by email. Results are published in June or July 2027; admitted students enter on an X1 visa with the admission notice and JW201/JW202 and register within the stated period."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Most master's projects 30,000 RMB a year · software engineering master's project 100,000 total · MBA 150,000 total · comprehensive medical insurance compulsory", "body": [
            _t(["Item", "2027 standard"], [
                ["Tuition — most master's projects", "30,000 RMB a year"],
                ["Tuition — software engineering master's project", "100,000 RMB in total"],
                ["Tuition — MBA", "150,000 RMB in total"],
                ["Insurance", "Chinese comprehensive medical insurance compulsory — no registration without it"],
                ["Dormitory", "allocated by the university according to funding type and room supply (otherwise self-arranged)"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "CAS-ANSO Scholarship · Chinese Government Scholarship · USTC Scholarship — conditions and durations per each scholarship notice", "body": [
            _p("International master's students may apply for three scholarships: the CAS-ANSO Scholarship (Chinese Academy of Sciences — Alliance of International Science Organizations), the Chinese Government Scholarship, and the USTC Scholarship. Conditions, benefits and duration are announced separately for each; check the respective notice before applying."),
            _t(["Scholarship", "Notes"], [
                ["CAS-ANSO Scholarship", "Chinese Academy of Sciences — Alliance of International Science Organizations (ANSO) — conditions and duration in a separate notice"],
                ["Chinese Government Scholarship", "Chinese government scholarship — conditions and duration in a separate notice"],
                ["USTC Scholarship", "university scholarship — conditions and duration in a separate notice"],
                ["Before applying", "specific conditions, procedures and benefits follow each scholarship's own notice"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1958 in Beijing · moved to Hefei 1970 · affiliated with the Chinese Academy of Sciences · 985 · 211 · Double First-Class · 11 first-class disciplines", "body": [
            _t(["Item", "University of Science and Technology of China (USTC)"], [
                ["Location", "Hefei, Anhui — main campus 96 Jinzhai Road"],
                ["Founded", "September 1958 in Beijing (first president Guo Moruo) → moved to Hefei in early 1970"],
                ["Affiliation", "affiliated with the Chinese Academy of Sciences — 'whole academy runs the school, institute-department integration'"],
                ["Status", "first cohort of Project 985 and Project 211 · Double First-Class in 2017 and 2022"],
                ["First-class disciplines", "Mathematics · Physics · Chemistry · Astronomy · Geophysics · Biology · History of Science and Technology · Materials Science and Engineering · Computer Science and Technology · Nuclear Science and Technology · Safety Science and Engineering — 11"],
                ["Structure", "35 schools (including 8 science-education integration schools) · Suzhou Advanced Research Institute · Shanghai Institute · Beijing Institute · Institute of Advanced Technology · International Institute of Finance · First Affiliated Hospital"],
                ["Ethos", "motto 'red and expert, theory and practice' — a science and engineering research university founded in 1958 for the 'two bombs, one satellite' programme"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/226", "label_zh": "다음 카페 요강 글 (V6Iw/226)", "label_en": "Cafe post (V6Iw/226)", "kind": "cafe"},
    ],
}


PAGES = [BIGC, USTC]
