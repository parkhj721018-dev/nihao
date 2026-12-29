# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-30 02:30 야간 동기화분 (어학연수 2편)

- 海南大学 2027-2028 学年中国语言文化进修 — 카페 V6Iw/241 (12-29 23:56 공개 발행)
- 山东大学（威海） 2027 汉语进修项目 — 카페 V6Iw/242 (12-30 00:28 공개 발행)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


HNU = {
    "slug": "hainanu-language-2027",
    "cat": "course",
    "order": 146,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/241",
    "checked": "2026. 12. 30",
    "title_zh": "海南大学 2027-2028 学年中国语言文化进修 — 7 月 10 日截止，一学期 8,050 元，6 个等级",
    "title_en": "Hainan University 2027–2028 Chinese Language and Culture Programme — closes 10 July, 8,050 RMB a semester, six levels",
    "crumb_zh": "海南大学 中国语言文化进修（2027-2028）",
    "crumb_en": "Hainan University — Chinese Language and Culture Programme (2027–2028)",
    "eyebrow_zh": "海南省海口市美兰区人民大道 58 号（海甸校区） · 1983 年建校 · 2007 年两校合并 · 国家「211 工程」· 国家「双一流」建设高校 · 教育部与海南省「部省合建」高校 · 作物学世界一流学科 · 2026 软科中国大学排名第 87 位 / 非学历 · 中国语言文化进修项目 · 6 个等级（入学后考试分班） / 2027 秋季：2027 年 9 月入学 · 申请截止 2027-07-10 / 2028 春季：2028 年 3 月入学 · 申请截止 2027-12-31 / 18~60 周岁 · 非中国国籍 · 无 HSK 要求 / 学费 一学期 8,050 · 一年 16,100 元 · 申请费 400 元（不退）· 宿舍 1 人间 3,200 · 2 人间 1,600 元/学期 · 保险 400 元/学期 · 800 元/年",
    "eyebrow_en": "HAIKOU, HAINAN · 58 RENMIN AVENUE, MEILAN DISTRICT (HAIDIAN CAMPUS) · FOUNDED 1983 · MERGED 2007 · PROJECT 211 · DOUBLE FIRST-CLASS · CO-BUILT BY THE MOE AND HAINAN PROVINCE · CROP SCIENCE WORLD-CLASS DISCIPLINE · RANKED 87TH IN CHINA (2026 SHANGHAI RANKING) / NON-DEGREE · CHINESE LANGUAGE AND CULTURE PROGRAMME · SIX LEVELS (PLACEMENT TEST ON ARRIVAL) / AUTUMN 2027: SEPTEMBER 2027 ENTRY · APPLICATION CLOSES 10 JULY 2027 / SPRING 2028: MARCH 2028 ENTRY · APPLICATION CLOSES 31 DECEMBER 2027 / AGED 18–60 · NON-CHINESE NATIONALITY · NO HSK REQUIREMENT / TUITION 8,050 RMB A SEMESTER · 16,100 RMB A YEAR · APPLICATION FEE 400 RMB (NON-REFUNDABLE) · DORMITORY SINGLE 3,200 · DOUBLE 1,600 RMB A SEMESTER · INSURANCE 400 RMB A SEMESTER, 800 RMB A YEAR",
    "h1_zh": "海南大学 2027-2028 学年中国语言文化进修项目",
    "h1_en": "Hainan University: 2027–2028 Chinese Language and Culture Programme",
    "sub_zh": "海口 · 1983 年 · 211·双一流·部省合建 · 非学历 · 6 个等级 · 7 月 10 日截止 · 18~60 周岁 · HSK 无要求 · 学费 8,050 元/学期",
    "sub_en": "Haikou · founded 1983 · 211 and Double First-Class · co-built by the MOE and Hainan · non-degree · six levels · closes 10 July · aged 18–60 · no HSK required · tuition 8,050 RMB a semester",
    "desc_zh": "海南大学 2027-2028 学年中国语言文化进修项目：2027 年 9 月入学（秋季）申请 2027 年 7 月 10 日截止，2028 年 3 月入学（春季）申请 2027 年 12 月 31 日截止。18~60 周岁、非中国国籍，不设 HSK 要求，入学后考试分入 6 个等级。学费一学期 8,050 元、一年 16,100 元，申请费 400 元，宿舍 1 人间 3,200 元、2 人间 1,600 元/学期。",
    "desc_en": "Hainan University 2027–2028 Chinese Language and Culture Programme: September 2027 (autumn) applications close 10 July 2027 and March 2028 (spring) applications close 31 December 2027. Open to non-Chinese nationals aged 18–60 with no HSK requirement; a placement test on arrival sorts students into six levels. Tuition 8,050 RMB a semester or 16,100 RMB a year, application fee 400 RMB, dormitory 3,200 RMB (single) or 1,600 RMB (double) a semester.",
    "lead_zh": "**海南大学 2027-2028 学年中国语言文化进修项目**面向国际学生招生（非学历）。学校**1983 年**创办于海南省海口市海甸，2007 年两校合并，是国家「211 工程」重点建设高校、国家「双一流」建设高校，由教育部与海南省「部省合建」，**作物学**是世界一流学科；2026 软科中国大学排名第 87 位。**秋季学期（2027 年 9 月入学）**的申请截止日期为 **2027 年 7 月 10 日**，**春季学期（2028 年 3 月入学）**为 **2027 年 12 月 31 日**。课程分 **6 个等级**，入学后通过考试分班；**不设 HSK 成绩要求**。**资格**：**18~60 周岁**、非中国国籍、身心健康、品行良好。**费用**：**学费一学期 8,050 元、一年 16,100 元**，申请费 400 元（不退），宿舍 1 人间 3,200 元、2 人间 1,600 元/学期，保险 400 元/学期、800 元/年。**奖学金**：中国政府奖学金（国别项目）、国际中文教师奖学金、海南省华文教育奖学金。",
    "lead_en": "**Hainan University's 2027–2028 Chinese Language and Culture Programme** is open to international students (non-degree). Founded in **1983** at Haidian, Haikou, Hainan, the university was formed by a 2007 merger and is a national Project 211 and Double First-Class university, co-built by the Ministry of Education and Hainan Province, with **Crop Science** as a world-class discipline; it ranks 87th in the 2026 Shanghai Ranking of Chinese universities. The **autumn semester (September 2027 entry)** application deadline is **10 July 2027**, and the **spring semester (March 2028 entry)** deadline is **31 December 2027**. The programme has **six levels** set by a placement test on arrival, and **no HSK score is required**. **Eligibility**: **aged 18–60**, non-Chinese nationality, physically and mentally healthy, good conduct. **Costs**: **tuition 8,050 RMB a semester or 16,100 RMB a year**, application fee 400 RMB (non-refundable), dormitory 3,200 RMB (single) or 1,600 RMB (double) a semester, insurance 400 RMB a semester or 800 RMB a year. **Scholarships**: Chinese Government Scholarship (country programme), International Chinese Language Teachers Scholarship, Hainan Provincial Huawen Education Scholarship.",
    "tags_zh": [
        "2027 秋季：2027 年 9 月入学 · 申请截止 2027-07-10 / 2028 春季：2028 年 3 月入学 · 申请截止 2027-12-31",
        "非学历 · 6 个等级（入学后考试分班）· 18~60 周岁 · 非中国国籍 · HSK 无要求",
        "材料：护照复印件（有效期 1 年以上）· 最高学历毕业证与成绩单 · 《外国人体格检查记录》（6 个月）· 无犯罪记录证明 · 资金证明（一学期 3 万元·一年 5 万元以上）",
        "学费 一学期 8,050 元 · 一年 16,100 元 · 申请费 400 元（不退）· 宿舍 1 人间 3,200 元·2 人间 1,600 元/学期 · 保险 400 元/学期·800 元/年",
    ],
    "tags_en": [
        "Autumn 2027: September 2027 entry · applications close 10 July 2027 / Spring 2028: March 2028 entry · applications close 31 December 2027",
        "Non-degree · six levels (placement test on arrival) · aged 18–60 · non-Chinese nationality · no HSK requirement",
        "Documents: passport copy (valid at least one year) · highest diploma and transcripts · Foreigner Physical Examination Record (6 months) · non-criminal record · financial proof (30,000 RMB for one semester, 50,000 RMB for one year)",
        "Tuition 8,050 RMB a semester · 16,100 RMB a year · application fee 400 RMB (non-refundable) · dormitory single 3,200, double 1,600 RMB a semester · insurance 400 RMB a semester, 800 RMB a year",
    ],
    "facts_zh": [
        ["学校", "**海南大学（Hainan University）** · 海南省海口市美兰区人民大道 58 号（海甸校区）· **1983 年**建校 · 1958 年华南热带农业大学 · 2007 年两校合并 · 2008 年国家「211 工程」重点建设高校 · 2017 年·2022 年两次国家「双一流」建设高校 · 世界一流学科建设学科 **作物学** · 教育部与海南省「部省合建」高校 · 2026 软科中国大学排名第 **87** 位 · 37 个学院 · 全日制学生 5 万余人（2026 年 10 月）· 海甸·儋州·观澜湖·崖州校区 · 国际学生事务由海南大学国际教育学院负责"],
        ["项目", "**中国语言文化进修项目（非学历）** · 6 个等级（入学后考试分班）· 教室授课（听·说·读·写）+ 语言·文化体验活动 · 修满规定学时并通过考试颁发结业证书"],
        ["申请时间", "**2027 秋季（2027 年 9 月入学）申请截止 2027-07-10** · **2028 春季（2028 年 3 月入学）申请截止 2027-12-31** · 在海南大学国际学生在线服务系统提交申请与材料并缴纳申请费"],
        ["申请资格", "**18~60 周岁** · **非中国国籍**（符合中国出入境要求）· 身心健康 · 品行良好 · 尊重中国文化与风俗 · 遵守中国法律与海南大学规定"],
        ["语言", "**不设 HSK 成绩要求** · 入学后考试决定等级（共 6 个等级）"],
        ["申请材料", "6 项 — ① 护照复印件（有效期 1 年以上）② 最高学历毕业证书与成绩单（中文·英文）③ 《外国人体格检查记录》（学校指定表，结果 6 个月有效）④ 无犯罪记录证明（申请前 6 个月内签发）⑤ 资金证明（一学期 3 万元·一年 5 万元以上）⑥ 中国其他高校在读生：有效签证·居留许可 + 学习结束·转学证明 / 在职者：在职证明 · 须用扫描仪彩色扫描并上传"],
        ["费用", "**学费 一学期 8,050 元 · 一年 16,100 元** · **申请费 400 元**（提交材料时缴纳，不退）· **宿舍 15 号楼 1 人间 3,200 元/学期 · 16 号楼 2 人间 1,600 元/学期**（水电另付）· **保险 400 元/学期 · 800 元/年** · 体检费约 500 元 · 校内餐饮约 1,500 元/月 · 教材费按实际购买"],
        ["奖学金", "中国政府奖学金（国别项目）· 国际中文教师奖学金 · 海南省华文教育奖学金 — 各奖学金日程以相应招生简章为准"],
    ],
    "facts_en": [
        ["University", "**Hainan University** · 58 Renmin Avenue, Meilan District, Haikou, Hainan (Haidian Campus) · **founded 1983** · South China University of Tropical Agriculture (1958) · merged 2007 · Project 211 national key university (2008) · Double First-Class in 2017 and 2022 · world-class discipline **Crop Science** · co-built by the Ministry of Education and Hainan Province · ranked **87th** in the 2026 Shanghai Ranking · 37 colleges · 50,000+ full-time students (October 2026) · Haidian, Danzhou, Guanlanhu and Yazhou campuses · international students handled by Hainan University College of International Education"],
        ["Programme", "**Chinese Language and Culture Programme (non-degree)** · six levels (placement test on arrival) · classroom teaching (listening, speaking, reading, writing) plus language and culture activities · certificate on completing the required hours and passing the test"],
        ["Timeline", "**Autumn 2027 (September 2027 entry) closes 10 July 2027** · **Spring 2028 (March 2028 entry) closes 31 December 2027** · apply and upload documents in Hainan University's international student online service system and pay the application fee"],
        ["Eligibility", "**aged 18–60** · **non-Chinese nationality** (meeting China's entry requirements) · physically and mentally healthy · good conduct · respects Chinese culture and customs · follows Chinese law and Hainan University rules"],
        ["Language", "**no HSK score requirement** · level decided by the test after arrival (six levels in all)"],
        ["Documents", "6 items — 1) passport copy (valid at least one year) 2) highest diploma and transcripts (Chinese or English) 3) Foreigner Physical Examination Record (university form, valid 6 months) 4) non-criminal record (issued within 6 months before applying) 5) financial proof (30,000 RMB for one semester, 50,000 RMB for one year) 6) students at another Chinese university: valid visa and residence permit plus study-completion or transfer certificate / employed applicants: employment certificate · colour scans only, made with a scanner"],
        ["Costs", "**Tuition 8,050 RMB a semester · 16,100 RMB a year** · **application fee 400 RMB** (paid with the documents, non-refundable) · **dormitory Building 15 single 3,200 RMB a semester · Building 16 double 1,600 RMB a semester** (water and electricity extra) · **insurance 400 RMB a semester · 800 RMB a year** · medical check about 500 RMB · campus meals about 1,500 RMB a month · textbooks at cost"],
        ["Scholarships", "Chinese Government Scholarship (country programme) · International Chinese Language Teachers Scholarship · Hainan Provincial Huawen Education Scholarship — check each scholarship's own guide for dates"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "秋季 2027 年 9 月入学 · 申请截止 2027-07-10 / 春季 2028 年 3 月入学 · 申请截止 2027-12-31", "body": [
            _p("海南大学中国语言文化进修项目**非学历**，按中文水平分 **6 个等级**。**秋季学期**于 **2027 年 9 月**入学，申请截止 **2027 年 7 月 10 日**；**春季学期**于 **2028 年 3 月**入学，申请截止 **2027 年 12 月 31 日**。在线申请在海南大学国际学生在线服务系统完成：填写申请信息、上传材料并同时缴纳申请费 **400 元**。"),
            _t(["项目", "2027-2028 学年标准"], [
                ["招生类别", "中国语言文化进修（中国语言文化进修项目）— 非学历"],
                ["等级", "6 个等级 — 入学后考试分班"],
                ["秋季学期", "2027 年 9 月入学 — 申请截止 2027 年 7 月 10 日"],
                ["春季学期", "2028 年 3 月入学 — 申请截止 2027 年 12 月 31 日"],
                ["申请资格", "18~60 周岁 · 非中国国籍 · 身心健康 · 品行良好"],
                ["学费", "一学期 8,050 元 · 一年 16,100 元"],
                ["申请费", "400 元（不退）"],
                ["宿舍", "1 人间 3,200 元 · 2 人间 1,600 元 / 学期"],
                ["保险费", "一学期 400 元 · 一年 800 元"],
                ["位置", "海南省海口市美兰区人民大道 58 号（海甸校区）"],
            ]),
            _n("以上日期为北京时间。名额与开班以学校通知为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "18~60 周岁 · 非中国国籍 · 无 HSK 要求", "body": [
            _p("申请人须为**非中国国籍**，年龄 **18~60 周岁**，身心健康、品行良好，尊重中国文化与风俗，符合中国出入境要求，并遵守中国法律和海南大学规定。本简章**不设 HSK 分数要求**，等级以入学后的考试结果决定。"),
            _t(["项目", "申请资格"], [
                ["国籍", "非中国国籍 — 符合中国出入境要求"],
                ["年龄", "18~60 周岁"],
                ["健康", "身心健康"],
                ["品行", "品行良好，尊重中国文化与风俗"],
                ["遵守", "遵守中国法律和海南大学规定"],
                ["语言要求", "简章不设 HSK 分数标准"],
            ]),
            _p("本课程为**非学历**进修课程，分 6 个等级，学生按自己的中文水平进入相应班级。"),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "6 个等级 · 教室授课 + 语言·文化体验活动 · 修满学时并通过考试颁发结业证书", "body": [
            _p("课程按中文水平分 **6 个等级**，入学时通过考试决定从哪个等级开始。教学以课堂听·说·读·写训练为主，并安排**语言·文化体验活动**，帮助学生了解中国语言文化与风俗。简章未另列 HSK 分数要求。"),
            _t(["项目", "内容"], [
                ["等级", "6 个等级 — 入学后考试结果分班"],
                ["教学", "以教室授课为主 — 听·说·读·写"],
                ["体验活动", "语言·文化体验活动"],
                ["结业", "修满规定学时并通过考试颁发结业证书"],
                ["语言要求", "简章不另设 HSK 分数标准"],
            ]),
            _n("分班与课程以入学考试及学校公布的课表为准。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "护照 · 学历与成绩单 · 体格检查记录 · 无犯罪记录证明 · 资金证明", "body": [
            _p("提交护照复印件、最高学历毕业证书与成绩单（中文或英文）、《外国人体格检查记录》、无犯罪记录证明和资金证明的扫描件。《外国人体格检查记录》须用学校提供的指定表，检查结果 **6 个月**内有效；无犯罪记录证明通常须在申请前 **6 个月**内签发。资金证明要求：**一学期申请者 3 万元、一年申请者 5 万元以上**。在中国其他大学就读的学生另交学习结束或转学证明，在职者另交在职证明。"),
            _t(["序号", "申请材料（扫描件）"], [
                ["1", "护照复印件 — 护照有效期 1 年以上"],
                ["2", "最高学历毕业证书与成绩单（中文·英文）"],
                ["3", "《外国人体格检查记录》 — 学校指定表，结果 6 个月有效"],
                ["4", "无犯罪记录证明 — 申请前 6 个月内签发"],
                ["5", "资金证明 — 一学期 3 万元 · 一年 5 万元以上"],
                ["6", "中国其他大学在读生：有效签证·居留许可 + 学习结束·转学证明 / 在职者：在职证明"],
                ["提交", "须用扫描仪彩色扫描后上传至在线申请系统，不接受手机拍照件"],
            ]),
            _n("材料不齐会延误审核。"),
        ]},
        {"id": "cost", "label": "COST", "h": "学费 一学期 8,050 元 · 一年 16,100 元 · 申请费 400 元", "body": [
            _p("学费**一学期 8,050 元、一学年 16,100 元**。申请费 **400 元**，提交材料时一并缴纳，**不予退还**。宿舍 15 号楼 1 人间一学期 3,200 元，16 号楼 2 人间 1,600 元，水电费用另计；教材费按实际购买教材的价格结算。保险费一学期 400 元、一年 800 元；体检费约 500 元；校内伙食费约每月 1,500 元。"),
            _t(["项目", "金额（人民币）"], [
                ["申请费", "400 — 提交材料时缴纳，不退"],
                ["学费", "8,050 / 学期 · 16,100 / 年"],
                ["宿舍 — 1 人间（15 号楼）", "3,200 / 学期"],
                ["宿舍 — 2 人间（16 号楼）", "1,600 / 学期"],
                ["保险费", "400 / 学期 · 800 / 年"],
                ["体检费", "约 500"],
                ["校内伙食费", "约 1,500 / 月"],
                ["教材费", "按实际购买教材价格"],
            ]),
            _n("费用以海南大学 2027-2028 学年招生简章为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 学校审核并报有关部门 → 电子录取通知书与 JW202 → 办理签证并注册", "body": [
            _p("在海南大学国际学生在线服务系统注册，填写申请信息，上传材料扫描件并缴纳申请费。学校先审核材料，再报有关部门审批；录取后向学生发送**电子录取通知书**和《外国留学人员来华确认表》（**JW202**）。录取学生持护照、录取通知书、JW202 表和体格检查表到中国驻外使领馆申请学习签证，并按录取通知书注明的日期到校注册。"),
            _t(["阶段", "申请流程"], [
                ["1. 在线申请", "海南大学国际学生在线服务系统 — 填写信息 · 上传材料 · 缴纳申请费 400 元"],
                ["2. 学校审核", "学校审核材料并报有关部门审批"],
                ["3. 录取通知", "电子录取通知书与《外国留学人员来华确认表》（JW202）"],
                ["4. 签证", "持护照·录取通知书·JW202 表·体格检查表到中国使领馆申请学习签证"],
                ["5. 注册", "按录取通知书注明的日期到校注册"],
            ]),
            _n("材料不全将延误审核；只接受扫描仪彩色扫描件，不接受手机拍照件。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1983 年建校 · 2007 年合并 · 211·双一流·部省合建 · 2026 软科第 87 位", "body": [
            _t(["项目", "海南大学（HNU）"], [
                ["位置", "海南省海口市美兰区人民大道 58 号 — 海甸校区"],
                ["历史", "1983 年海南大学建校 · 1958 年华南热带农业大学 · 2007 年两校合并"],
                ["地位", "国家「211 工程」· 国家「双一流」建设高校 · 教育部与海南省「部省合建」高校"],
                ["一流学科", "作物学 — 两次进入世界一流学科建设名单"],
                ["规模", "37 个学院 · 全日制学生 5 万余人（2026 年 10 月）"],
                ["排名", "2026 软科中国大学排名全国第 87 位"],
                ["留学生事务", "海南大学国际教育学院"],
            ]),
            _p("海南大学 1983 年创办于海口海甸，2007 年与华南热带农业大学合并组建新的海南大学，2008 年成为国家「211 工程」重点建设高校，2017 年、2022 年两次入选国家「双一流」建设高校，世界一流学科建设学科为作物学，是教育部与海南省「部省合建」高校。学校有海甸、儋州、观澜湖、崖州等校区，全日制学生 5 万余人；国际学生事务由海南大学国际教育学院负责。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金（国别项目）· 国际中文教师奖学金 · 海南省华文教育奖学金", "body": [
            _p("国际学生可申请**中国政府奖学金（国别项目）**、**国际中文教师奖学金**和**海南省华文教育奖学金**。各奖学金的日程与条件须查看相应招生简章。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Autumn September 2027 entry · closes 10 July 2027 / Spring March 2028 entry · closes 31 December 2027", "body": [
            _p("Hainan University's Chinese Language and Culture Programme is **non-degree** and has **six levels** by Chinese proficiency. The **autumn semester** starts in **September 2027** and applications close on **10 July 2027**; the **spring semester** starts in **March 2028** and applications close on **31 December 2027**. Apply online in Hainan University's international student online service system: fill in the application, upload documents and pay the **400 RMB** application fee at the same time."),
            _t(["Item", "2027–2028 standard"], [
                ["Category", "Chinese Language and Culture Programme — non-degree"],
                ["Levels", "Six levels — placement test on arrival"],
                ["Autumn semester", "September 2027 entry — applications close 10 July 2027"],
                ["Spring semester", "March 2028 entry — applications close 31 December 2027"],
                ["Eligibility", "Aged 18–60 · non-Chinese nationality · physically and mentally healthy · good conduct"],
                ["Tuition", "8,050 RMB a semester · 16,100 RMB a year"],
                ["Application fee", "400 RMB (non-refundable)"],
                ["Dormitory", "Single 3,200 · double 1,600 RMB a semester"],
                ["Insurance", "400 RMB a semester · 800 RMB a year"],
                ["Location", "58 Renmin Avenue, Meilan District, Haikou, Hainan (Haidian Campus)"],
            ]),
            _n("All dates are Beijing time. Places and class openings follow the university's notice."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Aged 18–60 · non-Chinese nationality · no HSK requirement", "body": [
            _p("Applicants must be **non-Chinese nationals** aged **18–60**, physically and mentally healthy, of good conduct, respectful of Chinese culture and customs, meeting China's entry requirements and willing to follow Chinese law and Hainan University rules. The guide sets **no HSK score requirement**; the level is decided by the test after arrival."),
            _t(["Item", "Requirement"], [
                ["Nationality", "Non-Chinese nationality — meeting China's entry requirements"],
                ["Age", "18–60"],
                ["Health", "Physically and mentally healthy"],
                ["Conduct", "Good conduct; respects Chinese culture and customs"],
                ["Compliance", "Follows Chinese law and Hainan University rules"],
                ["Language", "No HSK score standard in the guide"],
            ]),
            _p("This is a **non-degree** programme with six levels; students start in the class that fits their Chinese level."),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "Six levels · classroom teaching plus language and culture activities · certificate on completion", "body": [
            _p("The programme has **six levels** by Chinese proficiency; a test at entry decides the starting level. Teaching centres on classroom listening, speaking, reading and writing, with **language and culture activities** to help students understand Chinese language, culture and customs. The guide does not list a separate HSK score requirement."),
            _t(["Item", "Details"], [
                ["Levels", "Six levels — placed by the test on arrival"],
                ["Teaching", "Mainly classroom teaching — listening, speaking, reading, writing"],
                ["Activities", "Language and culture activities"],
                ["Completion", "Certificate after completing the required hours and passing the test"],
                ["Language", "No separate HSK score standard in the guide"],
            ]),
            _n("Placement and courses follow the entry test and the timetable published by the university."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Passport · diploma and transcripts · medical record · non-criminal record · financial proof", "body": [
            _p("Upload scans of the passport copy, highest diploma and transcripts (Chinese or English), Foreigner Physical Examination Record, non-criminal record and financial proof. The Foreigner Physical Examination Record must use the university's form and is valid for **6 months**; the non-criminal record is usually issued within **6 months** before applying. Financial proof: **30,000 RMB for one-semester applicants, 50,000 RMB or more for one-year applicants**. Students at another Chinese university add a study-completion or transfer certificate; employed applicants add an employment certificate."),
            _t(["No.", "Documents (scans)"], [
                ["1", "Passport copy — passport valid at least one year"],
                ["2", "Highest diploma and transcripts (Chinese or English)"],
                ["3", "Foreigner Physical Examination Record — university form, valid 6 months"],
                ["4", "Non-criminal record — issued within 6 months before applying"],
                ["5", "Financial proof — 30,000 RMB for one semester · 50,000 RMB or more for one year"],
                ["6", "Students at another Chinese university: valid visa and residence permit + study-completion or transfer certificate / employed applicants: employment certificate"],
                ["Submission", "Colour scans made with a scanner and uploaded to the online system; phone photos are not accepted"],
            ]),
            _n("Incomplete documents delay the review."),
        ]},
        {"id": "cost", "label": "COST", "h": "Tuition 8,050 RMB a semester · 16,100 RMB a year · application fee 400 RMB", "body": [
            _p("Tuition is **8,050 RMB a semester, 16,100 RMB a school year**. The **400 RMB** application fee is paid with the documents and is **non-refundable**. Dormitory Building 15 single rooms are 3,200 RMB a semester and Building 16 double rooms 1,600 RMB, with water and electricity charged separately; textbooks are charged at the price of the books bought. Insurance is 400 RMB a semester or 800 RMB a year; the medical check costs about 500 RMB; campus food is about 1,500 RMB a month."),
            _t(["Item", "Amount (RMB)"], [
                ["Application fee", "400 — paid with the documents, non-refundable"],
                ["Tuition", "8,050 a semester · 16,100 a year"],
                ["Dormitory — single (Building 15)", "3,200 a semester"],
                ["Dormitory — double (Building 16)", "1,600 a semester"],
                ["Insurance", "400 a semester · 800 a year"],
                ["Medical check", "About 500"],
                ["Campus meals", "About 1,500 a month"],
                ["Textbooks", "At the price of the books bought"],
            ]),
            _n("Fees follow Hainan University's 2027–2028 admissions guide."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online → university review and report → electronic admission notice and JW202 → visa and registration", "body": [
            _p("Register in Hainan University's international student online service system, complete the application, upload document scans and pay the application fee. The university reviews the documents and reports them to the relevant authority; on admission it sends the **electronic admission notice** and the Foreign Study Visa Confirmation Form (**JW202**). Admitted students apply for the student visa at the Chinese embassy or consulate with their passport, admission notice, JW202 form and medical record, and register at the university on the date shown in the admission notice."),
            _t(["Stage", "Application steps"], [
                ["1. Apply online", "Hainan University international student online service system — form, document upload, 400 RMB application fee"],
                ["2. Review", "University reviews the documents and reports them to the authority"],
                ["3. Admission notice", "Electronic admission notice and Foreign Study Visa Confirmation Form (JW202)"],
                ["4. Visa", "Apply for the student visa at the Chinese embassy or consulate with passport, admission notice, JW202 and medical record"],
                ["5. Registration", "Register at the university on the date shown in the admission notice"],
            ]),
            _n("Incomplete documents delay the review; only colour scans made with a scanner are accepted, not phone photos."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1983 · merged 2007 · 211, Double First-Class, co-built by the MOE and Hainan · 87th in 2026 Shanghai Ranking", "body": [
            _t(["Item", "Hainan University (HNU)"], [
                ["Location", "58 Renmin Avenue, Meilan District, Haikou, Hainan — Haidian Campus"],
                ["History", "Hainan University founded 1983 · South China University of Tropical Agriculture 1958 · merged 2007"],
                ["Status", "Project 211 · Double First-Class · co-built by the Ministry of Education and Hainan Province"],
                ["World-class discipline", "Crop Science — on the world-class discipline list twice"],
                ["Scale", "37 colleges · 50,000+ full-time students (October 2026)"],
                ["Ranking", "87th in the 2026 Shanghai Ranking of Chinese universities"],
                ["International student affairs", "Hainan University College of International Education"],
            ]),
            _p("Hainan University was founded in 1983 at Haidian, Haikou, and was formed in 2007 by merging with the South China University of Tropical Agriculture. It became a Project 211 national key university in 2008 and a Double First-Class university in 2017 and 2022, with Crop Science as its world-class discipline; it is co-built by the Ministry of Education and Hainan Province. The university has Haidian, Danzhou, Guanlanhu and Yazhou campuses and more than 50,000 full-time students; international student affairs are handled by the College of International Education."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese Government Scholarship (country programme) · International Chinese Language Teachers Scholarship · Hainan Provincial Huawen Education Scholarship", "body": [
            _p("International students may apply for the **Chinese Government Scholarship (country programme)**, the **International Chinese Language Teachers Scholarship** and the **Hainan Provincial Huawen Education Scholarship**. Check each scholarship's own guide for dates and conditions."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/241", "label_zh": "다음 카페 요강 글 (V6Iw/241)", "label_en": "Cafe post (V6Iw/241)", "kind": "cafe"},
    ],
}


SDUW = {
    "slug": "sdu-weihai-language-2027",
    "cat": "course",
    "order": 147,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/242",
    "checked": "2026. 12. 30",
    "title_zh": "山东大学（威海）2027 年汉语进修 — 6 月 30 日截止，一学期 7,000 元，每周 20 学时",
    "title_en": "Shandong University (Weihai) 2027 Chinese Language Programme — closes 30 June, 7,000 RMB a semester, 20 hours a week",
    "crumb_zh": "山东大学（威海） 汉语进修（2027）",
    "crumb_en": "Shandong University (Weihai) — Chinese Language Programme (2027)",
    "eyebrow_zh": "山东省威海市文化西路 180 号 · 1984 年威海校区建校 · 教育部直属综合大学 · 国家「985 工程」·「211 工程」·「双一流」建设高校（山东大学）· 一校三地（济南·威海·青岛） / 非学历 · 汉语进修项目 · 一学期或一学年 · 每周 20 学时必修 + 选修课 / 春季：2027 年 2 月~7 月 · 申请截止 2026-12-31 / 秋季：2027 年 9 月~2028 年 1 月 · 申请截止 2027-06-30 / 高中毕业以上 · 非中国国籍 · 无犯罪记录 / 学费 一学期 7,000 · 一年 14,000 元 · 注册费 400 元（不退）· 宿舍 2 人间 33 元/天/床位 · 保险 400~600 元/学期",
    "eyebrow_en": "180 WENHUA WEST ROAD, WEIHAI, SHANDONG · WEIHAI CAMPUS FOUNDED 1984 · UNIVERSITY DIRECTLY UNDER THE MINISTRY OF EDUCATION · PROJECT 985 · PROJECT 211 · DOUBLE FIRST-CLASS (SHANDONG UNIVERSITY) · ONE UNIVERSITY, THREE CAMPUSES (JINAN, WEIHAI, QINGDAO) / NON-DEGREE · CHINESE LANGUAGE PROGRAMME · ONE SEMESTER OR ONE YEAR · 20 COMPULSORY CLASS HOURS A WEEK + ELECTIVES / SPRING: FEBRUARY–JULY 2027 · CLOSES 31 DECEMBER 2026 / AUTUMN: SEPTEMBER 2027 – JANUARY 2028 · CLOSES 30 JUNE 2027 / SENIOR HIGH SCHOOL GRADUATE OR ABOVE · NON-CHINESE NATIONALITY · NO CRIMINAL RECORD / TUITION 7,000 RMB A SEMESTER · 14,000 RMB A YEAR · REGISTRATION FEE 400 RMB (NON-REFUNDABLE) · DORMITORY DOUBLE ROOM 33 RMB A DAY PER BED · INSURANCE 400–600 RMB A SEMESTER",
    "h1_zh": "山东大学（威海）2027 年汉语进修项目",
    "h1_en": "Shandong University (Weihai): 2027 Chinese Language Programme",
    "sub_zh": "威海 · 1984 年 · 教育部直属 985·211·双一流 · 非学历 · 每周 20 学时 · 秋季 6 月 30 日截止 · 一学期 7,000 元",
    "sub_en": "Weihai · founded 1984 · MOE-affiliated 985, 211 and Double First-Class · non-degree · 20 class hours a week · autumn closes 30 June · 7,000 RMB a semester",
    "desc_zh": "山东大学（威海）2027 年汉语进修项目：春季学期（2027 年 2 月~7 月）申请 2026 年 12 月 31 日截止，秋季学期（2027 年 9 月~2028 年 1 月）申请 2027 年 6 月 30 日截止。一学期或一学年，每周 20 学时必修加选修课，开学时水平考试分班。学费一学期 7,000 元、一年 14,000 元，注册费 400 元，宿舍 2 人间 33 元/天。",
    "desc_en": "Shandong University (Weihai)'s 2027 Chinese Language Programme: the spring semester (February–July 2027) closes 31 December 2026 and the autumn semester (September 2027 – January 2028) closes 30 June 2027. One semester or one year, 20 compulsory class hours a week plus electives, with a level test at the start of the semester. Tuition 7,000 RMB a semester or 14,000 RMB a year, registration fee 400 RMB, dormitory 33 RMB a day in a double room.",
    "lead_zh": "**山东大学（威海）2027 年汉语进修项目**（非学历）面向国际学生招生。**山东大学**是教育部直属综合大学，国家「985 工程」「211 工程」「双一流」建设高校，设**济南·威海·青岛**三个校区；**威海校区**于 **1984 年**建校，在校生 1.5 万余人。**春季学期（2027 年 2 月~7 月）**申请截止 **2026 年 12 月 31 日**，**秋季学期（2027 年 9 月~2028 年 1 月）**申请截止 **2027 年 6 月 30 日**。课程为**一学期或一学年**，**每周 20 学时必修课**加选修课（传统中国画、书法等），开学时通过中文水平考试分班，结业发证书。**资格**：高中毕业以上学历、非中国国籍、持有效外国护照、身心健康、无犯罪记录。**费用**：**学费一学期 7,000 元、一年 14,000 元**，注册费 400 元（不退），宿舍 2 人间 33 元/天·床位，保险 400~600 元/学期。本项目为自费课程，**没有学校奖学金**。",
    "lead_en": "**Shandong University (Weihai)'s 2027 Chinese Language Programme** (non-degree) is open to international students. **Shandong University** is a comprehensive university directly under the Ministry of Education and a national Project 985, Project 211 and Double First-Class university with three campuses — **Jinan, Weihai and Qingdao**; the **Weihai campus** was founded in **1984** and has 15,000+ students. The **spring semester (February–July 2027)** closes on **31 December 2026** and the **autumn semester (September 2027 – January 2028)** closes on **30 June 2027**. The course runs **one semester or one year**, with **20 compulsory class hours a week** plus electives (traditional Chinese painting, calligraphy and more); a Chinese level test at the start of the semester decides the class, and a certificate is issued on completion. **Eligibility**: senior high school graduate or above, non-Chinese nationality, a valid foreign passport, physically and mentally healthy, no criminal record. **Costs**: **tuition 7,000 RMB a semester or 14,000 RMB a year**, registration fee 400 RMB (non-refundable), dormitory 33 RMB a day per bed in a double room, insurance 400–600 RMB a semester. This is a self-funded programme with **no university scholarship**.",
    "tags_zh": [
        "春季：2027 年 2 月~7 月 · 申请截止 2026-12-31 / 秋季：2027 年 9 月~2028 年 1 月 · 申请截止 2027-06-30",
        "非学历 · 一学期或一学年 · 每周 20 学时必修 + 选修 · 开学水平考试分班 · 高中毕业以上 · 非中国国籍",
        "材料：证明照 · 护照信息页 · 高中毕业以上毕业证（校印）· 成绩单 · 个人简历 · 《外国人体格检查记录》· 无犯罪记录证明 · 经济担保（存款 3 万元以上）",
        "学费 一学期 7,000 元 · 一年 14,000 元 · 注册费 400 元（不退）· 宿舍 2 人间 33 元/天/床位 · 保险 400~600 元/学期 · 无学校奖学金",
    ],
    "tags_en": [
        "Spring: February–July 2027 · applications close 31 December 2026 / Autumn: September 2027 – January 2028 · applications close 30 June 2027",
        "Non-degree · one semester or one year · 20 compulsory class hours a week + electives · level test at semester start · senior high school graduate or above · non-Chinese nationality",
        "Documents: photo · passport information page · senior high school diploma or above (school seal) · transcripts · personal CV · Foreigner Physical Examination Record · non-criminal record · financial guarantee (deposit of 30,000 RMB or more)",
        "Tuition 7,000 RMB a semester · 14,000 RMB a year · registration fee 400 RMB (non-refundable) · dormitory double room 33 RMB a day per bed · insurance 400–600 RMB a semester · no university scholarship",
    ],
    "facts_zh": [
        ["学校", "**山东大学（威海）** · 山东省威海市文化西路 180 号 · 威海校区 1984 年建校 · 山东大学是教育部直属综合大学 · 国家「985 工程」·「211 工程」·「双一流」建设高校 · 一校三地（济南·威海·青岛）· 全校在校生 7 万余人 · 威海校区在校生 1.5 万余人 · 与 24 个国家 130 余所大学·研究机构合作 · 国际学生事务由威海校区国际合作与交流处负责"],
        ["项目", "**汉语进修项目（非学历）** · 一学期或一学年（两学期）· 每周 20 学时必修 + 选修课 · 开学时中文水平测试分班 · 结业颁发证书"],
        ["申请时间", "**春季学期 2027 年 2 月~7 月 · 申请截止 2026-12-31** · **秋季学期 2027 年 9 月~2028 年 1 月 · 申请截止 2027-06-30** · 建议比截止日期提前 2 周以上申请"],
        ["申请资格", "**高中毕业以上学历** · 非中国国籍 · 持有效外国护照 · 身心健康 · 无犯罪记录 · 对中国友好 · 遵守中国法律与学校规定 · 符合教育部教外函〔2020〕12 号规定 · 年龄标准未另列"],
        ["语言", "本简章未设 HSK 成绩要求 · 开学时中文水平测试决定班级"],
        ["申请材料", "10 项 — ① 电子版证件照（200KB 以下，295×413 像素以上，JPG·PNG）② 护照信息页（有效期至入学日 6 个月以上）③ 高中毕业以上毕业证书或预毕业证明（学校盖章）④ 高中毕业以上历年成绩单（学校盖章）⑤ 个人简历（学校表格，中·英·韩文）⑥ 《外国人体格检查记录》（6 个月有效）⑦ 无犯罪记录证明（通常 6 个月有效）⑧ 经济担保（担保人身份证 + 存款 3 万元以上证明）⑨ 中国其他高校在读生：所属学校国际学生办公室推荐信 ⑩ 未满 18 周岁：监护人保证书·委托公证·监护人身份证·出生与亲属证明 · 须用扫描仪彩色扫描（不收手机拍照件·复印件·手写材料）"],
        ["费用", "**学费 一学期 7,000 元 · 一年 14,000 元** · **注册费 400 元**（未缴则申请无效，不退）· **宿舍 2 人间 33 元/天/床位** · **保险 400·500·600 元/学期 · 800·1,000·1,200 元/年**（不参保不能注册）· 教材等以学校通知为准 · **自费课程，无学校奖学金**"],
        ["签证", "6 个月以内课程 X2 签证 · 超过 6 个月 X1 签证（入境 30 日内办理居留许可）"],
    ],
    "facts_en": [
        ["University", "**Shandong University (Weihai)** · 180 Wenhua West Road, Weihai, Shandong · Weihai campus founded 1984 · Shandong University is a comprehensive university directly under the Ministry of Education · Project 985 · Project 211 · Double First-Class · one university, three campuses (Jinan, Weihai, Qingdao) · 70,000+ students university-wide · 15,000+ at Weihai · links with 130+ universities and research institutes in 24 countries · international student affairs handled by the Weihai campus Office of International Cooperation and Exchange"],
        ["Programme", "**Chinese Language Programme (non-degree)** · one semester or one year (two semesters) · 20 compulsory class hours a week + electives · Chinese level test at the start of the semester · certificate on completion"],
        ["Timeline", "**Spring semester February–July 2027 · applications close 31 December 2026** · **Autumn semester September 2027 – January 2028 · applications close 30 June 2027** · apply at least two weeks before the deadline"],
        ["Eligibility", "**senior high school graduate or above** · non-Chinese nationality · valid foreign passport · physically and mentally healthy · no criminal record · friendly to China · follows Chinese law and university rules · meets MOE external-exchange document [2020] No. 12 · no separate age limit stated"],
        ["Language", "No HSK score requirement in the guide · class decided by the Chinese level test at the start of the semester"],
        ["Documents", "10 items — 1) electronic photo (under 200KB, 295×413 pixels or more, JPG/PNG) 2) passport information page (valid at least 6 months beyond the entry date) 3) senior high school diploma or above, or pre-graduation certificate (school seal) 4) transcripts for all years of senior high school or above (school seal) 5) personal CV (university form, Chinese/English/Korean) 6) Foreigner Physical Examination Record (valid 6 months) 7) non-criminal record (usually valid 6 months) 8) financial guarantee (sponsor's ID + deposit of 30,000 RMB or more) 9) students at another Chinese university: recommendation letter from its international student office 10) under 18: guardian guarantee, notarised authorisation, guardian's ID, birth and kinship proof · colour scans made with a scanner only (no phone photos, copies or handwritten papers)"],
        ["Costs", "**Tuition 7,000 RMB a semester · 14,000 RMB a year** · **registration fee 400 RMB** (application void if unpaid, non-refundable) · **dormitory double room 33 RMB a day per bed** · **insurance 400, 500 or 600 RMB a semester · 800, 1,000 or 1,200 RMB a year** (registration without insurance is not possible) · textbooks etc. per the university's notice · **self-funded programme, no university scholarship**"],
        ["Visa", "Courses of 6 months or less: X2 visa · more than 6 months: X1 visa (apply for the residence permit within 30 days of arrival)"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "秋季 2027 年 9 月~2028 年 1 月 · 申请截止 2027-06-30 / 春季 2027 年 2 月~7 月 · 申请截止 2026-12-31", "body": [
            _p("汉语进修项目是**一学期或一学年（两学期）**的**非学历**课程。**春季学期**为 2027 年 2 月至 7 月，申请截止 **2026 年 12 月 31 日**；**秋季学期**为 2027 年 9 月至 2028 年 1 月，申请截止 **2027 年 6 月 30 日**。系统关闭后无法再提交材料，学校建议比截止日期**提前 2 周以上**申请。申请在山东大学（威海）国际学生在线申请系统完成，不接受邮寄材料。"),
            _t(["项目", "2027 年标准"], [
                ["招生类别", "汉语进修项目 — 非学历"],
                ["春季学期", "2027 年 2 月 ~ 7 月 · 申请截止 2026 年 12 月 31 日"],
                ["秋季学期", "2027 年 9 月 ~ 2028 年 1 月 · 申请截止 2027 年 6 月 30 日"],
                ["课程期间", "一学期或一学年（两学期）"],
                ["课程", "每周 20 学时必修 + 选修课"],
                ["分班", "开学时中文水平测试"],
                ["学费", "一学期 7,000 元 · 一年 14,000 元"],
                ["注册费", "400 元（不退）"],
                ["宿舍", "2 人间 33 元/天/床位"],
                ["位置", "山东省威海市文化西路 180 号"],
            ]),
            _n("以上日期为北京时间。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "高中毕业以上 · 非中国国籍 · 无犯罪记录", "body": [
            _p("申请人须具有**高中毕业以上学历**，并提交盖有学校印章的毕业证书或预毕业证明及历年成绩单。须为**非中国国籍**，持有效外国护照，身心健康，无犯罪记录，对中国友好，能够遵守中国法律和学校规定，符合教育部教外函〔2020〕12 号规定。本简章**未另列年龄标准**。"),
            _t(["项目", "标准"], [
                ["国籍", "非中国国籍 · 有效外国护照"],
                ["学历", "高中毕业以上（毕业证书或预毕业证明）"],
                ["健康", "身心健康"],
                ["品行", "对中国友好，无犯罪记录"],
                ["规定", "符合教育部教外函〔2020〕12 号规定"],
                ["年龄", "简章未另列标准"],
            ]),
            _p("**HSK 成绩不是申请条件**，开学时通过中文水平测试决定班级。"),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "每周 20 学时必修 + 选修课 — 传统中国画·书法等 · 开学水平测试分班", "body": [
            _p("课程以**每周 20 学时必修课**为主，另加**选修课**，侧重听·说·读·写全面训练。选修课包括**传统中国画、书法**等语言·文化课程，也安排学习中国文化与风俗的内容。开学时参加中文水平测试，按成绩进入适合的班级；课程结束后颁发**结业证书**。"),
            _t(["项目", "内容"], [
                ["必修课", "每周 20 学时"],
                ["选修课", "传统中国画 · 书法等语言·文化课程"],
                ["分班", "开学时中文水平测试结果分班"],
                ["学习目标", "听·说·读·写提高 · 了解中国文化与风俗"],
                ["结业", "课程结束后颁发结业证书"],
            ]),
            _n("分班与选修课以开学时的测试及学校课表为准。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "护照 · 毕业证与成绩单 · 个人简历 · 体格检查记录 · 无犯罪记录 · 经济担保", "body": [
            _p("提交电子版证件照、护照信息页、高中毕业以上毕业证书（或预毕业证明）、历年成绩单、个人简历、《外国人体格检查记录》、无犯罪记录证明和经济担保材料。毕业证书与成绩单须盖学校印章；个人简历使用学校提供的中文·英文或中文·韩文表格。《外国人体格检查记录》结果 **6 个月**有效，无犯罪记录证明通常 **6 个月**有效；经济担保须提供担保人身份证与**存款 3 万元以上**的证明。在中国其他大学就读的学生另交所属学校推荐信；未满 18 周岁者另交监护人保证书、委托公证、监护人身份证及出生·亲属证明。材料须用**扫描仪彩色扫描**，不收手机拍照件、复印件或手写材料。"),
            _t(["序号", "申请材料"], [
                ["1", "电子版证件照 — 200KB 以下，295×413 像素以上（JPG·PNG）"],
                ["2", "护照信息页 — 有效期至入学日 6 个月以上"],
                ["3", "高中毕业以上毕业证书或预毕业证明 — 学校盖章"],
                ["4", "高中毕业以上历年成绩单 — 学校盖章"],
                ["5", "个人简历 — 学校表格（中·英·韩）"],
                ["6", "《外国人体格检查记录》 — 结果 6 个月有效"],
                ["7", "无犯罪记录证明 — 通常 6 个月有效"],
                ["8", "经济担保 — 担保人身份证 + 存款 3 万元以上证明"],
                ["9", "中国其他大学在读生 — 所属学校国际学生办公室推荐信"],
                ["10", "未满 18 周岁 — 监护人保证书·委托公证·监护人身份证·出生及亲属证明"],
            ]),
            _n("不接受邮寄材料，全部在在线申请系统提交。"),
        ]},
        {"id": "cost", "label": "COST", "h": "学费 一学期 7,000 元 · 注册费 400 元（不退）· 宿舍 2 人间 33 元/天", "body": [
            _p("学费**一学期 7,000 元、一年 14,000 元**。**注册费 400 元**，不缴则申请无效，缴纳后**不予退还**。保险分 1 学期 400·500·600 元与 1 年 800·1,000·1,200 元三档，未参加保险不能注册。宿舍为 2 人间，**33 元/天·床位**，在线申请时选择是否住宿，床位有限按申请顺序分配。本项目为**自费课程，学校不设奖学金**。"),
            _t(["项目", "金额（人民币）"], [
                ["注册费", "400 — 不缴则申请无效，不退"],
                ["学费", "7,000 / 学期 · 14,000 / 年"],
                ["保险费", "400 · 500 · 600 / 学期 · 800 · 1,000 · 1,200 / 年"],
                ["宿舍", "33 / 天 / 床位（2 人间）"],
                ["奖学金", "无学校奖学金 — 自费课程"],
            ]),
            _n("费用以山东大学（威海）2027 年招生简章为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 预录取 → 缴纳注册费·学费·保险费 → 录取通知书与签证表 → 注册", "body": [
            _p("在山东大学（威海）国际学生在线申请系统在线申请，材料须用扫描仪彩色扫描上传，不收手机拍照件、复印件或手写材料。预录取结果在申请系统中通知；收到预录取后，以银行汇款缴纳**注册费、学费、保险费**，并将汇款凭证上传系统，注册时领取收据。录取后发放**电子录取通知书**和《短期留学人员信息表》（**DQ**）或《外国留学人员来华确认表》（**JW202**），凭此到中国使领馆申请学习签证。**6 个月以内**课程为 **X2** 签证，**超过 6 个月**为 **X1** 签证，入境 30 日内须办理居留许可。"),
            _t(["阶段", "申请流程"], [
                ["1. 在线申请", "国际学生在线申请系统 — 扫描上传材料，不收手机拍照件·复印件·手写材料"],
                ["2. 预录取", "在申请系统中通知结果"],
                ["3. 缴费", "银行汇款注册费·学费·保险费，上传汇款凭证，注册时领取收据"],
                ["4. 录取与签证", "电子录取通知书 + DQ 表或 JW202 表 → 申请 X2 / X1 签证"],
                ["5. 注册", "按录取通知书日程到校注册"],
            ]),
            _n("以上日期为北京时间。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1984 年威海校区建校 · 教育部直属 985·211·双一流 · 一校三地", "body": [
            _t(["项目", "山东大学（威海）"], [
                ["位置", "山东省威海市文化西路 180 号"],
                ["建校", "1984 年威海校区建校"],
                ["地位", "教育部直属 · 国家「985 工程」·「211 工程」·「双一流」建设高校（山东大学）"],
                ["体制", "一校三地 — 济南 · 威海 · 青岛"],
                ["规模", "全校在校生 7 万余人 · 威海校区在校生 1.5 万余人"],
                ["交流", "与 24 个国家 130 余所大学·研究机构合作"],
                ["国际学生事务", "山东大学（威海）国际合作与交流处"],
            ]),
            _p("山东大学是教育部直属的综合大学，在济南、威海、青岛三地办学（一校三地）。威海校区 1984 年建校，在校生 1.5 万余人，与 24 个国家 130 余所大学和研究机构建立了合作关系。山东大学是国家「985 工程」「211 工程」「双一流」建设高校；国际学生事务由威海校区国际合作与交流处负责。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Autumn September 2027 – January 2028 · closes 30 June 2027 / Spring February–July 2027 · closes 31 December 2026", "body": [
            _p("The Chinese Language Programme is a **non-degree** course of **one semester or one year (two semesters)**. The **spring semester** runs from February to July 2027 and closes on **31 December 2026**; the **autumn semester** runs from September 2027 to January 2028 and closes on **30 June 2027**. Once the system closes no documents can be submitted, so the university advises applying **at least two weeks before** the deadline. Apply in Shandong University (Weihai)'s international student online application system; postal documents are not accepted."),
            _t(["Item", "2027 standard"], [
                ["Category", "Chinese Language Programme — non-degree"],
                ["Spring semester", "February–July 2027 · applications close 31 December 2026"],
                ["Autumn semester", "September 2027 – January 2028 · applications close 30 June 2027"],
                ["Duration", "One semester or one year (two semesters)"],
                ["Classes", "20 compulsory class hours a week + electives"],
                ["Placement", "Chinese level test at the start of the semester"],
                ["Tuition", "7,000 RMB a semester · 14,000 RMB a year"],
                ["Registration fee", "400 RMB (non-refundable)"],
                ["Dormitory", "Double room 33 RMB a day per bed"],
                ["Location", "180 Wenhua West Road, Weihai, Shandong"],
            ]),
            _n("All dates are Beijing time."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Senior high school graduate or above · non-Chinese nationality · no criminal record", "body": [
            _p("Applicants must have a **senior high school education or above** and submit a sealed diploma or pre-graduation certificate and transcripts for all years. They must be **non-Chinese nationals** with a valid foreign passport, physically and mentally healthy, with no criminal record, friendly to China, able to follow Chinese law and university rules, and meeting MOE external-exchange document [2020] No. 12. The guide sets **no separate age limit**."),
            _t(["Item", "Standard"], [
                ["Nationality", "Non-Chinese nationality · valid foreign passport"],
                ["Education", "Senior high school graduate or above (diploma or pre-graduation certificate)"],
                ["Health", "Physically and mentally healthy"],
                ["Conduct", "Friendly to China, no criminal record"],
                ["Regulation", "MOE external-exchange document [2020] No. 12"],
                ["Age", "No separate standard in the guide"],
            ]),
            _p("**An HSK score is not an admission requirement**; the Chinese level test at the start of the semester decides the class."),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "20 compulsory class hours a week + electives — traditional Chinese painting, calligraphy and more · level test at semester start", "body": [
            _p("The course centres on **20 compulsory class hours a week** plus **electives**, with balanced training in listening, speaking, reading and writing. Electives include language and culture courses such as **traditional Chinese painting and calligraphy**, alongside learning about Chinese culture and customs. A Chinese level test at the start of the semester places students in the right class; a **certificate** is issued at the end of the course."),
            _t(["Item", "Details"], [
                ["Compulsory", "20 class hours a week"],
                ["Electives", "Traditional Chinese painting · calligraphy and other language and culture courses"],
                ["Placement", "Class decided by the Chinese level test at the start of the semester"],
                ["Goals", "Improve listening, speaking, reading and writing · understand Chinese culture and customs"],
                ["Completion", "Certificate issued at the end of the course"],
            ]),
            _n("Placement and electives follow the test at the start of the semester and the university timetable."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Passport · diploma and transcripts · personal CV · medical record · non-criminal record · financial guarantee", "body": [
            _p("Submit an electronic photo, passport information page, senior high school diploma or above (or pre-graduation certificate), transcripts for all years, personal CV, Foreigner Physical Examination Record, non-criminal record and financial guarantee. The diploma and transcripts need the school seal; the CV uses the university's Chinese–English or Chinese–Korean form. The Foreigner Physical Examination Record is valid for **6 months**, the non-criminal record usually for **6 months**; the financial guarantee needs the sponsor's ID and proof of a **deposit of 30,000 RMB or more**. Students at another Chinese university add a recommendation letter from that university; applicants under 18 add a guardian guarantee, notarised authorisation, the guardian's ID and birth/kinship proof. Documents must be **colour scans made with a scanner**; phone photos, copies and handwritten papers are not accepted."),
            _t(["No.", "Documents"], [
                ["1", "Electronic photo — under 200KB, 295×413 pixels or more (JPG/PNG)"],
                ["2", "Passport information page — valid at least 6 months beyond the entry date"],
                ["3", "Senior high school diploma or above, or pre-graduation certificate — school seal"],
                ["4", "Transcripts for all years of senior high school or above — school seal"],
                ["5", "Personal CV — university form (Chinese/English/Korean)"],
                ["6", "Foreigner Physical Examination Record — valid 6 months"],
                ["7", "Non-criminal record — usually valid 6 months"],
                ["8", "Financial guarantee — sponsor's ID + proof of deposit of 30,000 RMB or more"],
                ["9", "Students at another Chinese university — recommendation letter from its international student office"],
                ["10", "Under 18 — guardian guarantee, notarised authorisation, guardian's ID, birth and kinship proof"],
            ]),
            _n("Postal documents are not accepted; everything is submitted in the online application system."),
        ]},
        {"id": "cost", "label": "COST", "h": "Tuition 7,000 RMB a semester · registration fee 400 RMB (non-refundable) · dormitory double room 33 RMB a day", "body": [
            _p("Tuition is **7,000 RMB a semester, 14,000 RMB a year**. The **400 RMB** registration fee is non-refundable and the application is void if it is not paid. Insurance comes in three tiers — 400, 500 or 600 RMB a semester and 800, 1,000 or 1,200 RMB a year — and registration is not possible without insurance. The dormitory is a double room at **33 RMB a day per bed**; choose whether you need housing in the online application, as beds are limited and assigned in order of application. This is a **self-funded programme with no university scholarship**."),
            _t(["Item", "Amount (RMB)"], [
                ["Registration fee", "400 — application void if unpaid, non-refundable"],
                ["Tuition", "7,000 a semester · 14,000 a year"],
                ["Insurance", "400 · 500 · 600 a semester · 800 · 1,000 · 1,200 a year"],
                ["Dormitory", "33 a day per bed (double room)"],
                ["Scholarship", "No university scholarship — self-funded programme"],
            ]),
            _n("Fees follow Shandong University (Weihai)'s 2027 admissions guide."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online → pre-admission → pay registration fee, tuition and insurance → admission notice and visa form → registration", "body": [
            _p("Apply in Shandong University (Weihai)'s international student online application system and upload colour scans made with a scanner; phone photos, copies and handwritten papers are not accepted. The pre-admission result is announced in the system; once pre-admitted, remit the **registration fee, tuition and insurance** by bank transfer and upload the transfer receipt — the receipt is collected at registration. On admission you receive the **electronic admission notice** and the Short-Term International Student Information Form (**DQ**) or the Foreign Study Visa Confirmation Form (**JW202**), which you use to apply for the student visa at a Chinese embassy or consulate. Courses of **6 months or less** take an **X2** visa and **more than 6 months** an **X1** visa, with the residence permit applied for within 30 days of arrival."),
            _t(["Stage", "Application steps"], [
                ["1. Apply online", "International student online application system — upload scanner colour scans; no phone photos, copies or handwritten papers"],
                ["2. Pre-admission", "Result announced in the application system"],
                ["3. Payment", "Bank transfer for the registration fee, tuition and insurance; upload the receipt; collect the receipt at registration"],
                ["4. Admission and visa", "Electronic admission notice + DQ or JW202 form → X2 / X1 visa"],
                ["5. Registration", "Register at the university on the date in the admission notice"],
            ]),
            _n("All dates are Beijing time."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Weihai campus founded 1984 · MOE-affiliated 985, 211 and Double First-Class · one university, three campuses", "body": [
            _t(["Item", "Shandong University (Weihai)"], [
                ["Location", "180 Wenhua West Road, Weihai, Shandong"],
                ["History", "Weihai campus founded 1984"],
                ["Status", "Directly under the Ministry of Education · Project 985 · Project 211 · Double First-Class (Shandong University)"],
                ["Structure", "One university, three campuses — Jinan · Weihai · Qingdao"],
                ["Scale", "70,000+ students university-wide · 15,000+ at Weihai"],
                ["Partnerships", "130+ universities and research institutes in 24 countries"],
                ["International student affairs", "Shandong University (Weihai) Office of International Cooperation and Exchange"],
            ]),
            _p("Shandong University is a comprehensive university directly under the Ministry of Education, operating on three campuses in Jinan, Weihai and Qingdao. The Weihai campus was founded in 1984 and has 15,000+ students and partnerships with 130+ universities and research institutes in 24 countries. Shandong University is a Project 985, Project 211 and Double First-Class university; international student affairs are handled by the Weihai campus Office of International Cooperation and Exchange."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/242", "label_zh": "다음 카페 요강 글 (V6Iw/242)", "label_en": "Cafe post (V6Iw/242)", "kind": "cafe"},
    ],
}


PAGES = [HNU, SDUW]
