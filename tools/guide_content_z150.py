# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-30 02:30 야간 동기화분 (본과 1편)

- 铜仁学院 2027 年国际学生招生简章 (汉语进修·本科·硕士) — 카페 V6Iw/243 (12-30 00:58 공개 발행)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


TREC = {
    "slug": "tongren-intl-2027",
    "cat": "undergrad",
    "order": 176,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/243",
    "checked": "2026. 12. 30",
    "title_zh": "铜仁学院 2027 年国际学生招生简章 — 语言进修·本科·硕士，7 月 30 日截止，校长奖学金",
    "title_en": "Tongren University 2027 International Student Admissions — language, bachelor's and master's, closes 30 July, Presidential Scholarship",
    "crumb_zh": "铜仁学院 国际学生（2027）",
    "crumb_en": "Tongren University — International Students (2027)",
    "eyebrow_zh": "贵州省铜仁市碧江区川硐教育园区 · 1920 年明德学校 → 2006 年本科院校 → 2020 年硕士学位授予单位 · 贵州省博士点立项建设单位 · 贵州省首个应用型转型示范校 · 15 国 80 余所高校合作 / 汉语进修（非学历）· 本科（4 年）· 硕士（3 年） / 2027-07-30 截止 · 汉语进修 380 名 · 本科 100 名 · 硕士 10 名 / 年龄：汉语进修 40 周岁、本科 30 周岁、硕士 35 周岁以下（2027-07-15 基准） / 本科 HSK 4 级 · 硕士 HSK 5 级 180 / 校长奖学金：汉语进修 70~100% 学费 · 本科 100% 学费 · 硕士 学费+宿舍 100% + 生活费 1,000 元/月（10 个月） / 学费 汉语进修 14,000 元/年 · 宿舍 800·1,200 元/年 · 保险 1,000 元/年",
    "eyebrow_en": "CHUANDONG EDUCATION PARK, BIJIANG DISTRICT, TONGREN, GUIZHOU · MINGDE SCHOOL 1920 → DEGREE COLLEGE 2006 → MASTER'S DEGREE-AWARDING INSTITUTION 2020 · GUIZHOU DOCTORAL PROGRAMME CONSTRUCTION UNIT · GUIZHOU'S FIRST APPLIED-TRANSFORMATION DEMONSTRATION COLLEGE · COOPERATION WITH 80+ UNIVERSITIES IN 15 COUNTRIES / CHINESE LANGUAGE (NON-DEGREE) · BACHELOR'S (4 YEARS) · MASTER'S (3 YEARS) / CLOSES 30 JULY 2027 · LANGUAGE 380 · BACHELOR'S 100 · MASTER'S 10 PLACES / AGE: LANGUAGE UNDER 40, BACHELOR'S UNDER 30, MASTER'S UNDER 35 (AS OF 15 JULY 2027) / BACHELOR'S HSK 4 · MASTER'S HSK 5 AT 180 / PRESIDENTIAL SCHOLARSHIP: LANGUAGE 70–100% TUITION · BACHELOR'S 100% TUITION · MASTER'S 100% TUITION AND DORMITORY + 1,000 RMB A MONTH FOR 10 MONTHS / TUITION LANGUAGE 14,000 RMB A YEAR · DORMITORY 800 OR 1,200 RMB A YEAR · INSURANCE 1,000 RMB A YEAR",
    "h1_zh": "铜仁学院 2027 年国际学生招生简章",
    "h1_en": "Tongren University: 2027 International Student Admissions",
    "sub_zh": "贵州铜仁 · 1920 年 · 硕士授予单位 · 汉语进修·本科·硕士 · 7 月 30 日截止 · 本科 HSK 4 级·硕士 HSK 5 级 180 · 校长奖学金",
    "sub_en": "Tongren, Guizhou · founded 1920 · master's degree-awarding institution · language, bachelor's and master's · closes 30 July · bachelor's HSK 4, master's HSK 5 at 180 · Presidential Scholarship",
    "desc_zh": "铜仁学院 2027 年国际学生招生（贵州铜仁）：汉语进修（非学历）380 名、本科 100 名、硕士 10 名，2027 年 7 月 30 日截止。汉语进修不设 HSK 要求，本科 HSK 4 级，硕士 HSK 5 级 180 分；年龄以 2027 年 7 月 15 日为基准，汉语进修 40 周岁、本科 30 周岁、硕士 35 周岁以下。校长奖学金：汉语进修学费 70~100%，本科 100%，硕士学费·宿舍 100% 加生活费 1,000 元/月（10 个月）。汉语进修学费 14,000 元/年。",
    "desc_en": "Tongren University 2027 international admissions (Tongren, Guizhou): 380 language places (non-degree), 100 bachelor's and 10 master's, closing 30 July 2027. No HSK for the language track, HSK 4 for bachelor's and HSK 5 at 180 for master's; age is counted as of 15 July 2027 — under 40 for language, under 30 for bachelor's, under 35 for master's. The Presidential Scholarship covers 70–100% of language tuition, 100% of bachelor's tuition and 100% of master's tuition and dormitory plus 1,000 RMB a month for 10 months. Language tuition is 14,000 RMB a year.",
    "lead_zh": "**铜仁学院（Tongren University）2027 年国际学生招生简章**在**贵州省铜仁市**，招收**汉语进修（非学历）380 名、本科 100 名、硕士 10 名**，申请截止 **2027 年 7 月 30 日**。学校 1920 年从明德学校起步，2006 年升格为本科院校，2020 年被列为硕士学位授予单位，是贵州省博士点立项建设单位和贵州省首个应用型转型示范校。**资格**：非中国国籍、持外国护照、身心健康、无犯罪记录；以 **2027 年 7 月 15 日**为基准，汉语进修 **40 周岁**以下、本科 **30 周岁**以下、硕士 **35 周岁**以下；**汉语进修不设 HSK 要求**，本科 **HSK 4 级**，硕士 **HSK 5 级 180 分**。**校长奖学金**：汉语进修学费 **70% 或 100%**，本科 **100%**，硕士 **学费 100% + 宿舍费 100% + 生活费 1,000 元/月（10 个月）**。**费用**：汉语进修学费 **14,000 元/年**，宿舍国际学院 6 人间 800 元/年、乌江学院 4 人间 1,200 元/年，保险 1,000 元/年；本科与硕士学费简章表格未列金额。",
    "lead_en": "**Tongren University's 2027 international admissions guide** (Tongren, Guizhou) offers **380 Chinese language places (non-degree), 100 bachelor's and 10 master's** places, closing on **30 July 2027**. The university began as Mingde School in 1920, became a degree college in 2006 and was designated a master's degree-awarding institution in 2020; it is a Guizhou doctoral programme construction unit and the province's first applied-transformation demonstration college. **Eligibility**: non-Chinese nationality with a foreign passport, physically and mentally healthy, no criminal record; counted as of **15 July 2027**, under **40** for the language track, under **30** for bachelor's and under **35** for master's; **no HSK requirement for the language track**, **HSK 4 for bachelor's** and **HSK 5 at 180 for master's**. **Presidential Scholarship**: **70% or 100%** of language tuition, **100%** of bachelor's tuition, and for master's **100% tuition + 100% dormitory + 1,000 RMB a month for 10 months**. **Costs**: language tuition **14,000 RMB a year**, dormitory 800 RMB a year (International College, 6-person) or 1,200 RMB a year (Wujiang College, 4-person), insurance 1,000 RMB a year; bachelor's and master's tuition amounts are not listed in the guide's fee table.",
    "tags_zh": [
        "2027 年招生：汉语进修（非学历）380 名 · 本科 100 名 · 硕士 10 名 · 申请截止 2027-07-30 · 年龄基准日 2027-07-15",
        "汉语进修 40 周岁以下（无 HSK）· 本科 30 周岁以下（HSK 4 级）· 硕士 35 周岁以下（HSK 5 级 180）",
        "校长奖学金 — 汉语进修 学费 70~100% · 本科 学费 100% · 硕士 学费 100% + 宿舍 100% + 生活费 1,000 元/月（10 个月）",
        "材料 13 项：入学申请表·奖学金申请表·个人简历 · 护照 · 学历·成绩单 · 语言证明 · 推荐信 2 封（硕士）· 体格检查记录 · 无犯罪记录 · 经济担保等",
        "学费 汉语进修 14,000 元/年 · 宿舍 800·1,200 元/年 · 保险 1,000 元/年 · 本科·硕士学费简章未列金额",
    ],
    "tags_en": [
        "2027 intake: language (non-degree) 380 · bachelor's 100 · master's 10 · applications close 30 July 2027 · age counted as of 15 July 2027",
        "Language under 40 (no HSK) · bachelor's under 30 (HSK 4) · master's under 35 (HSK 5 at 180)",
        "Presidential Scholarship — language 70–100% of tuition · bachelor's 100% of tuition · master's 100% tuition + 100% dormitory + 1,000 RMB a month for 10 months",
        "13 documents: application form, scholarship form and CV · passport · diploma and transcripts · language proof · 2 recommendation letters (master's) · medical record · non-criminal record · financial guarantee and more",
        "Tuition language 14,000 RMB a year · dormitory 800 or 1,200 RMB a year · insurance 1,000 RMB a year · bachelor's and master's tuition not listed in the guide",
    ],
    "facts_zh": [
        ["学校", "**铜仁学院（Tongren University）** · 贵州省铜仁市碧江区川硐教育园区（川硐教育园区）· **1920 年明德学校（明德学校）** → **2006 年**本科院校 → **2020 年**硕士学位授予单位 · 贵州省博士点立项建设单位 · 贵州省首个应用型转型示范校 · 教育部科学工作能力提升计划建设高校 · 中国黄炎培职业教育奖优秀学校奖 · 15 国 80 余所高校合作 · 全日制本科生 9,930 名·研究生 278 名·教职工 914 名（2026 年 3 月公示）"],
        ["项目", "**汉语进修（非学历）380 名** — 国际学院 100 名（1 年）· 乌江学院 280 名（1 年·6 个月）· **本科 100 名（4 年）** · **硕士 10 名（3 年）**"],
        ["申请时间", "**申请截止 2027-07-30** · 年龄以 **2027-07-15** 为基准 · 在线申请系统提交，并以电子邮件同步接收 · 须同时提交入学申请表与奖学金申请表"],
        ["申请资格", "外国人护照·非中国国籍 · 身心健康·品行端正·无犯罪记录·遵守中国法律和校规 · **汉语进修**：高中毕业或同等学力 · 40 周岁以下 · 无 HSK 要求 / **本科**：高中毕业或同等学力 · HSK 4 级以上 · 30 周岁以下 / **硕士**：学士学位或同等学力 · HSK 5 级 180 分以上 · 35 周岁以下 · HSK 成绩须 2027-07-30 前有效 · 在中国大学以中文获得学位者可免 HSK · 未满 18 周岁须交监护人身份证复印件与保证书"],
        ["专业", "**本科 9 个专业**：汉语言文学 · 旅游管理 · 秘书学 · 计算机科学与技术 · 土木工程 · 园林 · 材料化学与工程 · 体育教育 · 视觉传达设计 / **硕士 8 个专业**：旅游管理 · 农村发展 · 资源与环境 · 林业 · 农艺与种业 · 材料与化工 · 马克思主义理论 · 体育"],
        ["申请材料", "13 项 — ① 入学申请表·奖学金申请表·个人简历（中·英文，近期照片 1 张，本人签名）② 护照复印件（个人信息页；曾到中国者附最近 3 次签证·居留许可页）③ 最高学历证明（非中·英文须附公证译文）④ 成绩单（本科从高中阶段起，研究生从本科阶段起）⑤ 语言证明（本科 HSK 4 级 / 硕士 HSK 5 级 180 以上）⑥ 推荐信 2 封（仅硕士，副教授以上，中·英文）⑦ 未满 18 周岁：监护人身份证复印件与保证书 ⑧ 移民后取得外国国籍者：归化证明 + 最近 4 年出入境记录或海外实际居住 2 年以上证明 ⑨ 《外国人体格检查记录》（有效至 2027-07-30）⑩ 无犯罪记录证明 ⑪ 白底彩色 1 寸照片（电子版 jpg，宽 1~2cm·高 2~3cm，300~500 像素，100KB 以下）⑫ 国际学生经济担保书 ⑬ 获奖证明等其他材料（可选）"],
        ["费用", "**学费 — 汉语进修 14,000 元/年** · **宿舍 — 国际学院（6 人间）800 元/年 · 乌江学院（4 人间）1,200 元/年** · **保险 1,000 元/年** · 教材费按实际购买 · **本科·硕士学费简章表格未列金额**（校长奖学金可 100% 支持学费）"],
        ["奖学金", "**铜仁学院校长奖学金** — 汉语进修 学费 70% 或 100% · 本科 学费 100% · 硕士 学费 100% + 宿舍费 100% + 生活费 1,000 元/月（年 10 个月）· 海外合作大学·优秀校友推荐者优先 · 入学申请时同交奖学金申请表"],
    ],
    "facts_en": [
        ["University", "**Tongren University** · Chuandong Education Park, Bijiang District, Tongren, Guizhou · **1920 Mingde School** → **2006** degree college → **2020** master's degree-awarding institution · Guizhou doctoral programme construction unit · Guizhou's first applied-transformation demonstration college · MOE science work capability programme university · China Huang Yanpei Vocational Education Award outstanding school · 80+ partner universities in 15 countries · 9,930 full-time bachelor's students, 278 graduate students and 914 staff (March 2026 public notice)"],
        ["Places", "**Chinese language (non-degree) 380** — International College 100 (1 year) · Wujiang College 280 (1 year or 6 months) · **bachelor's 100 (4 years)** · **master's 10 (3 years)**"],
        ["Timeline", "**Applications close 30 July 2027** · age counted as of **15 July 2027** · apply in the online system and also by email · submit the admission form and the scholarship form together"],
        ["Eligibility", "Foreign passport, non-Chinese nationality · physically and mentally healthy, good conduct, no criminal record, follows Chinese law and university rules · **Language**: senior high school graduate or equivalent · under 40 · no HSK requirement / **Bachelor's**: senior high school graduate or equivalent · HSK 4 or above · under 30 / **Master's**: bachelor's degree or equivalent · HSK 5 at 180 or above · under 35 · HSK result valid by 30 July 2027 · HSK waived for those holding a Chinese-taught degree from a Chinese university · under 18: guardian's ID copy and guarantee"],
        ["Programmes", "**9 bachelor's majors**: Chinese Language and Literature · Tourism Management · Secretarial Studies · Computer Science and Technology · Civil Engineering · Landscape Architecture (Garden Studies) · Materials Chemistry and Engineering · Physical Education · Visual Communication Design / **8 master's majors**: Tourism Management · Rural Development · Resources and Environment · Forestry · Agronomy and Seed Industry · Materials and Chemical Engineering · Marxist Theory · Physical Education"],
        ["Documents", "13 items — 1) admission form, scholarship form and CV (Chinese/English, one recent photo, signed) 2) passport copy (personal details page; previous China visitors add the last 3 visa/residence permit pages) 3) highest diploma (notarised translation if not Chinese/English) 4) transcripts (bachelor's: from senior high school; graduate: from bachelor's) 5) language proof (bachelor's HSK 4 / master's HSK 5 at 180 or above) 6) 2 recommendation letters (master's only, associate professor or above, Chinese/English) 7) under 18: guardian's ID copy and guarantee 8) naturalised after immigration: naturalisation proof plus 4 years of entry/exit records or proof of 2+ years living abroad 9) Foreigner Physical Examination Record (valid to 30 July 2027) 10) non-criminal record 11) white-background colour 1-inch photo (jpg, 1–2 cm wide, 2–3 cm high, 300–500 pixels, under 100KB) 12) international student financial guarantee 13) awards and other documents (optional)"],
        ["Costs", "**Tuition — language 14,000 RMB a year** · **dormitory — International College (6-person) 800 RMB a year · Wujiang College (4-person) 1,200 RMB a year** · **insurance 1,000 RMB a year** · textbooks at cost · **bachelor's and master's tuition amounts are not listed in the guide's fee table** (the Presidential Scholarship can cover 100% of tuition)"],
        ["Scholarship", "**Tongren University Presidential Scholarship** — language 70% or 100% of tuition · bachelor's 100% of tuition · master's 100% tuition + 100% dormitory + 1,000 RMB a month for 10 months · priority for applicants recommended by overseas partner universities or outstanding alumni · submit the scholarship form with the admission application"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "汉语进修 380 名 · 本科 100 名 · 硕士 10 名 — 2027 年 7 月 30 日截止", "body": [
            _p("2027 年铜仁学院招收**中国语言（汉语）进修（非学历）380 名、本科 100 名、硕士 10 名**。三个课程都通过在线申请系统接收申请，并以电子邮件同步接收同样内容。年龄以 **2027 年 7 月 15 日**为基准计算。学校位于贵州省铜仁市碧江区川硐教育园区，是公立综合性大学，1920 年从明德学校起步，2006 年升格为本科院校，2020 年被指定为硕士学位授予单位。"),
            _t(["项目", "2027 学年标准"], [
                ["招生类别", "汉语进修（非学历）· 本科 · 硕士"],
                ["招生人数", "汉语进修 380 名 · 本科 100 名 · 硕士 10 名"],
                ["申请截止", "2027 年 7 月 30 日"],
                ["学制", "汉语进修 1 年（乌江学院另设 6 个月）· 本科 4 年 · 硕士 3 年"],
                ["学费", "汉语进修 14,000 元/年 — 本科·硕士在简章表格中未列金额"],
                ["奖学金", "校长奖学金 — 学费 70~100%（硕士另加宿舍费·生活费）"],
                ["年龄基准日", "2027 年 7 月 15 日"],
                ["位置", "贵州省铜仁市碧江区川硐教育园区"],
            ]),
            _n("以上日期为北京时间。"),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "本科 9 个专业 · 硕士 8 个专业 · 汉语进修 380 名（国际学院 100 · 乌江学院 280）", "body": [
            _p("**汉语进修**分国际学院（100 名，1 年）与乌江学院（280 名，1 年或 6 个月）。**本科**由经济管理学院 30 名、文学与传媒学院 30 名、农林工程与规划学院 15 名、大数据学院 15 名、其他学院 10 名组成，共 9 个专业；旅游管理、汉语言文学、秘书学、计算机科学与技术、土木工程按专业编设专属班 1 个。**硕士**由经济管理学院、农林工程与规划学院、材料与化学工程学院、马克思主义学院、大健康学院招收 8 个专业共 10 名。"),
            _t(["课程", "专业 · 学院"], [
                ["汉语进修", "国际学院 100 名（1 年）· 乌江学院 280 名（1 年·6 个月）"],
                ["本科（4 年）", "汉语言文学 · 旅游管理 · 秘书学 · 计算机科学与技术 · 土木工程 · 园林 · 材料化学与工程 · 体育教育 · 视觉传达设计"],
                ["硕士（3 年）", "旅游管理 · 农村发展 · 资源与环境 · 林业 · 农艺与种业 · 材料与化工 · 马克思主义理论 · 体育"],
                ["本科招生单位", "经济管理学院 30 名 · 文学与传媒学院 30 名 · 农林工程与规划学院 15 名 · 大数据学院 15 名 · 其他学院 10 名"],
                ["专属班", "本科 旅游管理·汉语言文学·秘书学·计算机科学与技术·土木工程 各编 1 个专业专属班"],
            ]),
            _n("专业与人数以简章及学校公布为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "汉语进修 40 周岁 · 本科 30 周岁 · 硕士 35 周岁以下 — 本科 HSK 4 级 · 硕士 HSK 5 级 180", "body": [
            _p("申请人须为持外国护照的非中国国籍者，身心健康、品行端正、无犯罪记录，能够遵守中国法律和铜仁学院校规。**语言标准**：本科 **HSK 4 级以上**，硕士 **HSK 5 级 180 分以上**，成绩须在 **2027 年 7 月 30 日**前有效；在中国大学以中文取得学位者可免 HSK。**汉语进修**不设 HSK 标准，高中毕业或同等学力即可申请。"),
            _t(["项目", "标准"], [
                ["国籍", "持外国护照的非中国国籍者"],
                ["共通", "身心健康 · 品行端正 · 无犯罪记录 · 遵守中国法律和校规"],
                ["汉语进修", "高中毕业或同等学力 · 40 周岁以下 · 无 HSK 要求"],
                ["本科", "高中毕业或同等学力 · HSK 4 级以上 · 30 周岁以下"],
                ["硕士", "学士学位或同等学力 · HSK 5 级 180 分以上 · 35 周岁以下"],
                ["年龄基准日", "2027 年 7 月 15 日"],
                ["未成年", "未满 18 周岁须提交监护人身份证复印件与保证书"],
            ]),
            _n("HSK 成绩须在 2027 年 7 月 30 日前有效。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "入学申请表·奖学金申请表·个人简历 + 护照·学历·成绩单·HSK·推荐信 等 13 项", "body": [
            _p("入学申请表、奖学金申请表、个人简历三份表格须附近期照片 1 张并由本人签名，简历用中文和英文填写。最高学历证明与成绩单若不是中文或英文，须附公证译文；本科申请者提交高中阶段起的成绩单，研究生申请者提交本科阶段起的成绩单。硕士申请者另交**副教授以上 2 名的推荐信 2 封**。放弃中国国籍取得外国国籍、或出生在国外取得外国国籍的申请者，须另交国籍相关材料。"),
            _t(["序号", "申请材料"], [
                ["1", "入学申请表 · 奖学金申请表 · 个人简历（中·英文，近期照片 1 张，本人签名）"],
                ["2", "护照复印件 — 个人信息页；曾到中国者附最近 3 次签证·居留许可页"],
                ["3", "最高学历证明 — 非中·英文须附公证译文"],
                ["4", "成绩单 — 本科从高中阶段起，研究生从本科阶段起 · 附公证译文"],
                ["5", "语言证明 — 本科 HSK 4 级 / 硕士 HSK 5 级 180 分以上（2027-07-30 前有效）"],
                ["6", "推荐信 2 封 — 仅硕士申请者，副教授以上，中·英文"],
                ["7", "未满 18 周岁 — 监护人身份证复印件与保证书"],
                ["8", "移民后取得外国国籍者 — 归化证明 + 最近 4 年出入境记录或海外实际居住 2 年以上证明"],
                ["9", "《外国人体格检查记录》 — 2027-07-30 前有效"],
                ["10", "无犯罪记录证明"],
                ["11", "白底彩色 1 寸照片 — 电子版 jpg，宽 1~2cm·高 2~3cm，300~500 像素，100KB 以下"],
                ["12", "国际学生经济担保书"],
                ["13", "获奖证明等其他材料（可选）"],
            ]),
            _n("提交的材料不退。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "校长奖学金 — 汉语进修 70~100% · 本科 100% · 硕士 学费+宿舍 100% + 生活费 1,000 元/月（10 个月）", "body": [
            _p("铜仁学院向成绩优秀的国际学生发放**校长奖学金**：汉语进修为学费的 **70% 或 100%**，本科为学费 **100%**；硕士为**学费与宿舍费 100%**，并另发**每月 1,000 元**的生活费，一年发 **10 个月**。获得海外合作大学或优秀校友推荐的申请者优先。奖学金在入学申请时一并提交**奖学金申请表**申请。"),
            _t(["课程", "校长奖学金内容"], [
                ["汉语进修", "学费的 70% 或 100%"],
                ["本科", "学费 100%"],
                ["硕士", "学费 100% + 宿舍费 100% + 生活费 1,000 元/月（年 10 个月）"],
                ["优待", "海外合作大学·优秀校友推荐者优先"],
                ["申请方法", "与入学申请同时提交奖学金申请表"],
            ]),
            _n("奖学金评定以学校公布为准。"),
        ]},
        {"id": "cost", "label": "COST", "h": "学费 汉语进修 14,000 元/年 · 宿舍 800·1,200 元/年 · 保险 1,000 元/年", "body": [
            _p("简章学费表列有汉语进修课程金额：**学费 14,000 元/年**，宿舍国际学院 6 人间 **800 元/年**、乌江学院 4 人间 **1,200 元/年**，保险 **1,000 元/年**，教材费按实际购买价格。**本科与硕士课程的学费在简章表格中未单独列出金额**；两个课程均由校长奖学金 100% 支持学费。"),
            _t(["项目", "金额（人民币）"], [
                ["学费 — 汉语进修", "14,000 / 年"],
                ["宿舍 — 国际学院（6 人间）", "800 / 年"],
                ["宿舍 — 乌江学院（4 人间）", "1,200 / 年"],
                ["保险费", "1,000 / 年"],
                ["教材费", "实际购买教材价格"],
                ["本科·硕士学费", "简章表格未列金额 — 校长奖学金 100% 支持学费"],
            ]),
            _n("费用以铜仁学院 2027 年国际学生招生简章为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请系统注册 → 填表上传 → 电子邮件同步提交 → 学校审核", "body": [
            _p("在铜仁学院国际学生在线申请系统创建账号，填写申请表并上传材料，并以电子邮件同步提交。入学申请表、奖学金申请表、个人简历须附最近照片 1 张并由本人签名。提交的材料不退。"),
            _t(["阶段", "申请流程"], [
                ["1. 在线申请", "在铜仁学院国际学生在线申请系统创建账号，填写表单并上传材料"],
                ["2. 电子邮件", "以电子邮件同步提交同样内容"],
                ["3. 材料清单", "入学申请表·奖学金申请表·个人简历·护照·学历·成绩单·语言证明·推荐信（硕士）·体格检查记录·无犯罪记录·经济担保"],
                ["4. 截止", "2027 年 7 月 30 日（北京时间）"],
            ]),
            _n("提交的材料不退还。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1920 年明德学校 · 2006 年本科院校 · 2020 年硕士授予单位 · 贵州铜仁", "body": [
            _t(["项目", "铜仁学院（Tongren University）"], [
                ["位置", "贵州省铜仁市碧江区川硐教育园区（川硐教育园区）"],
                ["历史", "1920 年明德学校（明德学校）起步 · 2006 年升格本科院校 · 2020 年硕士学位授予单位"],
                ["地位", "贵州省博士点立项建设单位 · 贵州省首个应用型转型示范校 · 教育部科学工作能力提升计划建设高校 · 中国黄炎培职业教育奖优秀学校奖"],
                ["规模", "全日制本科生 9,930 名 · 研究生 278 名 · 教职工 914 名（2026 年 3 月公示）"],
                ["国际交流", "15 国 80 余所高校合作"],
            ]),
            _p("铜仁学院位于贵州省铜仁市碧江区川硐教育园区，1920 年从明德学校起步，2006 年升格为本科院校，2020 年被指定为硕士学位授予单位。学校是贵州省博士点立项建设单位、贵州省首个应用型转型示范校，与 15 个国家 80 余所高校建立了合作关系。"),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "Language 380 · bachelor's 100 · master's 10 — closes 30 July 2027", "body": [
            _p("In 2027 Tongren University admits **380 Chinese language (non-degree) students, 100 bachelor's students and 10 master's students**. All three programmes take applications in the online application system and also receive the same materials by email. Age is counted as of **15 July 2027**. The university is in Chuandong Education Park, Bijiang District, Tongren, Guizhou — a public comprehensive university that began as Mingde School in 1920, became a degree college in 2006 and was designated a master's degree-awarding institution in 2020."),
            _t(["Item", "2027 standard"], [
                ["Category", "Chinese language (non-degree) · bachelor's · master's"],
                ["Places", "Language 380 · bachelor's 100 · master's 10"],
                ["Deadline", "30 July 2027"],
                ["Duration", "Language 1 year (Wujiang College also offers 6 months) · bachelor's 4 years · master's 3 years"],
                ["Tuition", "Language 14,000 RMB a year — bachelor's and master's amounts not listed in the guide's table"],
                ["Scholarship", "Presidential Scholarship — 70–100% of tuition (master's also dormitory and living allowance)"],
                ["Age reference date", "15 July 2027"],
                ["Location", "Chuandong Education Park, Bijiang District, Tongren, Guizhou"],
            ]),
            _n("All dates are Beijing time."),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "9 bachelor's majors · 8 master's majors · language 380 (International College 100, Wujiang College 280)", "body": [
            _p("The **language track** is split between the International College (100 places, 1 year) and Wujiang College (280 places, 1 year or 6 months). **Bachelor's** places are allocated to the School of Economics and Management (30), School of Literature and Media (30), School of Agriculture-Forestry Engineering and Planning (15), School of Big Data (15) and other schools (10), across 9 majors; Tourism Management, Chinese Language and Literature, Secretarial Studies, Computer Science and Technology and Civil Engineering each have a dedicated class. **Master's** places (10) are offered by the School of Economics and Management, School of Agriculture-Forestry Engineering and Planning, School of Materials and Chemical Engineering, School of Marxism and School of Health Sciences across 8 majors."),
            _t(["Programme", "Majors · schools"], [
                ["Chinese language", "International College 100 (1 year) · Wujiang College 280 (1 year or 6 months)"],
                ["Bachelor's (4 years)", "Chinese Language and Literature · Tourism Management · Secretarial Studies · Computer Science and Technology · Civil Engineering · Landscape Architecture · Materials Chemistry and Engineering · Physical Education · Visual Communication Design"],
                ["Master's (3 years)", "Tourism Management · Rural Development · Resources and Environment · Forestry · Agronomy and Seed Industry · Materials and Chemical Engineering · Marxist Theory · Physical Education"],
                ["Bachelor's allocation", "School of Economics and Management 30 · School of Literature and Media 30 · School of Agriculture-Forestry Engineering and Planning 15 · School of Big Data 15 · other schools 10"],
                ["Dedicated classes", "Bachelor's Tourism Management, Chinese Language and Literature, Secretarial Studies, Computer Science and Technology and Civil Engineering each form one dedicated class"],
            ]),
            _n("Majors and places follow the guide and the university's announcement."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Language under 40 · bachelor's under 30 · master's under 35 — bachelor's HSK 4 · master's HSK 5 at 180", "body": [
            _p("Applicants must be non-Chinese nationals with a foreign passport, physically and mentally healthy, of good conduct, with no criminal record, and able to follow Chinese law and Tongren University rules. **Language**: bachelor's applicants need **HSK 4 or above** and master's applicants **HSK 5 at 180 or above**, with the result valid by **30 July 2027**; HSK is waived for those holding a Chinese-taught degree from a Chinese university. The **language track** sets no HSK standard — a senior high school education or equivalent is enough."),
            _t(["Item", "Standard"], [
                ["Nationality", "Non-Chinese nationality with a foreign passport"],
                ["Common", "Physically and mentally healthy · good conduct · no criminal record · follows Chinese law and university rules"],
                ["Language track", "Senior high school graduate or equivalent · under 40 · no HSK requirement"],
                ["Bachelor's", "Senior high school graduate or equivalent · HSK 4 or above · under 30"],
                ["Master's", "Bachelor's degree or equivalent · HSK 5 at 180 or above · under 35"],
                ["Age reference date", "15 July 2027"],
                ["Minors", "Under 18: guardian's ID copy and guarantee"],
            ]),
            _n("HSK results must be valid by 30 July 2027."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Admission form, scholarship form and CV + passport, diploma, transcripts, HSK, recommendation letters — 13 items", "body": [
            _p("The admission form, scholarship form and CV each need one recent photo and the applicant's signature; the CV is written in Chinese and English. If the highest diploma or transcripts are not in Chinese or English, attach a notarised translation. Bachelor's applicants submit transcripts from senior high school onward and graduate applicants from the bachelor's degree onward. Master's applicants add **2 recommendation letters from associate professors or above**. Applicants who gave up Chinese nationality for a foreign nationality, or who were born abroad with a foreign nationality, add nationality-related documents."),
            _t(["No.", "Documents"], [
                ["1", "Admission form · scholarship form · CV (Chinese/English, one recent photo, signed)"],
                ["2", "Passport copy — personal details page; previous China visitors add the last 3 visa/residence permit pages"],
                ["3", "Highest diploma — notarised translation if not Chinese/English"],
                ["4", "Transcripts — bachelor's from senior high school; graduate from bachelor's · with notarised translation"],
                ["5", "Language proof — bachelor's HSK 4 / master's HSK 5 at 180 or above (valid to 30 July 2027)"],
                ["6", "2 recommendation letters — master's applicants only, associate professor or above, Chinese/English"],
                ["7", "Under 18 — guardian's ID copy and guarantee"],
                ["8", "Naturalised after immigration — naturalisation proof plus 4 years of entry/exit records or proof of 2+ years living abroad"],
                ["9", "Foreigner Physical Examination Record — valid to 30 July 2027"],
                ["10", "Non-criminal record"],
                ["11", "White-background colour 1-inch photo — jpg, 1–2 cm wide, 2–3 cm high, 300–500 pixels, under 100KB"],
                ["12", "International student financial guarantee"],
                ["13", "Awards and other documents (optional)"],
            ]),
            _n("Submitted documents are not returned."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Presidential Scholarship — language 70–100% · bachelor's 100% · master's 100% tuition and dormitory + 1,000 RMB a month for 10 months", "body": [
            _p("Tongren University awards a **Presidential Scholarship** to international students with strong results: for the **language track** 70% or 100% of tuition, for **bachelor's** 100% of tuition, and for **master's** 100% of tuition and dormitory plus a living allowance of **1,000 RMB a month for 10 months a year**. Applicants recommended by overseas partner universities or outstanding alumni are given priority. Apply by submitting the **scholarship form** together with the admission application."),
            _t(["Programme", "Presidential Scholarship"], [
                ["Chinese language", "70% or 100% of tuition"],
                ["Bachelor's", "100% of tuition"],
                ["Master's", "100% tuition + 100% dormitory + 1,000 RMB a month (10 months a year)"],
                ["Priority", "Recommended by overseas partner universities or outstanding alumni"],
                ["How to apply", "Submit the scholarship form with the admission application"],
            ]),
            _n("Scholarship decisions follow the university's announcement."),
        ]},
        {"id": "cost", "label": "COST", "h": "Tuition language 14,000 RMB a year · dormitory 800 or 1,200 RMB a year · insurance 1,000 RMB a year", "body": [
            _p("The guide's fee table lists the language programme: **tuition 14,000 RMB a year**, dormitory 800 RMB a year (International College, 6-person) or 1,200 RMB a year (Wujiang College, 4-person), insurance **1,000 RMB a year**, and textbooks at cost. **Bachelor's and master's tuition amounts are not listed separately in the guide's fee table**; for both programmes the Presidential Scholarship covers 100% of tuition."),
            _t(["Item", "Amount (RMB)"], [
                ["Tuition — Chinese language", "14,000 a year"],
                ["Dormitory — International College (6-person)", "800 a year"],
                ["Dormitory — Wujiang College (4-person)", "1,200 a year"],
                ["Insurance", "1,000 a year"],
                ["Textbooks", "At the price of the books bought"],
                ["Bachelor's and master's tuition", "Not listed in the guide's table — Presidential Scholarship covers 100% of tuition"],
            ]),
            _n("Fees follow Tongren University's 2027 international admissions guide."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Register in the online system → fill the form and upload → submit the same by email → university review", "body": [
            _p("Create an account in Tongren University's international student online application system, complete the application form and upload the documents, and submit the same by email. The admission form, scholarship form and CV each need one recent photo and the applicant's signature. Submitted documents are not returned."),
            _t(["Stage", "Application steps"], [
                ["1. Apply online", "Create an account in Tongren University's international student online application system, complete the form and upload the documents"],
                ["2. Email", "Submit the same materials by email"],
                ["3. Checklist", "Admission form · scholarship form · CV · passport · diploma · transcripts · language proof · recommendation letters (master's) · medical record · non-criminal record · financial guarantee"],
                ["4. Deadline", "30 July 2027 (Beijing time)"],
            ]),
            _n("Submitted documents are not returned."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Mingde School 1920 · degree college 2006 · master's degree-awarding institution 2020 · Tongren, Guizhou", "body": [
            _t(["Item", "Tongren University"], [
                ["Location", "Chuandong Education Park, Bijiang District, Tongren, Guizhou"],
                ["History", "Began as Mingde School in 1920 · became a degree college in 2006 · master's degree-awarding institution in 2020"],
                ["Status", "Guizhou doctoral programme construction unit · Guizhou's first applied-transformation demonstration college · MOE science work capability programme university · China Huang Yanpei Vocational Education Award outstanding school"],
                ["Scale", "9,930 full-time bachelor's students · 278 graduate students · 914 staff (March 2026 public notice)"],
                ["International", "Cooperation with 80+ universities in 15 countries"],
            ]),
            _p("Tongren University is in Chuandong Education Park, Bijiang District, Tongren, Guizhou. It began as Mingde School in 1920, became a degree college in 2006 and was designated a master's degree-awarding institution in 2020. It is a Guizhou doctoral programme construction unit and the province's first applied-transformation demonstration college, with partnerships with 80+ universities in 15 countries."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/243", "label_zh": "다음 카페 요강 글 (V6Iw/243)", "label_en": "Cafe post (V6Iw/243)", "kind": "cafe"},
    ],
}


PAGES = [TREC]
