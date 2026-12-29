# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-29 23:30 야간 동기화분 (어학연수 1편)

- 广西大学 2027 秋季 汉语进修项目 — 카페 V6Iw/240 (12-29 밤 공개 발행)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


GXU = {
    "slug": "gxu-language-2027",
    "cat": "course",
    "order": 48,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/240",
    "checked": "2026. 12. 29",
    "title_zh": "广西大学 2027 秋季汉语进修 — 7 月 1 日截止，一年 10,500 元，每周 22 学时，不要求 HSK",
    "title_en": "Guangxi University 2027 Autumn Chinese Language Programme — closes 1 July, 10,500 RMB a year, 22 class hours a week, no HSK required",
    "crumb_zh": "广西大学 汉语进修（2027 秋季）",
    "crumb_en": "Guangxi University — Chinese Language Programme (Autumn 2027)",
    "eyebrow_zh": "广西壮族自治区南宁市（「中国绿城」） · 1928 年创建 · 广西唯一的国家「211 工程」建设大学 · 国家「双一流」建设大学 · 教育部与广西壮族自治区「部区合建」大学 · 留学生管理与服务中心 / 非学历 · 汉语进修项目 · 一学年两学期 · 每学期 18 周 · 每周 22 学时（必修 18 + 选修 2~4） / 2027 秋季：9 月 8 日 ~ 2028 年 1 月中旬 · 申请截止 2027-07-01 / 18~30 周岁 · 非中国国籍 · 无犯罪记录 · 身心健康 · 不设 HSK 要求（到校后分级考试，初级 A·中级 B·高级 C 班） / 学费 一年 10,500 · 一学期 5,250 元 · 报名费 200 元 · 保险费 800 元/学年 · 宿舍 单人间 8,000·双人间 4,000·四人间 1,550 元/年 · 到校后缴纳",
    "eyebrow_en": "NANNING, GUANGXI ZHUANG AUTONOMOUS REGION ('CHINA'S GREEN CITY') · FOUNDED 1928 · GUANGXI'S ONLY PROJECT 211 UNIVERSITY · DOUBLE FIRST-CLASS · CO-BUILT BY THE MINISTRY OF EDUCATION AND THE GUANGXI REGION · INTERNATIONAL STUDENTS MANAGEMENT AND SERVICE CENTRE / NON-DEGREE · CHINESE LANGUAGE PROGRAMME · TWO SEMESTERS A YEAR · 18 WEEKS A SEMESTER · 22 CLASS HOURS A WEEK (18 COMPULSORY + 2–4 ELECTIVE) / AUTUMN 2027: 8 SEPTEMBER – MID-JANUARY 2028 · APPLICATION CLOSES 1 JULY 2027 / AGED 18–30 · NON-CHINESE NATIONALITY · NO CRIMINAL RECORD · PHYSICALLY AND MENTALLY HEALTHY · NO HSK REQUIREMENT (PLACEMENT TEST ON ARRIVAL: BEGINNER A, INTERMEDIATE B, ADVANCED C) / TUITION 10,500 RMB A YEAR · 5,250 RMB A SEMESTER · APPLICATION FEE 200 RMB · INSURANCE 800 RMB A YEAR · DORMITORY SINGLE 8,000, DOUBLE 4,000, QUAD 1,550 RMB A YEAR · PAID AFTER ARRIVAL",
    "h1_zh": "广西大学 2027 年秋季学期汉语进修项目",
    "h1_en": "Guangxi University: 2027 Autumn Chinese Language Programme",
    "sub_zh": "南宁 · 1928 年 · 211·双一流 · 非学历 · 18 周·每周 22 学时 · 初级 A·中级 B·高级 C · 7 月 1 日截止 · 18~30 周岁 · HSK 无要求 · 学费 10,500 元/年",
    "sub_en": "Nanning · founded 1928 · 211 and Double First-Class · non-degree · 18 weeks, 22 class hours a week · Beginner A, Intermediate B, Advanced C · closes 1 July · aged 18–30 · no HSK required · tuition 10,500 RMB a year",
    "desc_zh": "广西大学 2027 年秋季学期汉语进修项目：申请 2027 年 7 月 1 日截止，9 月 8 日开学至次年 1 月中旬，18 周、每周 22 学时。18~30 周岁、非中国国籍，不设 HSK 要求，到校后考试分初级 A、中级 B、高级 C 班。学费一年 10,500 元（一学期 5,250 元），报名费 200 元，宿舍 1,550 元/年起。",
    "desc_en": "Guangxi University's 2027 autumn Chinese Language Programme: applications close 1 July 2027, classes run from 8 September to mid-January, 18 weeks at 22 class hours a week. Open to non-Chinese nationals aged 18–30 with no HSK requirement; a placement test sorts students into Beginner A, Intermediate B and Advanced C. Tuition 10,500 RMB a year (5,250 a semester), application fee 200 RMB, dormitory from 1,550 RMB a year.",
    "lead_zh": "**广西大学（Guangxi University）2027 年秋季学期汉语进修项目**面向国际学生招生。学校**1928 年**创建于**广西壮族自治区南宁市**，是广西唯一的国家「211 工程」建设大学、国家「双一流」建设大学，由教育部与广西壮族自治区人民政府「部区合建」。**2027 年秋季学期**的申请截止日期为**2027 年 7 月 1 日**，课程从**2027 年 9 月 8 日**进行到**2028 年 1 月中旬**，**一学期 18 周、每周 22 学时**（必修 18 学时 + 选修 2~4 学时）。**入学前不要求 HSK 成绩**，到校后通过简单考试分入**初级 A 班（HSK 1~2）、中级 B 班（HSK 3~5）、高级 C 班（HSK 6~7）**。**资格**：非中国国籍，**18~30 周岁**，无犯罪记录，身心健康；计划在广西大学继续攻读学位（本科·研究生）的申请者优先。**费用**：**学费一年 10,500 元（一学期 5,250 元）**，报名费 200 元，保险费 800 元/学年；宿舍单人间 8,000 元、双人间 4,000 元、四人间 1,550 元/年 — **报名费、学费、宿舍费、保险费均到校后缴纳**。",
    "lead_en": "**Guangxi University's 2027 autumn Chinese Language Programme** is open to international students. Founded in **1928** in **Nanning, Guangxi Zhuang Autonomous Region**, the university is Guangxi's only Project 211 university and a Double First-Class university, co-built by the Ministry of Education and the Guangxi regional government. The **autumn 2027** application deadline is **1 July 2027**; classes run from **8 September 2027 to mid-January 2028**, **18 weeks a semester at 22 class hours a week** (18 compulsory + 2–4 elective). **No HSK score is required before entry**; a simple test on arrival places students in **Beginner A (HSK 1–2), Intermediate B (HSK 3–5) or Advanced C (HSK 6–7)**. **Eligibility**: non-Chinese nationality, **aged 18–30**, no criminal record, physically and mentally healthy; those planning to continue to a degree (bachelor's or graduate) at Guangxi University are given priority. **Costs**: **tuition 10,500 RMB a year (5,250 RMB a semester)**, application fee 200 RMB, insurance 800 RMB a school year; dormitory single room 8,000, double room 4,000, four-person room 1,550 RMB a year. **The application fee, tuition, dormitory fee and insurance are all paid after arrival.**",
    "tags_zh": [
        "2027 秋季学期 9 月 8 日 ~ 2028 年 1 月中旬 · 18 周·每周 22 学时 · 申请截止 2027-07-01 · 非学历汉语进修",
        "18~30 周岁 · 非中国国籍 · 无犯罪记录 · 身心健康 · HSK 无要求 · 到校后分级考试 初级 A（HSK 1~2）·中级 B（HSK 3~5）·高级 C（HSK 6~7）",
        "材料：护照复印件 · 体格健康证明（学校指定格式）· 无犯罪记录证明 · 学习·转学证明（曾在华学习或现就读于中国其他学校者）",
        "学费 一年 10,500 元（一学期 5,250 元）· 报名费 200 元 · 保险费 800 元/学年 · 宿舍 单人间 8,000·双人间 4,000·四人间 1,550 元/年 · 到校后缴纳",
    ],
    "tags_en": [
        "Autumn 2027: 8 September – mid-January 2028 · 18 weeks, 22 class hours a week · application closes 1 July 2027 · non-degree Chinese language programme",
        "Aged 18–30 · non-Chinese nationality · no criminal record · physically and mentally healthy · no HSK requirement · placement test on arrival: Beginner A (HSK 1–2), Intermediate B (HSK 3–5), Advanced C (HSK 6–7)",
        "Documents: passport copy · health certificate (university form) · non-criminal record · study or transfer certificate (for those who studied in China or currently attend another Chinese school)",
        "Tuition 10,500 RMB a year (5,250 a semester) · application fee 200 RMB · insurance 800 RMB a school year · dormitory single 8,000, double 4,000, quad 1,550 RMB a year · paid after arrival",
    ],
    "facts_zh": [
        ["学校", "**广西大学（Guangxi University）** · 广西壮族自治区南宁市（「中国绿城」）· **1928 年创建** · 广西唯一的国家「211 工程」建设大学 · 国家「双一流」建设大学 · 教育部与广西壮族自治区人民政府「部区合建」大学 · 留学生管理与服务中心负责国际学生事务"],
        ["项目", "**汉语进修项目（非学历）** · 一学年分春季学期（3 月初~7 月中旬）与秋季学期（9 月 8 日~次年 1 月中旬）· 每学期 18 周 · 每周 22 学时（必修 18 + 选修 2~4）"],
        ["申请时间", "**2027 秋季学期申请截止 2027-07-01** · 课程 **2027-09-08 ~ 2028 年 1 月中旬** · 名额有限，建议尽早申请 · 报到日期以录取通知书为准"],
        ["申请资格", "**非中国国籍** · 尊重并遵守中国法律法规 · 无犯罪记录 · 身心健康 · **18~30 周岁** · 计划在广西大学攻读学位（本科·研究生）者优先"],
        ["语言", "**不设 HSK 成绩要求** · 到校后参加简单考试分班 — 初级 A 班（HSK 1~2）· 中级 B 班（HSK 3~5）· 高级 C 班（HSK 6~7）"],
        ["申请材料", "**护照复印件 · 体格健康证明（学校指定格式）· 无犯罪记录证明 扫描件** · 曾在华学习或现就读于中国其他学校者另交学习·转学证明 · 在广西大学国际学生管理平台在线填写申请表并上传"],
        ["费用", "**学费 10,500 元/年 · 一学期 5,250 元** · **报名费 200 元** · **保险费 800 元/学年** · **宿舍 单人间 8,000·双人间 4,000·四人间 1,550 元/年** · 报名费·学费·宿舍费·保险费均到校后缴纳"],
        ["课程", "必修 18 学时 — 初级 A 班：精读 10·会话 4·听力 4 / 中级 B 班·高级 C 班：精读 8·会话 4·阅读 4·写作 2 · 选修 2~4 学时 — 初级 A：汉字知识·中国故事阅读·中国书法 / 中级 B：中国武术·中国电影赏析·应用写作·HSK 辅导 / 高级 C：当代中国观察·中国好故事·古代汉语"],
        ["注册", "按录取通知书注明的期限注册 · 因故不能按时注册须提交本人签名的书面说明，最晚须在注册期结束之日起 14 日内注册 · 未按期注册且无不可抗力等正当理由者按放弃入学处理"],
    ],
    "facts_en": [
        ["University", "**Guangxi University** · Nanning, Guangxi Zhuang Autonomous Region ('China's Green City') · **founded 1928** · Guangxi's only Project 211 university · Double First-Class · co-built by the Ministry of Education and the Guangxi regional government · international students handled by the International Students Management and Service Centre"],
        ["Programme", "**Chinese Language Programme (non-degree)** · the academic year has a spring semester (early March – mid-July) and an autumn semester (8 September – mid-January) · 18 weeks a semester · 22 class hours a week (18 compulsory + 2–4 elective)"],
        ["Timeline", "**Autumn 2027 applications close 1 July 2027** · classes **8 September 2027 – mid-January 2028** · places are limited, so apply early · registration date per the admission notice"],
        ["Eligibility", "**non-Chinese nationality** · willing to respect and follow Chinese laws and rules · no criminal record · physically and mentally healthy · **aged 18–30** · priority to those planning to continue to a degree (bachelor's or graduate) at Guangxi University"],
        ["Language", "**no HSK score requirement** · a simple test on arrival places students in Beginner A (HSK 1–2), Intermediate B (HSK 3–5) or Advanced C (HSK 6–7)"],
        ["Documents", "**scans of passport copy, health certificate (university form) and non-criminal record** · study or transfer certificate for those who studied in China or currently attend another Chinese school · complete the application form online in Guangxi University's international student platform and upload"],
        ["Costs", "**tuition 10,500 RMB a year · 5,250 RMB a semester** · **application fee 200 RMB** · **insurance 800 RMB a school year** · **dormitory single 8,000, double 4,000, quad 1,550 RMB a year** · application fee, tuition, dormitory fee and insurance are all paid after arrival"],
        ["Curriculum", "18 compulsory hours — Beginner A: intensive reading 10, conversation 4, listening 4 / Intermediate B and Advanced C: intensive reading 8, conversation 4, reading 4, writing 2 · 2–4 elective hours — Beginner A: Chinese characters, reading Chinese stories, Chinese calligraphy / Intermediate B: Chinese martial arts, Chinese film appreciation, applied writing, HSK preparation / Advanced C: observing contemporary China, good Chinese stories, classical Chinese"],
        ["Registration", "register within the period stated in the admission notice · if unable to register on time, submit a written explanation signed by the applicant and register no later than 14 days after the registration period ends · failure to register in time without force majeure or another valid reason is treated as giving up admission"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "2027 秋季：9 月 8 日 ~ 2028 年 1 月中旬 · 18 周 · 申请截止 2027-07-01", "body": [
            _p("广西大学汉语进修项目一学年分**春季学期（3 月初~7 月中旬）**与**秋季学期（9 月 8 日~次年 1 月中旬）**两个学期。**每学期 18 周、每周 22 学时**。学期日程每年略有变动，实际注册日期以录取通知书为准。**2027 年秋季学期**的申请截止日期为 **2027 年 7 月 1 日**，名额有限，建议尽早申请。"),
            _t(["项目", "2027 年秋季学期标准"], [
                ["招生类别", "汉语进修项目 — 非学历"],
                ["授课期间", "2027 年 9 月 8 日 ~ 2028 年 1 月中旬 · 18 周"],
                ["授课时数", "每周 22 学时（必修 18 + 选修 2~4）"],
                ["申请截止", "2027 年 7 月 1 日"],
                ["申请方式", "在学校国际学生在线申请系统填写申请表·上传材料"],
                ["分班", "到校后考试 — 初级 A（HSK 1~2）· 中级 B（HSK 3~5）· 高级 C（HSK 6~7）"],
                ["申请资格", "非中国国籍 · 18~30 周岁 · 无犯罪记录 · 身心健康"],
                ["学费", "一年 10,500 元（一学期 5,250 元）"],
                ["报名费·保险费", "报名费 200 元 · 保险费 800 元/学年"],
                ["宿舍", "单人间 8,000 · 双人间 4,000 · 四人间 1,550 元/年"],
                ["位置", "广西壮族自治区南宁市"],
            ]),
            _n("学期日程每年略有变动，实际注册日期以录取通知书为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "18~30 周岁 · 非中国国籍 · 无犯罪记录 · 不设 HSK 要求", "body": [
            _p("申请人须为**非中国国籍**，愿意尊重并遵守中国法律法规，**无犯罪记录**，身心健康。**年龄为 18~30 周岁**。计划在广西大学继续攻读学历课程（本科·研究生）的申请者优先录取。本简章未设 HSK 分数要求，分班以到校后的考试成绩为准。"),
            _t(["项目", "2027 年秋季学期标准"], [
                ["国籍", "非中国国籍"],
                ["年龄", "18~30 周岁"],
                ["品行", "无犯罪记录，愿意尊重并遵守中国法律法规"],
                ["健康", "身心健康"],
                ["优先", "计划在广西大学继续攻读学历课程（本科·研究生）的申请者"],
                ["语言要求", "简章不设 HSK 分数标准 — 到校后考试分班"],
            ]),
            _p("**HSK 成绩不是申请条件**；到校后参加简单考试，按成绩编入初级 A、中级 B 或高级 C 班。"),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "18 周·每周 22 学时 — 必修 18 + 选修 2~4，初级 A·中级 B·高级 C 三个级别", "body": [
            _p("开学时学校通过简单考试了解学生的汉语水平，分为**初级 A 班（HSK 1~2）、中级 B 班（HSK 3~5）、高级 C 班（HSK 6~7）**。**必修课每周 18 学时**，另开设**每周 2~4 学时**的选修课。"),
            _t(["班级", "主要课程"], [
                ["初级 A 班（HSK 1~2）", "对象：没有汉语基础或只会基本会话的学生 · 必修每周 18 学时：精读 10 · 会话 4 · 听力 4 · 选修每周 2~4 学时：汉字知识 · 中国故事阅读 · 中国书法"],
                ["中级 B 班（HSK 3~5）", "必修每周 18 学时：精读 8 · 会话 4 · 阅读 4 · 写作 2 · 选修每周 2~4 学时：中国武术 · 中国电影赏析 · 应用写作 · HSK 辅导"],
                ["高级 C 班（HSK 6~7）", "必修每周 18 学时：精读 8 · 会话 4 · 阅读 4 · 写作 2 · 选修每周 2~4 学时：当代中国观察 · 中国好故事 · 古代汉语"],
            ]),
            _p("**必修课**每周 18 学时：初级 A 班为精读 10、会话 4、听力 4；中级 B 班与高级 C 班为精读 8、会话 4、阅读 4、写作 2。**选修课**每周 2~4 学时：初级 A 班有汉字知识、中国故事阅读、中国书法；中级 B 班有中国武术、中国电影赏析、应用写作、HSK 辅导；高级 C 班有当代中国观察、中国好故事、古代汉语。"),
            _n("分班与选修课以开学时的考试及学校公布的课表为准。"),
        ]},
        {"id": "cost", "label": "COST", "h": "学费 一年 10,500 元 · 报名费 200 元 · 宿舍 1,550 元/年起 · 到校后缴纳", "body": [
            _t(["项目", "2027 年标准（人民币）"], [
                ["报名费", "200 — 到校后缴纳"],
                ["学费", "10,500 / 年 · 5,250 / 学期"],
                ["宿舍 — 单人间", "8,000 / 年"],
                ["宿舍 — 双人间", "4,000 / 年"],
                ["宿舍 — 四人间", "1,550 / 年"],
                ["保险费", "800 / 学年"],
                ["缴纳时点", "报名费·学费·宿舍费·保险费均到校后缴纳"],
            ]),
            _p("学费一年 10,500 元，读一学期为 5,250 元；报名费 200 元，保险费 800 元/学年。**报名费、学费、宿舍费、保险费都在到校后缴纳**。宿舍房间配床、衣柜、书桌、空调、电扇、独立卫生间、洗手池和阳台；床垫与被褥须自备（校内外超市可购买），也可申请校外住宿。"),
            _n("费用以广西大学 2027 年招生简章为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 学校审核并报主管部门 → 录取通知与签证材料 → 按录取通知书期限注册", "body": [
            _p("在学校国际学生在线申请系统填写申请表，并上传**护照复印件、体格健康证明（学校指定格式）与无犯罪记录证明**的扫描件。曾在中国学习或目前在中国其他学校就读的学生，另需上传学习证明或转学证明扫描件。学校审核材料并报有关主管部门，获批后以电子邮件通知，并寄发录取通知书与签证申请材料；在申请系统中也可下载录取通知书与 JW202 表。"),
            _t(["阶段", "2027 年申请流程"], [
                ["1. 在线申请", "在学校国际学生在线申请系统填写申请表并上传护照·体格健康证明·无犯罪记录证明"],
                ["2. 学校审核", "学校审核材料并报有关主管部门"],
                ["3. 录取通知", "以电子邮件通知，发送录取通知书与签证申请材料（系统中可下载录取通知书与 JW202 表）"],
                ["4. 签证与注册", "凭录取通知书申请 X1 留学签证 → 按录取通知书注明的期限到校注册"],
            ]),
            _p("因故不能按期注册，须提交本人签名的书面说明，最晚须在注册期结束之日起 **14 日内**注册。未在期限内申请或注册、又无不可抗力等正当理由者，按放弃入学处理。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1928 年创建 · 广西唯一的 211·双一流 · 教育部与广西「部区合建」", "body": [
            _t(["项目", "广西大学（GXU）"], [
                ["位置", "广西壮族自治区南宁市 — 「中国绿城」"],
                ["历史", "1928 年创建"],
                ["地位", "广西唯一的国家「211 工程」建设大学 · 国家「双一流」建设大学 · 教育部与广西壮族自治区人民政府「部区合建」大学"],
                ["项目", "汉语进修项目 — 非学历，每学期 18 周、每周 22 学时"],
                ["分班", "到校后考试分为初级 A · 中级 B · 高级 C 三个级别"],
                ["国际学生事务", "广西大学留学生管理与服务中心（留学生管理与服务中心）"],
            ]),
            _p("广西大学 1928 年创建于广西壮族自治区南宁市，是广西唯一的国家「211 工程」建设大学、国家「双一流」建设大学，也是教育部与广西壮族自治区人民政府「部区合建」大学。南宁被称为「中国绿城」。汉语进修项目旨在帮助世界各国学生学好汉语并更好地了解中国，一学年分春季与秋季学期，每学期 18 周、每周 22 学时；国际学生事务由广西大学留学生管理与服务中心负责。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Autumn 2027: 8 September – mid-January 2028 · 18 weeks · applications close 1 July 2027", "body": [
            _p("Guangxi University's Chinese Language Programme runs a **spring semester (early March – mid-July)** and an **autumn semester (8 September – mid-January)**. Each semester lasts **18 weeks with 22 class hours a week**. Dates shift slightly each year and the actual registration date is stated in the admission notice. **Autumn 2027** applications close on **1 July 2027**; places are limited, so apply early."),
            _t(["Item", "2027 autumn semester"], [
                ["Category", "Chinese Language Programme — non-degree"],
                ["Study period", "8 September 2027 – mid-January 2028 · 18 weeks"],
                ["Class hours", "22 a week (18 compulsory + 2–4 elective)"],
                ["Deadline", "1 July 2027"],
                ["How to apply", "Complete the form and upload documents in the university's international student online application system"],
                ["Placement", "Test on arrival — Beginner A (HSK 1–2), Intermediate B (HSK 3–5), Advanced C (HSK 6–7)"],
                ["Eligibility", "Non-Chinese nationality · aged 18–30 · no criminal record · physically and mentally healthy"],
                ["Tuition", "10,500 RMB a year (5,250 RMB a semester)"],
                ["Application fee · insurance", "Application fee 200 RMB · insurance 800 RMB a school year"],
                ["Dormitory", "Single 8,000 · double 4,000 · quad 1,550 RMB a year"],
                ["Location", "Nanning, Guangxi Zhuang Autonomous Region"],
            ]),
            _n("Semester dates shift slightly each year; the actual registration date is stated in the admission notice."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Aged 18–30 · non-Chinese nationality · no criminal record · no HSK requirement", "body": [
            _p("Applicants must be **non-Chinese nationals** willing to respect and follow Chinese laws and rules, with **no criminal record** and in good physical and mental health. **They must be aged 18–30.** Priority goes to those planning to continue to a degree programme (bachelor's or graduate) at Guangxi University. The guide sets no HSK score requirement; placement is decided by the test on arrival."),
            _t(["Item", "2027 autumn semester"], [
                ["Nationality", "Non-Chinese nationality"],
                ["Age", "18–30"],
                ["Conduct", "No criminal record; willing to respect and follow Chinese laws and rules"],
                ["Health", "Physically and mentally healthy"],
                ["Priority", "Those planning to continue to a degree (bachelor's or graduate) at Guangxi University"],
                ["Language", "No HSK score standard in the guide — placement test on arrival"],
            ]),
            _p("**An HSK score is not an admission requirement**; a simple test on arrival sorts students into Beginner A, Intermediate B or Advanced C."),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "18 weeks, 22 class hours a week — 18 compulsory + 2–4 elective, Beginner A, Intermediate B and Advanced C", "body": [
            _p("At the start of the semester a simple test checks the student's Chinese level and places them in **Beginner A (HSK 1–2), Intermediate B (HSK 3–5) or Advanced C (HSK 6–7)**. **Compulsory courses take 18 class hours a week**, plus **2–4 elective hours a week**."),
            _t(["Class", "Main courses"], [
                ["Beginner A (HSK 1–2)", "For students with no Chinese or only basic conversation · 18 compulsory hours a week: intensive reading 10 · conversation 4 · listening 4 · 2–4 elective hours: Chinese characters · reading Chinese stories · Chinese calligraphy"],
                ["Intermediate B (HSK 3–5)", "18 compulsory hours a week: intensive reading 8 · conversation 4 · reading 4 · writing 2 · 2–4 elective hours: Chinese martial arts · Chinese film appreciation · applied writing · HSK preparation"],
                ["Advanced C (HSK 6–7)", "18 compulsory hours a week: intensive reading 8 · conversation 4 · reading 4 · writing 2 · 2–4 elective hours: observing contemporary China · good Chinese stories · classical Chinese"],
            ]),
            _p("**Compulsory** courses take 18 hours a week: Beginner A has intensive reading 10, conversation 4 and listening 4; Intermediate B and Advanced C have intensive reading 8, conversation 4, reading 4 and writing 2. **Electives** take 2–4 hours a week: Chinese characters, reading Chinese stories and Chinese calligraphy in Beginner A; Chinese martial arts, Chinese film appreciation, applied writing and HSK preparation in Intermediate B; observing contemporary China, good Chinese stories and classical Chinese in Advanced C."),
            _n("Placement and electives follow the test at the start of the semester and the timetable published by the university."),
        ]},
        {"id": "cost", "label": "COST", "h": "Tuition 10,500 RMB a year · application fee 200 RMB · dormitory from 1,550 RMB a year · paid after arrival", "body": [
            _t(["Item", "2027 standard (RMB)"], [
                ["Application fee", "200 — paid after arrival"],
                ["Tuition", "10,500 a year · 5,250 a semester"],
                ["Dormitory — single room", "8,000 a year"],
                ["Dormitory — double room", "4,000 a year"],
                ["Dormitory — four-person room", "1,550 a year"],
                ["Insurance", "800 a school year"],
                ["When to pay", "Application fee, tuition, dormitory fee and insurance are all paid after arrival"],
            ]),
            _p("Tuition is 10,500 RMB a year, or 5,250 RMB for one semester; the application fee is 200 RMB and insurance 800 RMB a school year. **The application fee, tuition, dormitory fee and insurance are all paid after arrival.** Rooms have a bed, wardrobe, desk, air conditioner, fan, private bathroom, washbasin and balcony; bring your own mattress and bedding (available in campus and nearby shops), or apply for off-campus housing."),
            _n("Fees follow Guangxi University's 2027 admissions guide."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online → university review and report to the authority → admission notice and visa papers → register within the notice period", "body": [
            _p("Complete the application form in the university's international student online application system and upload scans of your **passport copy, health certificate (university form) and non-criminal record**. Those who studied in China or currently attend another Chinese school also upload a study or transfer certificate. The university reviews the documents and reports them to the competent authority; once approved, it contacts you by email and sends the admission notice and visa application papers. The admission notice and JW202 form can also be downloaded from the application system."),
            _t(["Stage", "2027 application steps"], [
                ["1. Apply online", "Complete the form in the university's international student online application system and upload passport, health certificate and non-criminal record"],
                ["2. University review", "The university reviews the documents and reports them to the competent authority"],
                ["3. Admission notice", "Email notice with the admission notice and visa application papers (notice and JW202 form downloadable in the system)"],
                ["4. Visa and registration", "Apply for the X1 student visa with the admission notice → register on campus within the period stated in the notice"],
            ]),
            _p("If unable to register on time, submit a written explanation signed by the applicant and register **no later than 14 days after the registration period ends**. Failure to apply or register in time without force majeure or another valid reason is treated as giving up admission."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1928 · Guangxi's only 211 and Double First-Class university · co-built by the Ministry of Education and Guangxi", "body": [
            _t(["Item", "Guangxi University (GXU)"], [
                ["Location", "Nanning, Guangxi Zhuang Autonomous Region — 'China's Green City'"],
                ["History", "Founded 1928"],
                ["Status", "Guangxi's only Project 211 university · Double First-Class · co-built by the Ministry of Education and the Guangxi regional government"],
                ["Programme", "Chinese Language Programme — non-degree, 18 weeks and 22 class hours a week"],
                ["Placement", "Test on arrival into Beginner A · Intermediate B · Advanced C"],
                ["International student affairs", "Guangxi University International Students Management and Service Centre"],
            ]),
            _p("Guangxi University was founded in 1928 in Nanning, Guangxi. It is Guangxi's only Project 211 university, a Double First-Class university and a university co-built by the Ministry of Education and the Guangxi regional government. Nanning is called 'China's Green City'. The Chinese Language Programme helps students from around the world learn Chinese and understand China; the academic year has spring and autumn semesters of 18 weeks and 22 class hours a week, and international student affairs are handled by the International Students Management and Service Centre."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/240", "label_zh": "다음 카페 요강 글 (V6Iw/240)", "label_en": "Cafe post (V6Iw/240)", "kind": "cafe"},
    ],
}


PAGES = [GXU]
