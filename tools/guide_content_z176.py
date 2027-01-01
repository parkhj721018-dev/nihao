# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2027-01-01 17:00 동기화분 (북경대 2027 대학원 신입생 장학금 3종)

- 北京大学 2027 年外国留学生研究生新生奖学金（3 项）— 카페 V6Iw/311 (scholarship, 2027-03-08)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일)와 지원 URL 은 넣지 않았다.
카페 원문의 '장학금 수여 대학은 개인이나 중개 업체에 접수를 맡기지 않습니다' 문구는
홈페이지 금지 문구(유학원 배제 표현)라 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


def _l(items):
    return ["list", items]


# ────────────────────────────────────────────── 北京大学 2027 外国留学生研究生新生奖学金（3 项）
PKU_GRAD_SCHOLARSHIP = {
    "slug": "pku-grad-scholarship-2027",
    "cat": "scholarship",
    "order": 192,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/311",
    "checked": "2027. 01. 01",
    "title_zh": "北京大学 2027 年外国留学生研究生新生奖学金 3 项 — 3 月 8 日 10:30 截止，中国政府奖学金「高水平研究生」（B 类·机构代码 10001）·北京大学·北京市政府",
    "title_en": "Peking University 2027 new graduate scholarships for international students — three schemes, closes 8 March 10:30, CSC High Level (agency code 10001), PKU and Beijing municipal awards",
    "crumb_zh": "北京大学 2027 研究生新生奖学金（3 项）",
    "crumb_en": "Peking University — 2027 New Graduate Scholarships",
    "eyebrow_zh": "北京 · 北京大学 · 外国留学生研究生新生（硕士·博士）· 一次申请、三项合并评审 / 北京大学申请截止 2027-03-08 10:30（北京时间）· CSC 系统截止 2027-03-18 24:00 / 中国政府奖学金「高水平研究生」（B 类·机构代码 10001）· 北京大学外国留学生奖学金 · 北京市外国留学生政府奖学金 / 资助 学费·生活费·住宿·医疗保险（各项不同）· 硕士 2~3 年·博士 4~5 年 / 须先提交 2027 年全日制自费入学申请（2026-10-26~12-25）· 入学时硕士 35 周岁·博士 40 周岁以下 / 结果 2027 年 6 月邮件通知 · 每年年度评审",
    "eyebrow_en": "BEIJING · PEKING UNIVERSITY · NEW INTERNATIONAL GRADUATE STUDENTS (MASTER'S AND DOCTORAL) · ONE APPLICATION, THREE SCHEMES REVIEWED TOGETHER / PKU DEADLINE 8 MARCH 2027, 10:30 BEIJING TIME · CSC SYSTEM DEADLINE 18 MARCH 2027, 24:00 / CHINESE GOVERNMENT SCHOLARSHIP HIGH LEVEL GRADUATE PROGRAM (TYPE B, AGENCY CODE 10001) · PEKING UNIVERSITY FOREIGN STUDENT SCHOLARSHIP · BEIJING MUNICIPAL GOVERNMENT SCHOLARSHIP / COVER: TUITION, STIPEND, ACCOMMODATION, MEDICAL INSURANCE (DIFFERS BY SCHEME) · MASTER'S 2–3 YEARS, DOCTORAL 4–5 YEARS / FIRST SUBMIT THE 2027 FULL-TIME SELF-FUNDED ADMISSION APPLICATION (26 OCT – 25 DEC 2026) · UNDER 35 (MASTER'S) OR 40 (DOCTORAL) AT ENTRY / RESULT BY EMAIL IN JUNE 2027 · ANNUAL REVIEW EVERY YEAR",
    "h1_zh": "北京大学 2027 年外国留学生研究生新生奖学金（3 项）",
    "h1_en": "Peking University: 2027 New Graduate Scholarships for International Students (Three Schemes)",
    "sub_zh": "北京 · 2027 年 9 月入学 · 外国留学生硕士·博士新生 · 北京大学申请 2027-03-08 10:30 · CSC 2027-03-18 24:00 · 一次申请、三项合并评审 · CSC 高水平（B 类·机构代码 10001）· 北京大学奖学金 · 北京市政府奖学金",
    "sub_en": "Beijing · September 2027 entry · new international master's and doctoral students · PKU deadline 8 March 2027, 10:30 · CSC 18 March 2027, 24:00 · one application, three schemes reviewed together · CSC High Level (Type B, agency code 10001) · PKU scholarship · Beijing municipal scholarship",
    "desc_zh": "北京大学 2027 年外国留学生研究生新生奖学金 3 项：中国政府奖学金「高水平研究生」（B 类，机构代码 10001）、北京大学外国留学生奖学金、北京市外国留学生政府奖学金。在国际学生管理服务平台一次申请、三项合并评审，2027 年 3 月 8 日 10:30（北京时间）截止，CSC 系统 3 月 18 日 24:00 截止。",
    "desc_en": "Peking University's 2027 new graduate scholarships for international students: three schemes — CSC High Level Graduate (Type B, agency code 10001), the PKU foreign student scholarship and the Beijing municipal scholarship. One application on the PKU platform, joint review, closing 8 March 2027, 10:30 Beijing time; CSC system 18 March.",
    "lead_zh": "**北京大学（Peking University）2027 年外国留学生研究生新生奖学金** 面向 2027 年 9 月入学的硕士、博士新生，共 **3 项**：**中国政府奖学金「高水平研究生」项目（B 类）**、**北京大学外国留学生奖学金**、**北京市外国留学生政府奖学金**。在**北京大学国际学生管理服务平台**（studyatpku.com）**提交一次申请，三项合并评审，最终只获得其中一项**。**北京大学申请截止 2027 年 3 月 8 日 10:30（北京时间）**；申请「高水平研究生」项目者还须在 **CSC 系统**（B 类、机构代码 10001）另行申请，**截止 2027 年 3 月 18 日 24:00**。奖学金只面向**已经提交 2027 年北京大学外国留学生研究生全日制自费入学申请**（申请期 2026 年 10 月 26 日~12 月 25 日）的申请人。",
    "lead_en": "**Peking University's 2027 new graduate scholarships for international students** are open to new master's and doctoral students entering in September 2027 and come in **three schemes**: the **Chinese Government Scholarship High Level Graduate Program (Type B)**, the **Peking University Foreign Student Scholarship** and the **Beijing Municipal Government Scholarship for Foreign Students**. Submit **one application on Peking University's International Student Service Platform** (studyatpku.com): the three schemes are reviewed together and you finally hold **one** scholarship only. **Peking University's deadline is 8 March 2027, 10:30 Beijing time**; applicants for the High Level Graduate Program must also apply separately in the **CSC system** (Type B, agency code 10001) by **24:00 on 18 March 2027**. Scholarships are open only to applicants who have **already submitted a 2027 full-time, self-funded graduate admission application to Peking University** (application period 26 October – 25 December 2026).",
    "tags_zh": [
        "2027 年 9 月入学 · 外国留学生研究生新生（硕士·博士）· 北京大学申请 2027-03-08 10:30 截止 · CSC 2027-03-18 24:00 截止",
        "奖学金 3 项 — 中国政府奖学金「高水平研究生」项目（B 类）· 北京大学外国留学生奖学金 · 北京市外国留学生政府奖学金",
        "北京大学国际学生管理服务平台（studyatpku.com）一次申请、三项合并评审，最终只获一项",
        "CSC 系统 — 项目类型 B 类 · 机构代码 10001 · 专业只能填 1 个 · 预录取材料为「奖学金申请证明」（2027-02-25 起下载）",
        "须先提交 2027 年北京大学外国留学生研究生全日制自费入学申请（2026-10-26~12-25，每专业申请费 800 元）",
        "年龄 入学时硕士 35 周岁以下·博士 40 周岁以下 · 不得同时持有其他中国政府·学校奖学金（一次性奖励除外）· 每年年度评审",
        "中文授课 HSK 6 级 理工 200·人文社科 210 以上 + 写作 65 以上 · 英文授课 TOEFL iBT 或 GRE 315 以上等",
        "CSC 申请材料 12 项 — 含学习计划 1,000 字（词）以上、推荐信 2 封、体检表、无犯罪记录证明",
        "无法提交体检表·无犯罪记录证明者 — 可签《体检说明》《无犯罪记录承诺书》代替",
        "结果 2027 年 6 月邮件通知 · 入学 2027 年 9 月初",
    ],
    "tags_en": [
        "September 2027 entry · new international graduate students (master's and doctoral) · PKU closes 8 March 2027, 10:30 · CSC closes 18 March 2027, 24:00",
        "Three schemes — Chinese Government Scholarship High Level Graduate Program (Type B) · Peking University Foreign Student Scholarship · Beijing Municipal Government Scholarship for Foreign Students",
        "One application on Peking University's International Student Service Platform (studyatpku.com), three schemes reviewed together, one scholarship awarded",
        "CSC system — Type B · agency code 10001 · one major only · pre-admission document is the Scholarship Application Certificate (from 25 February 2027)",
        "First submit the 2027 full-time self-funded graduate admission application (26 Oct – 25 Dec 2026, 800 RMB fee per major)",
        "Under 35 (master's) or 40 (doctoral) at entry · no other Chinese government or university scholarship held (one-off incentives excepted) · annual review every year",
        "Chinese-taught HSK Level 6: science 200, humanities 210 or above plus writing 65 · English-taught TOEFL iBT or GRE 315 or above",
        "12 CSC documents — study plan of 1,000+ characters (words), two recommendation letters, physical examination form, police record",
        "If the examination form or police record cannot be provided — sign the Physical Examination Statement and the Statement on No Criminal Record instead",
        "Result by email in June 2027 · entry early September 2027",
    ],
    "facts_zh": [
        ["项目", "**北京大学 2027 年外国留学生研究生新生奖学金（3 项）** — 中国政府奖学金「高水平研究生」项目（B 类·机构代码 10001）· 北京大学外国留学生奖学金 · 北京市外国留学生政府奖学金 · 在**北京大学国际学生管理服务平台**（studyatpku.com）一次申请、三项合并评审，最终只获一项"],
        ["时间", "北京大学申请截止 **2027-03-08 10:30（北京时间）** · CSC 系统（高水平研究生）截止 **2027-03-18 24:00（北京时间）** · 预录取材料「奖学金申请证明」自 **2027-02-25（含）** 起可下载 · 结果 **2027 年 6 月** 邮件通知 · 入学 **2027 年 9 月**"],
        ["申请前提", "**已提交 2027 年 9 月入学北京大学外国留学生研究生全日制自费入学申请** — 入学申请期 2026-10-26~12-25（北京时间），部分英文授课硕士按项目简章日程。奖学金不能单独申请"],
        ["申请系统", "**北京大学国际学生管理服务平台**（studyatpku.com）— 首页 → 奖学金申请 → 新生奖学金申请，填写申请表并上传上一学历阶段正式成绩单及其他证明材料。中国政府奖学金申请者还须在 **CSC 系统**（campuschina.org）填报 — 项目类型 B 类 · 机构代码 10001"],
        ["三项奖学金", "① **中国政府奖学金「高水平研究生」项目** — 个人申请、学校推荐、专家评审、择优录取 · 学费全部或部分免除 + 生活费·住宿·医疗保险 · 硕士 2~3 年·博士 4~5 年 · 入学时硕士 35 周岁以下·博士 40 周岁以下 ② **北京大学外国留学生奖学金**（2012 年设立）— 学费免除 + 生活费·医疗保险（或只资助其中一部分）· 硕士 2~3 年·博士 4 年 · 不得同时持有任何其他形式奖学金 ③ **北京市外国留学生政府奖学金** — A 类：学费免除·住宿·医疗保险·每月生活费 / C 类：学费免除·医疗保险 · 硕士 2~3 年·博士 4 年 · 入学时硕士 35 周岁以下·博士 40 周岁以下 · 仅限正规收费项目"],
        ["年度评审", "获奖学生须**每年通过年度评审**，方可继续获得下一学年奖学金"],
        ["CSC「高水平研究生」资格", "非中国籍、身心健康 · 硕士：学士学位或同等学历、成绩优秀、35 周岁以下 · 博士：硕士学位或同等学历、成绩优秀、40 周岁以下 · 中文授课须 HSK（CSC 标准 4 级；北京大学简章要求 HSK 6 级 理工 200·人文社科 210 以上，写作 65 以上）· 同时满足学校学术能力·语言能力等入学要求 · 未获得中国各级政府及学校设立的其他奖学金（各种一次性奖励除外）"],
        ["CSC 申请材料", "**12 项** — ①《中国政府奖学金申请表》② 护照资料页（有效期至 2027-09 之后）③ 经公证的最高学历证明 ④ 成绩单（本科起各阶段）⑤ 语言能力证明 ⑥ 预录取材料 ⑦ 来华学习计划 1,000 字（词）以上（博士须中国导师签字）⑧ 推荐信 2 封 ⑨ 个人作品（艺术·设计类）⑩ 未满 18 岁者法定监护人法律文件 ⑪《外国人体格检查表》复印件（6 个月有效）⑫ 无犯罪记录证明（6 个月以内）"],
        ["可替代的声明", "无法提交《外国人体格检查表》或《无犯罪记录证明》者，可签署公告所附《体检说明》《无犯罪记录承诺书》代替上传 — 须本人签名"],
        ["2027 年入学申请", "2026-10-26~12-25 网上申请（北京时间）· 最多 2 个专业志愿·每志愿申请费 800 元（不退）· 中文授课 HSK 6 级 理工 200·人文社科 210 以上 + 写作 65 以上 · 英文授课 TOEFL iBT 或 GRE 315 以上等 · 个人陈述 硕士约 1,500 字·博士约 3,000 字 · 推荐信 2 封 · 复试 2027 年 1~3 月 · 预录取名单 5 月底前 · 5 月 31 日前寄原件 · 6 月下旬起发放录取通知书·JW201·JW202 · 9 月初入学"],
    ],
    "facts_en": [
        ["Programme", "**Peking University 2027 new graduate scholarships for international students (3 schemes)** — Chinese Government Scholarship High Level Graduate Program (Type B, agency code 10001) · Peking University Foreign Student Scholarship · Beijing Municipal Government Scholarship for Foreign Students · one application on **Peking University's International Student Service Platform** (studyatpku.com), three schemes reviewed together, one scholarship awarded"],
        ["Dates", "PKU application closes **8 March 2027, 10:30 (Beijing time)** · CSC system (High Level Graduate) closes **18 March 2027, 24:00 (Beijing time)** · pre-admission document Scholarship Application Certificate downloadable from **25 February 2027 (inclusive)** · result by **email in June 2027** · entry **September 2027**"],
        ["Prerequisite", "**A 2027 full-time self-funded graduate admission application to Peking University already submitted** — admission application period 26 October – 25 December 2026 (Beijing time); some English-taught master's follow the project prospectus. The scholarship cannot be applied for on its own"],
        ["Systems", "**Peking University International Student Service Platform** (studyatpku.com) — 首页 (Home) → 奖学金申请 (Scholarship application) → 新生奖学金申请 (New student scholarship application); complete the form and upload the official transcript of the previous education and other supporting documents. Chinese Government Scholarship applicants also file in the **CSC system** (campuschina.org) — project type B, agency code 10001"],
        ["Three schemes", "(1) **Chinese Government Scholarship High Level Graduate Program** — individual application, university recommendation, expert review, best applicants admitted · all or part of tuition waived plus stipend, accommodation and medical insurance · 2–3 years master's, 4–5 years doctoral · under 35 (master's) or 40 (doctoral) at entry (2) **Peking University Foreign Student Scholarship** (founded 2012) — tuition waived plus stipend and medical insurance (or part of these) · 2–3 years master's, 4 years doctoral · no other scholarship of any form may be held (3) **Beijing Municipal Government Scholarship for Foreign Students** — Type A: tuition waived, accommodation, medical insurance, monthly stipend / Type C: tuition waived, medical insurance · 2–3 years master's, 4 years doctoral · under 35 (master's) or 40 (doctoral) at entry · regular fee-charging programmes only"],
        ["Annual review", "Recipients must **pass the annual review each year** to continue receiving the scholarship in the next academic year"],
        ["CSC High Level eligibility", "Non-Chinese national in good physical and mental health · master's: bachelor's degree or equivalent with strong results, under 35 · doctoral: master's degree or equivalent with strong results, under 40 · Chinese-taught applicants need HSK (CSC standard Level 4; Peking University's prospectus requires HSK Level 6 — science 200, humanities 210 or above, writing 65 or above) · also meet the university's academic and language admission requirements · no other scholarship set up by Chinese governments at any level or by a university (one-off incentives excepted)"],
        ["CSC documents", "**12 items** — (1) Chinese Government Scholarship application form (2) passport data page (valid beyond September 2027) (3) notarised highest diploma (4) transcripts from bachelor's level onwards (5) language proof (6) pre-admission document (7) study plan in China of 1,000+ characters (words), signed by a Chinese supervisor for doctoral applicants (8) two recommendation letters (9) portfolio for arts and design (10) legal guardian documents for applicants under 18 (11) copy of the Foreigner Physical Examination Form (valid six months) (12) police record (within six months)"],
        ["Substitute statements", "Those who cannot provide the Foreigner Physical Examination Form or the police record may sign the announcement's Physical Examination Statement and Statement on No Criminal Record and upload them instead — signature required"],
        ["2027 admission application", "Online 26 October – 25 December 2026 (Beijing time) · up to two majors, 800 RMB fee per major (non-refundable) · Chinese-taught HSK Level 6 science 200, humanities 210 or above plus writing 65 · English-taught TOEFL iBT or GRE 315 or above · personal statement about 1,500 characters (master's) or 3,000 (doctoral) · two recommendation letters · assessment January–March 2027 · preliminary list by end of May · originals by 31 May · admission letter and JW201/JW202 from late June · entry early September"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "2027-03-08 10:30 截止 · 一次申请、三项合并评审 · CSC 系统 2027-03-18 24:00 截止", "body": [
            _p("**北京大学**面向 2027 年 9 月入学的外国留学生研究生新生（硕士·博士）开放 3 项奖学金：中国政府奖学金「高水平研究生」项目、北京大学外国留学生奖学金、北京市外国留学生政府奖学金。在**北京大学国际学生管理服务平台**提交一次申请，三项合并评审，最终只获得其中一项。**北京大学申请截止 2027 年 3 月 8 日 10:30（北京时间）**；中国政府奖学金「高水平研究生」申请者还须在 **CSC 系统**另行申请，**截止 2027 年 3 月 18 日 24:00（北京时间）**。"),
            _t(["项目", "2027 年标准"], [
                ["入学", "**2027 年 9 月**"],
                ["对象", "外国留学生研究生新生（硕士·博士）— 已提交 2027 年全日制自费入学申请者"],
                ["奖学金", "中国政府奖学金「高水平研究生」项目（B 类）· 北京大学外国留学生奖学金 · 北京市外国留学生政府奖学金"],
                ["北京大学申请截止", "**2027 年 3 月 8 日 10:30（北京时间）**"],
                ["CSC 申请截止", "**2027 年 3 月 18 日 24:00（北京时间）** — 仅限「高水平研究生」申请者"],
                ["CSC 类型·机构代码", "**B 类 · 10001（北京大学）**"],
                ["预录取材料", "「奖学金申请证明」— **2027 年 2 月 25 日（含）** 起在平台「报名结果查询」下载并上传至 CSC 系统"],
                ["结果通知", "**2027 年 6 月** 邮件通知"],
                ["公告附件", "4 项 — CSC 系统操作流程（4 页）· CSC 申请材料清单（5 页）· 体检说明（1 页）· 无犯罪记录承诺书（1 页）"],
            ]),
            _n("日期以北京大学留学生办公室公告及国家留学基金管理委员会公告为准。"),
        ]},
        {"id": "scholarships", "label": "SCHOLARSHIPS", "h": "三项奖学金 — 资格、资助内容与期限各不相同", "body": [
            _p("三项奖学金都面向 2027 年 9 月入学的北京大学全日制自费研究生新生，但资格条件、资助内容和资助期限各不相同。奖学金是入学申请之后的另一个环节，只有已经提交入学申请的学生才能申请。"),
            _p("**中国政府奖学金「高水平研究生」项目** 是中国政府通过高校推荐选拔优秀外国留学生的 B 类奖学金，采取「个人申请、高校推荐、专家评审、择优录取」的方式，免除全部或部分学费，并提供生活费、住宿和医疗保险；资助期限硕士 2~3 年、博士 4~5 年。"),
            _p("**北京大学外国留学生奖学金** 是北京大学 2012 年设立的校级奖学金，免除学费，并提供生活费和医疗保险，也可以只资助其中一部分；资助期限硕士 2~3 年、博士 4 年。"),
            _p("**北京市外国留学生政府奖学金** 由北京市设立。本次 2027 年研究生新生公告中列有 **A 类** 和 **C 类**：A 类免除学费并提供住宿、医疗保险和每月生活费；C 类免除学费和医疗保险。仅适用于正规收费项目。一般介绍中分为 A、B、C 三类，B 类提供学费、住宿和医疗保险。"),
            _p("三项奖学金在一次申请中合并评审，最终只能获得其中一项。获奖学生须**每年通过年度评审**，才能继续获得下一学年奖学金。"),
            _t(["奖学金", "2027 年资格·内容·期限"], [
                ["中国政府奖学金「高水平研究生」项目", "资格 — 具备北京大学外国留学生招生条件，已提交 2027 年全日制自费入学申请，未获得中国各级政府及学校设立的其他奖学金（各种一次性奖励除外），入学时硕士 35 周岁以下·博士 40 周岁以下。内容 — 学费全部或部分免除、生活费、住宿、医疗保险。期限 — 硕士 2~3 年，博士 4~5 年"],
                ["北京大学外国留学生奖学金", "资格 — 具备招生条件，已提交 2027 年全日制自费入学申请，未获得任何形式的其他奖学金。内容 — 学费免除、生活费、医疗保险（或只资助其中一部分）。期限 — 硕士 2~3 年，博士 4 年"],
                ["北京市外国留学生政府奖学金", "资格 — 具备招生条件，已提交 2027 年全日制自费入学申请，未获得其他政府·社会团体·学校奖学金（各种一次性奖励除外），入学时硕士 35 周岁以下·博士 40 周岁以下，仅限正规收费项目。内容 — A 类：学费免除·住宿·医疗保险·每月生活费 / C 类：学费免除·医疗保险。期限 — 硕士 2~3 年，博士 4 年"],
                ["申请次数", "在北京大学在线奖学金申请中提交一次，三项奖学金合并评审，最终只获得一项奖学金"],
                ["年度评审", "获奖学生须每年通过年度评审，才能继续获得下一学年奖学金"],
            ]),
            _n("各项奖学金的资助标准以国家留学基金管理委员会及北京大学当年公布为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "申请方法 — 北京大学在线申请一次，中国政府奖学金「高水平研究生」另在 CSC 系统提交", "body": [
            _p("**北京大学在线奖学金申请** 在北京大学国际学生管理服务平台（studyatpku.com）的「首页 → 奖学金申请 → 新生奖学金申请」中选择，填写各项并上传上一学历阶段的正式成绩单及其他证明材料后提交。截止 **2027 年 3 月 8 日 10:30（北京时间）**。"),
            _p("申请**中国政府奖学金「高水平研究生」**者，还须进入国家留学基金管理委员会（CSC）系统（campuschina.org），填写并提交申请表后下载。截止 **2027 年 3 月 18 日 24:00（北京时间）**，项目类型选 **B 类**，北京大学机构代码为 **10001**。CSC 系统只能填写 1 个专业，即使向北京大学申请了多个专业，CSC 系统中上传的材料也须与所选的 1 个申请专业一致，奖学金评审也以该材料为准。"),
            _p("CSC 系统上传的预录取材料「预录函」，使用北京大学出具的「**奖学金申请证明**」。**2027 年 2 月 25 日（含）** 起可在国际学生管理服务平台「报名结果查询」页面下载。"),
            _p("无法提交《外国人体格检查表》和《无犯罪记录证明》者，上传公告所附的《体检说明》和《无犯罪记录承诺书》代替。两份表格均须本人签名。CSC 系统录入记录不作为入学依据，入学结果以北京大学录取通知书为准。"),
            _t(["顺序", "2027 年奖学金申请流程"], [
                ["1", "自费入学申请 — 2026 年 10 月 26 日~12 月 25 日（北京时间）在国际学生管理服务平台提交 2027 年研究生入学申请，每专业缴纳申请费 800 元（部分英文授课硕士按项目日程）"],
                ["2", "北京大学奖学金申请 — 平台「首页 → 奖学金申请 → 新生奖学金申请」填写申请表，上传上一学历阶段正式成绩单及证明材料并提交。截止 2027 年 3 月 8 日 10:30"],
                ["3", "CSC 系统申请 — 申请中国政府奖学金「高水平研究生」者在 campuschina.org 选择 B 类、机构代码 10001 提交，截止 2027 年 3 月 18 日 24:00。专业只能填 1 个"],
                ["4", "预录取材料 — 2027 年 2 月 25 日（含）起在平台「报名结果查询」下载「奖学金申请证明」，上传至 CSC 系统"],
                ["5", "评审 — 依据申请材料评审、择优录取。无法提交《外国人体格检查表》或《无犯罪记录证明》者，本人签署《体检说明》《无犯罪记录承诺书》代替上传"],
                ["6", "结果 — 最终结果 2027 年 6 月邮件通知。发现虚假材料者取消资格，情节严重者取消入学资格"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "CSC「高水平研究生」资格 — 非中国籍 · 身心健康 · 学士·硕士学历 · 硕士 35 周岁·博士 40 周岁以下", "body": [
            _p("中国政府奖学金「高水平研究生」同时适用《中国政府奖学金申请材料清单》规定的资格条件：非中国籍、身心健康；硕士申请者须具有学士学位或同等学历且成绩优秀，博士申请者须具有硕士学位或同等学历且成绩优秀。"),
            _p("中国政府奖学金的一般年龄标准为硕士不超过 35 周岁、博士不超过 40 周岁，北京大学公告同样要求入学时硕士 35 周岁以下、博士 40 周岁以下。中文授课硕士、博士申请者须提供 HSK 4 级（CSC 标准）；北京大学招生简章对中文授课专业要求 HSK 6 级理工科 200 分、人文社科 210 分以上，写作 65 分以上，须按北京大学的标准准备。"),
            _t(["项目", "2027 年中国政府奖学金「高水平研究生」资格"], [
                ["国籍·健康", "非中国籍，身心健康"],
                ["硕士", "具有学士学位或同等学历，成绩优秀，年龄不超过 35 周岁"],
                ["博士", "具有硕士学位或同等学历，成绩优秀，年龄不超过 40 周岁"],
                ["中文", "中文授课硕士、博士申请者须 HSK 4 级（CSC 标准）。北京大学招生简章要求 HSK 6 级：理工科 200 分、人文社科 210 分以上，写作 65 分以上"],
                ["学校条件", "同时满足申请学校的学术能力、语言能力等入学要求"],
                ["年龄（北京大学公告）", "入学时硕士 35 周岁以下，博士 40 周岁以下"],
                ["其他奖学金", "未获得中国各级政府及学校设立的其他奖学金（各种一次性奖励除外）"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "中国政府奖学金申请材料 12 项 — 全部网上提交，非中文·英文材料附公证译文", "body": [
            _p("提交材料共 **12 项**，全部在网上提交；非中文或英文的材料须附公证译文。护照有效期须至 2027 年 9 月之后，《外国人体格检查表》和无犯罪记录证明须为 6 个月内取得。来华学习计划用中文或英文写 1,000 字（词）以上，博士申请者须经中国导师签字。推荐信为教授或副教授撰写的 2 封。"),
            _t(["编号", "中国政府奖学金申请材料 12 项 — 2027 年"], [
                ["1", "《中国政府奖学金申请表》— 用中文或英文填写"],
                ["2", "护照资料页 — 护照有效期须至 2027 年 9 月之后，不足者换发新护照后提交"],
                ["3", "经公证的最高学历证明 — 在校生提交学校出具的预毕业证明或在学证明。非中文、英文材料附公证译文"],
                ["4", "成绩单 — 从本科到硕士、博士（如有）各阶段至最近一学期。由学校教务处、研究生院或学生管理部门出具并盖章。非中文、英文者附公证英文译文"],
                ["5", "语言能力证明 — 中文授课提交有效期内的 HSK 成绩，外语授课提交学校要求的 IELTS、TOEFL 等"],
                ["6", "预录取材料 — 学校录取通知书、预录取通知书或学校认可的导师邀请信。须用学校专用纸并由国际学生招生部门盖章，包含申请人信息、学习身份（硕士·博士）、在华期限（2027 年 9 月以后入学）、导师信息、学习研究内容和授课语言。导师邀请信须有国际学生招生部门负责人签字、联系方式和公章"],
                ["7", "来华学习计划 — 用中文或英文写 1,000 字（词）以上。博士申请者须经中国导师签字"],
                ["8", "推荐信 2 封 — 由教授或副教授撰写，写明留学目标、综合能力、未来发展评价、导师与学校合作交流情况。仅用中文或英文"],
                ["9", "个人作品 — 艺术、设计类申请者提交作品或其他证明材料（学校可要求以其他方式提交）"],
                ["10", "未满 18 岁申请者 — 中国境内法定监护人的法律文件"],
                ["11", "《外国人体格检查表》复印件 — 用英文填写，原件本人保存。为中国卫生检疫部门指定格式，体检结果有效期 6 个月。缺项、缺医生签字、医院公章或照片骑缝章者无效"],
                ["12", "无犯罪记录证明 — 由当地公安机关出具，一般须为提交日前 6 个月内开具"],
            ]),
        ]},
        {"id": "csc-system", "label": "CSC SYSTEM", "h": "CSC 系统填写顺序 — B 类·机构代码 10001，同一招生年度只能选择一所学校", "body": [
            _p("CSC 系统从「留学中国」（campuschina.org）进入「中国政府奖学金来华留学管理信息系统」。先点「学生注册」注册账号并登录，在「编辑个人资料」逐项填写个人信息、校验保存后点「完成」，进入申请信息填写。"),
            _p("在「新增申请」中选择留学项目种类为 **B 类**，在「受理机构编号」填入 **10001**，系统即显示北京大学。随后在「申请信息」中填写语言能力和学习计划，上传「补充材料」后点「提交」。"),
            _p("同一招生年度 B 类申请每人只能提交 1 份，即使考虑多所大学也只能选择一所，提交的 B 类申请即确定为最终意向大学。提交后个人信息和申请信息不能修改，只有接收前可点「撤销」撤回、修改后重新提交才算接收，接收后不能撤回。"),
            _p("点「打印申请」下载申请表，按接收机构要求的方式提交。系统建议使用火狐浏览器或 IE 11（使用 IE 时须关闭兼容性视图），所有申请信息用中文或英文填写。"),
            _t(["顺序", "CSC 系统填写顺序"], [
                ["1", "在「留学中国」（campuschina.org）的「中国政府奖学金来华留学管理信息系统」点「学生注册」注册账号并登录"],
                ["2", "在「编辑个人资料」逐项填写个人信息、校验保存，点「完成」进入申请信息填写"],
                ["3", "在「新增申请」中选择留学项目种类为 B 类"],
                ["4", "在「受理机构编号」填入 10001 — 系统显示北京大学。类型与机构代码不符，申请信息不会送达学校"],
                ["5", "在「申请信息」中填写语言能力和学习计划，上传「补充材料」后点「提交」"],
                ["6", "同一招生年度 B 类每人只能提交 1 份、只能选择一所大学 — 提交的申请即确定为最终意向大学"],
                ["7", "提交后个人信息和申请信息不能修改。只有接收前可点「撤销」撤回、修改后重新提交才算接收，接收后不能撤回"],
                ["8", "点「打印申请」下载申请表，按接收机构要求提交。浏览器建议火狐或 IE 11（IE 须关闭兼容性视图），申请信息用中文或英文填写"],
            ]),
        ]},
        {"id": "attachments", "label": "ATTACHMENTS", "h": "体检表·无犯罪记录证明无法提交时 — 公告附件 4 项与代替声明 2 种", "body": [
            _p("北京大学公告附有 4 份材料，其中 2 种是《外国人体格检查表》和《无犯罪记录证明》无法提交时代替上传的声明。"),
            _p("「**体检说明**（体检说明）」是时间关系无法按时上传体检表的申请者填写的声明：本人身体健康、符合中国留学健康要求，来华后按要求接受体检并补交证明，并填写姓名、护照号码、亲笔签名和日期。"),
            _p("「**无犯罪记录承诺书**」声明本人无犯罪记录，在华期间遵守中国法律、不从事与留学身份不符的活动，如违反中国法律或学校规定，接受按中国政府奖学金规定取消奖学金资格。该表同样填写姓名、护照号码、亲笔签名和日期。"),
            _p("两种声明用于代替上传至 CSC 系统的体检表和无犯罪记录证明，须本人签名。无犯罪记录证明须由当地公安机关出具，一般为提交日前 6 个月内开具；体检表用英文填写、原件本人保存，检查结果有效期 6 个月。"),
            _t(["公告附件 4 项", "内容"], [
                ["中国政府奖学金留学生管理信息系统操作流程（4 页）", "申请者用 CSC 系统注册、填写、提交顺序说明"],
                ["中国政府奖学金申请材料清单（5 页）", "申请条件和提交材料 12 项说明"],
                ["体检说明（1 页）", "无法按时上传体检表时填写的声明 — 姓名·护照号码·亲笔签名·日期"],
                ["无犯罪记录承诺书（1 页）", "无犯罪记录·遵守中国法律·违反时接受取消奖学金资格的声明 — 姓名·护照号码·亲笔签名·日期"],
            ]),
        ]},
        {"id": "admission", "label": "ADMISSION 2027", "h": "北京大学 2027 年研究生入学日程 — 入学申请 2026-10-26~12-25，奖学金申请在其后另行进行", "body": [
            _p("北京大学 2027 年秋季学期外国留学生研究生招生采用「申请—考核」制。校本部授课地点为燕园校区（北京市海淀区）、新燕园校区（北京市昌平区）、软件与微电子学院（北京市大兴区）、深圳研究生院（深圳）。医学部另行发布招生简章。"),
            _p("网上入学申请时间为 **2026 年 10 月 26 日至 12 月 25 日**（北京时间），部分英文授课硕士按项目招生简章日程。每人最多可申请 2 个专业，每个专业缴纳申请费 800 元（网上缴纳，不退）。申请表只接受扫描仪彩色扫描的原件，不接受手机或相机拍摄的材料。"),
            _p("中文授课申请者须达到 HSK 6 级理工科 200 分、人文社科 210 分以上，写作 65 分以上；英文授课申请者母语非英语的须提供 TOEFL iBT 或 GRE 315 分以上等成绩。个人陈述硕士约 1,500 字、博士约 3,000 字，并提交推荐信 2 封。复试在 2027 年 1~3 月进行，预录取名单由各院系于 5 月底前公布；5 月 31 日前寄送原件材料，6 月下旬起发放录取通知书和中国留学确认书（JW201·JW202）。入学时间为 2027 年 9 月初。"),
            _p("奖学金日程在入学申请之后另行进行。完成入学申请的申请人须在 2027 年 3 月 8 日 10:30 前提交北京大学奖学金申请；申请中国政府奖学金「高水平研究生」者须在 3 月 18 日 24:00 前在 CSC 系统提交，并于 6 月通过邮件收到结果。"),
            _t(["项目", "2027 年北京大学研究生（校本部）入学日程"], [
                ["网上入学申请", "2026-10-26~12-25（北京时间）· 部分英文授课硕士按项目日程"],
                ["申请费", "每专业 800 元 · 最多 2 个专业 · 网上缴纳 · 不退"],
                ["中文授课语言", "HSK 6 级 理工 200·人文社科 210 以上，写作 65 以上"],
                ["英文授课语言", "TOEFL iBT 或 GRE 315 以上等（各项目标准）"],
                ["个人陈述·推荐信", "个人陈述 硕士约 1,500 字·博士约 3,000 字，推荐信 2 封"],
                ["复试", "2027 年 1~3 月（各院系日程）"],
                ["预录取公布", "2027 年 5 月底前 各院系网站"],
                ["原件寄送", "2027-05-31 前"],
                ["录取通知", "2027 年 6 月下旬起（录取通知书·JW201·JW202）"],
                ["入学", "2027 年 9 月初"],
                ["奖学金申请截止", "北京大学 2027-03-08 10:30 · CSC 2027-03-18 24:00"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 10 个问题", "body": [
            _p("**Q. 2027 年北京大学研究生新生奖学金的截止时间是？** A. 北京大学申请截止 2027 年 3 月 8 日 10:30（北京时间）。中国政府奖学金「高水平研究生」还须在国家留学基金管理委员会（CSC）系统另行提交，截止 2027 年 3 月 18 日 24:00（北京时间）。"),
            _p("**Q. 可以申请哪些奖学金？** A. 中国政府奖学金「高水平研究生」项目、北京大学外国留学生奖学金、北京市外国留学生政府奖学金 3 项。一次申请三项合并评审，最终只获得其中一项。"),
            _p("**Q. 没有提交入学申请，可以只申请奖学金吗？** A. 不可以。只有已提交 2027 年北京大学外国留学生研究生全日制自费入学申请的申请者才能申请奖学金。2027 年 9 月入学的研究生入学申请期为 2026 年 10 月 26 日至 12 月 25 日（北京时间），部分英文授课硕士按项目日程。"),
            _p("**Q. 三项奖学金要分别申请吗？** A. 不用。在国际学生管理服务平台提交一次，三项奖学金合并评审，最终只获得一项。"),
            _p("**Q. 中国政府奖学金「高水平研究生」怎么申请？** A. 在 CSC 系统（campuschina.org）选择 B 类、填入机构代码 10001，2027 年 3 月 18 日 24:00 前提交。系统只能填写 1 个专业，预录取材料使用 2 月 25 日以后在平台「报名结果查询」下载的「奖学金申请证明」。"),
            _p("**Q. 有年龄限制吗？** A. 入学时硕士 35 周岁以下、博士 40 周岁以下。中国政府奖学金「高水平研究生」和北京市外国留学生政府奖学金都写明这一标准。"),
            _p("**Q. 可以和其他奖学金同时获得吗？** A. 不可以。已获得中国各级政府、社会团体、学校设立的其他奖学金的不能申请（各种一次性奖励除外）。北京市外国留学生政府奖学金仅限正规收费项目。"),
            _p("**Q. 获得奖学金后学费全免吗？** A. 中国政府奖学金「高水平研究生」免除全部或部分学费，部分项目学费不能全部由奖学金覆盖，获奖者须自行缴纳差额。北京大学外国留学生奖学金和北京市奖学金也可能是全免或只资助部分项目。"),
            _p("**Q. 无法提交体检表或无犯罪记录证明怎么办？** A. 上传公告所附的《体检说明》和《无犯罪记录承诺书》代替。两者都须本人签名，用于代替 CSC 系统的体检表和无犯罪记录证明。体检表和无犯罪记录证明须为 6 个月内取得。"),
            _p("**Q. 什么时候通知结果，下一年还能继续获得吗？** A. 最终结果 2027 年 6 月通过邮件通知。获奖学生须每年通过年度评审，才能继续获得下一学年奖学金。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Closes 8 March 2027, 10:30 · one application, three schemes reviewed together · CSC system closes 18 March 2027, 24:00", "body": [
            _p("**Peking University** opens three scholarships to new international graduate students (master's and doctoral) entering in September 2027: the Chinese Government Scholarship High Level Graduate Program, the Peking University Foreign Student Scholarship and the Beijing Municipal Government Scholarship for Foreign Students. Submit one application on **Peking University's International Student Service Platform**; the three schemes are reviewed together and only one is awarded. **Peking University's deadline is 8 March 2027, 10:30 Beijing time**; applicants for the Chinese Government Scholarship High Level Graduate Program must also apply in the **CSC system**, by **24:00 on 18 March 2027 Beijing time**."),
            _t(["Item", "2027"], [
                ["Entry", "**September 2027**"],
                ["Who", "New international graduate students (master's and doctoral) who have submitted the 2027 full-time self-funded admission application"],
                ["Scholarships", "Chinese Government Scholarship High Level Graduate Program (Type B) · Peking University Foreign Student Scholarship · Beijing Municipal Government Scholarship for Foreign Students"],
                ["PKU deadline", "**8 March 2027, 10:30 (Beijing time)**"],
                ["CSC deadline", "**18 March 2027, 24:00 (Beijing time)** — High Level Graduate applicants only"],
                ["CSC type · agency code", "**Type B · 10001 (Peking University)**"],
                ["Pre-admission document", "The Scholarship Application Certificate — from **25 February 2027 (inclusive)** download it from the application result query page on the platform and upload it to the CSC system"],
                ["Result", "**June 2027**, by email"],
                ["Announcement attachments", "4 items — CSC system user steps (4 pages) · CSC application document list (5 pages) · physical examination statement (1 page) · statement on no criminal record (1 page)"],
            ]),
            _n("Dates follow the notices of the Peking University International Students Division and the China Scholarship Council."),
        ]},
        {"id": "scholarships", "label": "SCHOLARSHIPS", "h": "Three schemes — eligibility, award and period differ from one another", "body": [
            _p("All three scholarships are for new full-time self-funded international graduate students entering Peking University in September 2027, but eligibility, the award and its length differ by scheme. The scholarship is a separate step after admission: only applicants who have already submitted the admission application can apply."),
            _p("The **Chinese Government Scholarship High Level Graduate Program** is a Type B Chinese Government Scholarship that selects outstanding international students through university recommendation, on the principle of individual application, university recommendation, expert review and best applicants admitted. It waives all or part of tuition and provides a stipend, accommodation and medical insurance; the funding period is 2–3 years for master's and 4–5 years for doctoral students."),
            _p("The **Peking University Foreign Student Scholarship** is a university scholarship founded by Peking University in 2012. It waives tuition and provides a stipend and medical insurance, or may fund only part of these; the period is 2–3 years for master's and 4 years for doctoral students."),
            _p("The **Beijing Municipal Government Scholarship for Foreign Students** is set up by the Beijing municipality. This 2027 announcement for new graduate students lists **Type A** and **Type C**: Type A waives tuition and provides accommodation, medical insurance and a monthly stipend; Type C waives tuition and medical insurance. It applies only to regular fee-charging programmes. The general introduction describes Types A, B and C, with Type B covering tuition, accommodation and medical insurance."),
            _p("The three schemes are reviewed together from one application and only one scholarship can be awarded. Recipients must **pass the annual review every year** to continue receiving the scholarship in the next academic year."),
            _t(["Scholarship", "2027 eligibility · award · period"], [
                ["Chinese Government Scholarship High Level Graduate Program", "Eligibility — meets Peking University's international admission requirements, has submitted the 2027 full-time self-funded admission application, holds no other scholarship set up by Chinese governments at any level or by a university (one-off incentives excepted), under 35 (master's) or 40 (doctoral) at entry. Award — all or part of tuition waived, stipend, accommodation, medical insurance. Period — 2–3 years master's, 4–5 years doctoral"],
                ["Peking University Foreign Student Scholarship", "Eligibility — meets the admission requirements, has submitted the 2027 full-time self-funded admission application, holds no scholarship of any form. Award — tuition waived, stipend, medical insurance (or part of these). Period — 2–3 years master's, 4 years doctoral"],
                ["Beijing Municipal Government Scholarship for Foreign Students", "Eligibility — meets the admission requirements, has submitted the 2027 full-time self-funded admission application, holds no scholarship from another government, social organisation or university (one-off incentives excepted), under 35 (master's) or 40 (doctoral) at entry, regular fee-charging programmes only. Award — Type A: tuition waived, accommodation, medical insurance, monthly stipend / Type C: tuition waived, medical insurance. Period — 2–3 years master's, 4 years doctoral"],
                ["Number of applications", "One submission in Peking University's online scholarship application covers all three schemes; one scholarship is awarded in the end"],
                ["Annual review", "Recipients must pass the annual review each year to continue in the next academic year"],
            ]),
            _n("Award standards follow the China Scholarship Council's and Peking University's published information for the year."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "How to apply — one Peking University online application, plus the CSC system for the High Level Graduate Program", "body": [
            _p("For the **Peking University online scholarship application**, go to Peking University's International Student Service Platform (studyatpku.com), choose 首页 (Home) → 奖学金申请 (Scholarship application) → 新生奖学金申请 (New student scholarship application), complete the form, upload the official transcript of your previous education and other supporting documents and submit. The deadline is **8 March 2027, 10:30 Beijing time**."),
            _p("Applicants for the **Chinese Government Scholarship High Level Graduate Program** must also enter the China Scholarship Council (CSC) system (campuschina.org), complete and submit the application form and download it. The deadline is **24:00 on 18 March 2027 Beijing time**; choose project type **Type B** and enter Peking University's agency code **10001**. The CSC system accepts only one major, so even if you applied to several majors at Peking University, the material uploaded to the CSC system must match the one major chosen there, and the scholarship review is based on that material."),
            _p("The pre-admission document for the CSC system (预录函) is the **Scholarship Application Certificate** issued by Peking University. From **25 February 2027 (inclusive)** it can be downloaded from the application result query page on the International Student Service Platform."),
            _p("Those who cannot provide the Foreigner Physical Examination Form or the police record upload instead the announcement's **Physical Examination Statement** and **Statement on No Criminal Record**. Both must be signed by the applicant. Entries in the CSC system are not a basis for admission; the admission result is decided by Peking University's admission letter."),
            _t(["Step", "2027 scholarship application process"], [
                ["1", "Self-funded admission application — 26 October – 25 December 2026 (Beijing time), submit the 2027 graduate admission application on the International Student Service Platform and pay the 800 RMB application fee per major (some English-taught master's follow the project schedule)"],
                ["2", "Peking University scholarship application — on the platform 首页 → 奖学金申请 → 新生奖学金申请, complete the form, upload the official transcript of the previous education and supporting documents, and submit. Deadline 8 March 2027, 10:30"],
                ["3", "CSC system application — High Level Graduate applicants submit at campuschina.org as Type B, agency code 10001, by 24:00 on 18 March 2027. One major only"],
                ["4", "Pre-admission document — from 25 February 2027 (inclusive) download the Scholarship Application Certificate from the application result query page and upload it to the CSC system"],
                ["5", "Review — selection is made on the application materials, best applicants admitted. If the examination form or police record cannot be provided, sign the Physical Examination Statement and the Statement on No Criminal Record and upload them instead"],
                ["6", "Result — final result notified by email in June 2027. False documents cancel the scholarship; in serious cases admission is cancelled as well"],
            ]),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "CSC High Level Graduate criteria — non-Chinese national · good health · bachelor's or master's degree · under 35 (master's) or 40 (doctoral)", "body": [
            _p("The Chinese Government Scholarship High Level Graduate Program also applies the eligibility rules of the Chinese Government Scholarship application document list: a non-Chinese national in good physical and mental health; master's applicants hold a bachelor's degree or equivalent with strong results; doctoral applicants hold a master's degree or equivalent with strong results."),
            _p("The general CSC age rule is under 35 for master's and under 40 for doctoral applicants, and Peking University's announcement likewise requires applicants to be under 35 (master's) or under 40 (doctoral) at entry. Chinese-taught master's and doctoral applicants must provide HSK Level 4 under CSC rules; Peking University's prospectus requires HSK Level 6 at 200 for science and engineering and 210 for humanities and social sciences, with writing at 65 or above, so prepare to Peking University's standard."),
            _t(["Item", "2027 Chinese Government Scholarship High Level Graduate criteria"], [
                ["Nationality and health", "Non-Chinese national, physically and mentally healthy"],
                ["Master's", "Bachelor's degree or equivalent, strong results, under 35"],
                ["Doctoral", "Master's degree or equivalent, strong results, under 40"],
                ["Chinese", "Chinese-taught master's and doctoral applicants need HSK Level 4 under CSC rules. Peking University requires HSK Level 6: science 200, humanities 210 or above, writing 65 or above"],
                ["University requirements", "Also meet the university's academic, language and other admission requirements"],
                ["Age (Peking University announcement)", "Under 35 (master's) and under 40 (doctoral) at entry"],
                ["Other scholarships", "No other scholarship set up by Chinese governments at any level or by a university (one-off incentives excepted)"],
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "12 Chinese Government Scholarship documents — all uploaded online, notarised translations for non-Chinese or English papers", "body": [
            _p("There are **12 documents**, all uploaded online; papers not in Chinese or English need a notarised translation. The passport must remain valid beyond September 2027, and the Foreigner Physical Examination Form and police record must be obtained within six months. The study plan in China is written in Chinese or English at 1,000+ characters (words), signed by a Chinese supervisor for doctoral applicants. Two recommendation letters come from professors or associate professors."),
            _t(["No.", "12 Chinese Government Scholarship documents — 2027"], [
                ["1", "Chinese Government Scholarship application form (《中国政府奖学金申请表》) — in Chinese or English"],
                ["2", "Passport data page — passport valid beyond September 2027; renew it first if it expires sooner"],
                ["3", "Notarised highest diploma — graduating students submit the school's pre-graduation or enrolment certificate. Notarised translation for papers not in Chinese or English"],
                ["4", "Transcripts — every stage from bachelor's to master's and doctoral (if any), up to the latest semester, issued and stamped by the registrar, graduate school or student affairs office. Notarised English translation if not in Chinese or English"],
                ["5", "Language proof — HSK results within validity for Chinese-taught programmes; IELTS, TOEFL or the like required by the university for foreign-language programmes"],
                ["6", "Pre-admission document — the university's admission letter, pre-admission letter or a supervisor invitation letter recognised by the university. On the university's own paper with the international admissions office stamp, showing applicant details, study status (master's or doctoral), stay in China (entry after September 2027), supervisor details, study and research content and language of instruction. A supervisor invitation letter needs the head of the international admissions office's signature, contact details and stamp"],
                ["7", "Study plan in China — in Chinese or English, 1,000+ characters (words). Doctoral applicants need a Chinese supervisor's signature"],
                ["8", "Two recommendation letters — by professors or associate professors, covering study goals, overall ability, future assessment and cooperation between supervisor and university. In Chinese or English only"],
                ["9", "Portfolio — arts and design applicants submit works or other proof (the university may ask for another format)"],
                ["10", "Applicants under 18 — legal documents of the statutory guardian in China"],
                ["11", "Copy of the Foreigner Physical Examination Form (《外国人体格检查表》) — completed in English, original kept by the applicant. On the form set by China's health quarantine authority; results valid six months. Invalid if items are missing or the doctor's signature, hospital stamp or photo seal is absent"],
                ["12", "Police record — issued by the local public security authority, normally within six months before submission"],
            ]),
        ]},
        {"id": "csc-system", "label": "CSC SYSTEM", "h": "Filling in the CSC system — Type B, agency code 10001, one university only per academic year", "body": [
            _p("Enter the CSC system through the Study in China website (campuschina.org) and the Chinese Government Scholarship study-in-China management information system. Click 学生注册 (student registration) to open an account and log in, fill in your personal details under 编辑个人资料 (edit profile), verify, save and click 完成 (complete) to go on to the application information."),
            _p("Under 新增申请 (new application) choose **Type B** as the project type and enter **10001** as the receiving agency number; the system then shows Peking University. Fill in language ability and the study plan under 申请信息, upload the 补充材料 (supplementary materials) and click 提交 (submit)."),
            _p("In the same academic year each person may submit only one Type B application and choose only one university; the Type B application submitted becomes the final intended university. After submission personal and application information cannot be changed; before acceptance you may click 撤销 (withdraw), amend and submit again, but once accepted it cannot be withdrawn."),
            _p("Click 打印申请 (print application) to download the form and submit it as the receiving agency requires. The system recommends the Firefox browser or IE 11 (turn off compatibility view in IE); all application information is written in Chinese or English."),
            _t(["Step", "CSC system steps"], [
                ["1", "On the Study in China website (campuschina.org), enter the Chinese Government Scholarship management information system, click 学生注册 to register an account and log in"],
                ["2", "Under 编辑个人资料 fill in personal details item by item, verify and save, click 完成 to move to the application"],
                ["3", "Under 新增申请 choose project type B"],
                ["4", "Enter 10001 as the receiving agency number — the system shows Peking University. If the type and agency code do not match, the application is not sent to the university"],
                ["5", "Under 申请信息 fill in language ability and the study plan, upload 补充材料 and click 提交"],
                ["6", "One Type B application per person and one university only in the same academic year — the submitted application is the final intended university"],
                ["7", "After submission personal and application information cannot be changed. Only before acceptance may you click 撤销, amend and submit again; after acceptance it cannot be withdrawn"],
                ["8", "Click 打印申请 to download the form and submit it as the receiving agency requires. Firefox or IE 11 recommended (turn compatibility view off in IE); application information in Chinese or English"],
            ]),
        ]},
        {"id": "attachments", "label": "ATTACHMENTS", "h": "If the examination form or police record cannot be provided — 4 announcement attachments and 2 substitute statements", "body": [
            _p("Peking University's announcement attaches four documents, two of which are statements used instead of the Foreigner Physical Examination Form and the police record when these cannot be provided."),
            _p("The **Physical Examination Statement** (体检说明) is for applicants who cannot upload the examination form in time: they state that they are in good health and meet China's study-abroad health requirements, that they will take the examination in China as required and supply the proof afterwards, and give their name, passport number, handwritten signature and date."),
            _p("The **Statement on No Criminal Record** (无犯罪记录承诺书) declares that the applicant has no criminal record, will obey Chinese law while in China and will not engage in activities incompatible with study status, and accepts that a breach of Chinese law or university rules cancels the scholarship under Chinese Government Scholarship rules. It likewise carries the name, passport number, handwritten signature and date."),
            _p("The two statements replace the examination form and police record uploaded to the CSC system and must be signed by the applicant. The police record comes from the local public security authority and is normally issued within six months before submission; the examination form is completed in English, the original kept by the applicant, and the results are valid six months."),
            _t(["4 announcement attachments", "Content"], [
                ["CSC management information system user steps (4 pages)", "Registration, entry and submission steps for applicants"],
                ["Chinese Government Scholarship application document list (5 pages)", "Eligibility and the 12 documents"],
                ["Physical Examination Statement (1 page)", "Statement when the examination form cannot be uploaded in time — name, passport number, handwritten signature, date"],
                ["Statement on No Criminal Record (1 page)", "Statement of no criminal record, obeying Chinese law and accepting scholarship cancellation on breach — name, passport number, handwritten signature, date"],
            ]),
        ]},
        {"id": "admission", "label": "ADMISSION 2027", "h": "Peking University 2027 graduate admission schedule — admission application 26 Oct – 25 Dec 2026, scholarship applications follow separately", "body": [
            _p("Peking University's autumn 2027 international graduate admission uses an application-and-assessment system. Main-campus teaching takes place at the Yanyuan campus (Haidian District, Beijing), the New Yanyuan campus (Changping District, Beijing), the School of Software and Microelectronics (Daxing District, Beijing) and the Shenzhen Graduate School (Shenzhen). The Health Science Center issues its own prospectus."),
            _p("The online admission application runs from **26 October to 25 December 2026** (Beijing time); some English-taught master's follow the project prospectus. Each person may apply to up to two majors and pays an 800 RMB application fee per major online, non-refundable. Only scanner-produced colour scans of original documents are accepted for the application form; phone or camera photographs are refused."),
            _p("Chinese-taught applicants need HSK Level 6 at 200 for science and engineering and 210 for humanities and social sciences, with writing at 65 or above; English-taught applicants whose first language is not English provide TOEFL iBT or GRE 315 or above. The personal statement is about 1,500 characters for master's and 3,000 for doctoral applicants, with two recommendation letters. Assessment takes place in January–March 2027, departments post the preliminary list by the end of May; originals are sent by 31 May, and from late June the admission letter and the Confirmation Form for Study in China (JW201/JW202) are issued. Entry is in early September 2027."),
            _p("The scholarship calendar runs separately after the admission application. Applicants who have completed the admission application submit the Peking University scholarship application by 10:30 on 8 March 2027; High Level Graduate applicants submit in the CSC system by 24:00 on 18 March and receive the result by email in June."),
            _t(["Item", "2027 Peking University graduate admission (main campus)"], [
                ["Online admission application", "26 October – 25 December 2026 (Beijing time) · some English-taught master's follow the project schedule"],
                ["Application fee", "800 RMB per major · up to two majors · paid online · non-refundable"],
                ["Chinese-taught language", "HSK Level 6: science 200, humanities 210 or above, writing 65 or above"],
                ["English-taught language", "TOEFL iBT or GRE 315 or above (per programme)"],
                ["Personal statement and references", "Personal statement about 1,500 characters (master's) or 3,000 (doctoral); two recommendation letters"],
                ["Assessment", "January–March 2027 (department schedule)"],
                ["Preliminary list", "By the end of May 2027, on department websites"],
                ["Originals", "By 31 May 2027"],
                ["Admission notice", "From late June 2027 (admission letter, JW201, JW202)"],
                ["Entry", "Early September 2027"],
                ["Scholarship deadlines", "PKU 8 March 2027, 10:30 · CSC 18 March 2027, 24:00"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The ten questions asked most", "body": [
            _p("**Q. When do Peking University's 2027 new graduate scholarships close?** A. The Peking University application closes at 10:30 on 8 March 2027 (Beijing time). The Chinese Government Scholarship High Level Graduate Program must also be submitted in the China Scholarship Council (CSC) system by 24:00 on 18 March 2027 (Beijing time)."),
            _p("**Q. Which scholarships can I apply for?** A. Three: the Chinese Government Scholarship High Level Graduate Program, the Peking University Foreign Student Scholarship and the Beijing Municipal Government Scholarship for Foreign Students. One application reviews all three and only one is awarded."),
            _p("**Q. Can I apply for the scholarship only, without an admission application?** A. No. Only applicants who have already submitted a 2027 full-time self-funded graduate admission application to Peking University may apply. The 2027 graduate admission application runs from 26 October to 25 December 2026 (Beijing time); some English-taught master's follow the project schedule."),
            _p("**Q. Do I have to apply to each of the three scholarships separately?** A. No. One submission on the International Student Service Platform covers all three, and one is awarded in the end."),
            _p("**Q. How do I apply for the Chinese Government Scholarship High Level Graduate Program?** A. In the CSC system (campuschina.org) choose Type B and enter agency code 10001, submitting by 24:00 on 18 March 2027. The system accepts one major only, and the pre-admission document is the Scholarship Application Certificate downloaded from the application result query page after 25 February."),
            _p("**Q. Is there an age limit?** A. Under 35 (master's) and under 40 (doctoral) at entry. Both the High Level Graduate Program and the Beijing Municipal Government Scholarship state this rule."),
            _p("**Q. Can I hold another scholarship at the same time?** A. No. Applicants who already hold another scholarship set up by a Chinese government at any level, a social organisation or a university cannot apply (one-off incentives excepted). The Beijing Municipal Government Scholarship applies only to regular fee-charging programmes."),
            _p("**Q. Does the scholarship cover all tuition?** A. The High Level Graduate Program waives all or part of tuition; on some projects the scholarship does not cover the full tuition and the recipient pays the difference. The Peking University scholarship and the Beijing municipal scholarship may also be full or partial."),
            _p("**Q. What if I cannot provide the examination form or police record?** A. Upload the Physical Examination Statement and the Statement on No Criminal Record attached to the announcement instead. Both must be signed by the applicant and replace the form and police record in the CSC system. The examination form and police record must be obtained within six months."),
            _p("**Q. When is the result announced, and can I keep the scholarship next year?** A. The final result is sent by email in June 2027. Recipients must pass the annual review each year to continue receiving the scholarship in the next academic year."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/311", "label_zh": "다음 카페 요강 글 (V6Iw/311)", "label_en": "Cafe post (V6Iw/311)", "kind": "cafe"},
    ],
}


PAGES = [PKU_GRAD_SCHOLARSHIP]
