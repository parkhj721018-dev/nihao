# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2027-01-02 09:00 동기화분 (2027 중국 명문대 본과 87개교 핵심 요약)

- 2027 中国名校本科 87 校总览（代表 12 校）— 카페 V6Iw/312 (undergrad, overview)

원문(카페 공개 글 본문 + 같은 글에 첨부된 87개교 엑셀 표)에 있는 값만 실었고,
학교 직통 연락처(전화·메일)와 지원 URL 은 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


def _l(items):
    return ["list", items]


def _o(items):
    return ["ol", items]


# ────────────────────────────────────────────── 2027 中国名校本科 87 校总览
UNDERGRAD_OVERVIEW = {
    "slug": "undergrad-2027-overview",
    "cat": "undergrad",
    "order": 0,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/312",
    "checked": "2027. 01. 02",
    "title_zh": "2027 中国名校本科 87 校总览 — 报名费 400~830 元、个人陈述 60 校、推荐信 32 校，代表 12 校截止日对比",
    "title_en": "2027 bachelor's admissions at 87 Chinese universities — application fees, deadlines, personal statements and references, with 12 key universities compared",
    "crumb_zh": "2027 名校本科 87 校总览",
    "crumb_en": "2027 bachelor's admissions — 87 universities at a glance",
    "eyebrow_zh": "2027 中国名校本科 · 985 工程 35 校 · 211 工程 41 校 · 双一流 11 校 / 87 校招生简章对照 · 报名费 400~830 元（79 校标注金额）· 个人陈述 60 校（69%）· 推荐信 32 校（37%）· CSCA 87 校全部查看 / 代表 12 校 — 北京大学 · 北京大学医学部 · 清华大学 · 复旦大学 · 上海交通大学 · 浙江大学 · 南京大学 · 中国人民大学 · 北京师范大学 · 北京航空航天大学 · 上海财经大学 · 武汉大学 / 最早截止 上海交通大学 2027-01-05（第 1 批）· 北京大学 2027-02-19 · 南京大学 2027-05-15 · 北京航空航天大学 2027-05-30 · 武汉大学 2027-06-15",
    "eyebrow_en": "CHINA · 2027 BACHELOR'S · 87 UNIVERSITIES (35 PROJECT 985 · 41 PROJECT 211 · 11 DOUBLE FIRST-CLASS) / APPLICATION FEE ¥400–830 AT 79 SCHOOLS · PERSONAL STATEMENT 60 SCHOOLS (69%) · REFERENCE 32 SCHOOLS (37%) · CSCA CHECKED AT ALL 87 / 12 UNIVERSITIES COMPARED — PEKING UNIVERSITY · PKU HEALTH SCIENCE CENTER · TSINGHUA · FUDAN · SHANGHAI JIAO TONG · ZHEJIANG · NANJING · RENMIN · BEIJING NORMAL · BEIHANG · SUFE · WUHAN / EARLIEST DEADLINE SHANGHAI JIAO TONG 5 JANUARY 2027 (ROUND 1) · PEKING 19 FEBRUARY · NANJING 15 MAY · BEIHANG 30 MAY · WUHAN 15 JUNE",
    "h1_zh": "2027 中国名校本科 87 校总览 — 报名费·截止日·个人陈述·推荐信",
    "h1_en": "2027 bachelor's admissions across 87 Chinese universities — fees, deadlines, personal statements and references",
    "sub_zh": "985 35 校 · 211 41 校 · 双一流 11 校 · 代表 12 校对比 · 报名费 400~830 元 · 个人陈述 60 校 · 推荐信 32 校 · CSCA 87 校 · 通用材料 7 项",
    "sub_en": "35 Project 985 · 41 Project 211 · 11 Double First-Class · 12 universities compared · fee ¥400–830 · personal statement at 60 schools · reference at 32 · CSCA at all 87 · seven common documents",
    "desc_zh": "2027 年中国名校本科 87 校招生简章对照：报名费 400~830 元（500 元 23 校、400 元 22 校、800 元 15 校），个人陈述 60 校、推荐信 32 校要求，CSCA 87 校全部查看。代表 12 校（北京大学、北京大学医学部、清华大学、复旦大学、上海交通大学、浙江大学、南京大学、中国人民大学、北京师范大学、北京航空航天大学、上海财经大学、武汉大学）的报名费、截止日、个人陈述和推荐信对比，以及 7 项通用材料。",
    "desc_en": "2027 bachelor's admissions at 87 Chinese universities compared: application fees ¥400–830 (¥500 at 23 schools, ¥420 at 2, ¥800 at 15), a personal statement at 60 schools, a reference at 32, and CSCA checked at all 87. Twelve key universities are compared on fees, deadlines, personal statements and references, with the seven common documents.",
    "lead_zh": "**2027 年中国名校本科 87 校（985 工程 35 校、211 工程 41 校、双一流 11 校）** 的招生简章逐校对照。87 校的 **报名费在 400~830 元** 之间（79 校标注金额，1 校不收，7 校未列金额），**个人陈述或学习计划 60 校（69%）要求**，**推荐信 32 校（37%）必需**，**CSCA 成绩 87 校全部查看**，其中 67 校写明「全体考生」。**最早截止的是上海交通大学 2027 年 1 月 5 日（第 1 批）**。本页先看 87 校的三个数字，再对照 **代表 12 校** 的报名费、截止日、个人陈述和推荐信，最后列出本科必备材料 7 项。87 校完整表（报名费·截止日·14 项材料）在社区帖的 Excel 附件里。",
    "lead_en": "**A school-by-school reading of the 2027 bachelor's admissions guides at 87 Chinese universities (35 Project 985, 41 Project 211, 11 Double First-Class).** Application fees range from **¥400 to ¥830** (stated by 79 schools; one charges none and seven leave the amount unlisted). **60 schools (69%) ask for a personal statement or study plan**, **32 schools (37%) require a reference**, and **CSCA scores are checked at all 87 schools**, with 67 stating that every applicant must sit the test. **The earliest deadline is Shanghai Jiao Tong University on 5 January 2027 (round 1).** This page first gives the three numbers across the 87 schools, then compares **12 representative universities** on fees, deadlines, personal statements and references, and closes with the seven documents a bachelor's applicant needs. The full 87-school table (fees, deadlines and 14 documents) is in the Excel attachment on our community post.",
    "tags_zh": [
        "2027 年 9 月入学 · 中国名校本科 87 校（985 35 校 · 211 41 校 · 双一流 11 校）",
        "报名费 400~830 元 · 500 元 23 校 · 400 元 22 校 · 800 元 15 校 · 最高 上海财经大学 830 元 · 福州大学不收 · 7 校未列金额",
        "个人陈述·学习计划 60 校（69%）要求 · 27 校不要求",
        "推荐信 32 校（37%）必需 · 5 校选交 · 50 校不要求",
        "CSCA 87 校全部查看 · 67 校写明「全体考生」· 考试科目与语言按专业不同",
        "HSK 86 校查看 · 只有南方科技大学不看 HSK（34 个专业全部英文授课）",
        "最早截止 — 上海交通大学 2027-01-05（第 1 批）· 北京大学 2027-02-19 · 北京大学医学部·复旦大学 2027-02-26 · 清华大学·浙江大学 2027-02-28",
        "代表 12 校 — 北京大学 · 北京大学医学部 · 清华大学 · 复旦大学 · 上海交通大学 · 浙江大学 · 南京大学 · 中国人民大学 · 北京师范大学 · 北京航空航天大学 · 上海财经大学 · 武汉大学",
        "同样是 985，材料也不同 — 北京大学医学部·北京航空航天大学不要个人陈述和推荐信；清华大学·上海交通大学·浙江大学两样都要",
        "报名费缴纳时点 — 南京大学材料审核通过后 · 天津大学录取后 · 北京大学医学部面试前",
        "本科必备材料 7 项 — 护照 · 高中毕业证和成绩单 · HSK · CSCA · 个人陈述和推荐信 · 体检和无犯罪记录 · 经济证明",
    ],
    "tags_en": [
        "September 2027 entry · 87 Chinese universities (35 Project 985 · 41 Project 211 · 11 Double First-Class)",
        "Application fee ¥400–830 · ¥500 at 23 schools · ¥400 at 22 · ¥800 at 15 · highest SUFE ¥830 · Fuzhou University charges none · 7 schools unlisted",
        "Personal statement or study plan required at 60 schools (69%) · 27 do not ask",
        "Reference letter required at 32 schools (37%) · optional at 5 · not required at 50",
        "CSCA checked at all 87 schools · 67 state every applicant must sit it · subjects and test language vary by major",
        "HSK checked at 86 schools · only SUSTech does not ask (all 34 majors taught in English)",
        "Earliest deadline — Shanghai Jiao Tong 5 January 2027 (round 1) · Peking 19 February · PKU Health Science Center and Fudan 26 February · Tsinghua and Zhejiang 28 February",
        "12 universities compared — Peking · PKU Health Science Center · Tsinghua · Fudan · Shanghai Jiao Tong · Zhejiang · Nanjing · Renmin · Beijing Normal · Beihang · SUFE · Wuhan",
        "Even among Project 985 schools the paperwork differs — PKU Health Science Center and Beihang ask for neither a personal statement nor a reference; Tsinghua, Shanghai Jiao Tong and Zhejiang require both",
        "When the fee is paid — Nanjing after documents pass review · Tianjin after admission · PKU Health Science Center before the interview",
        "Seven common documents — passport · high school certificate and transcripts · HSK · CSCA · personal statement and reference · medical check and police record · financial proof",
    ],
    "facts_zh": [
        ("对象", "**2027 中国名校本科 87 校** — 985 工程 35 校 · 211 工程 41 校（含 211·双一流 2 校）· 双一流 11 校 · 2027 年 9 月入学"),
        ("报名费", "**400~830 元**（79 校标注金额）· 500 元 23 校 · 400 元 22 校 · 800 元 15 校 · 最高 上海财经大学 830 元 · 福州大学不收 · 7 校未列金额"),
        ("个人陈述", "**60 校（69%）** 要求个人陈述或学习计划 · 27 校不要求"),
        ("推荐信", "**32 校（37%）** 必需 · 5 校选交 · 50 校不要求"),
        ("CSCA", "**87 校全部查看** · 67 校写明「全体考生」· 考试科目与考试语言按专业不同"),
        ("最早截止", "**上海交通大学 2027-01-05 23:59（第 1 批）** · 北京大学 02-19 · 北京大学医学部·复旦大学 02-26 · 清华大学·浙江大学 02-28"),
        ("通用材料", "护照 · 高中毕业证和成绩单 · HSK · CSCA · 个人陈述 · 推荐信 · 体检和无犯罪记录 · 经济证明"),
    ],
    "facts_en": [
        ("Scope", "**87 Chinese universities** — 35 Project 985 · 41 Project 211 (including two that are both 211 and Double First-Class) · 11 Double First-Class · September 2027 entry"),
        ("Application fee", "**¥400–830** (stated by 79 schools) · ¥500 at 23 · ¥400 at 22 · ¥800 at 15 · highest SUFE ¥830 · Fuzhou University charges none · 7 schools unlisted"),
        ("Personal statement", "**60 schools (69%)** ask for a personal statement or study plan · 27 do not"),
        ("Reference letter", "**32 schools (37%)** require one · optional at 5 · not required at 50"),
        ("CSCA", "Checked at **all 87 schools** · 67 state every applicant must sit it · subjects and test language vary by major"),
        ("Earliest deadline", "**Shanghai Jiao Tong University, 5 January 2027, 23:59** (round 1) · Peking 19 February · PKU Health Science Center and Fudan 26 February · Tsinghua and Zhejiang 28 February"),
        ("Common documents", "Passport · high school certificate and transcripts · HSK · CSCA · personal statement · reference · medical check and police record · financial proof"),
    ],
    "secs_zh": [
        {"id": "numbers", "label": "NUMBERS", "h": "先看三个数字 — 87 校整体", "body": [
            _p("87 所学校的 2027 年本科招生简章里，家长最先问的三件事——报名费多少、什么时候截止、要不要个人陈述和推荐信——答案各不相同。按 87 校的 2027 年招生简章逐校整理如下。"),
            _t(["项目", "87 校中", "说明"], [
                ["报名费", "**400~830 元**", "79 校标注金额 · 最高为上海财经大学 830 元"],
                ["报名费不收", "**1 校**", "福州大学（教材费自理）"],
                ["未列金额", "**7 校**", "中国科学技术大学 · 武汉大学 · 南京师范大学 · 湖南师范大学 · 中央美术学院 · 北京体育大学 · 南方科技大学"],
                ["个人陈述·学习计划", "**60 校（69%）**", "27 校不要求"],
                ["推荐信", "**32 校（37%）**", "5 校选交（补充材料等）· 50 校不要求"],
                ["CSCA 成绩", "**87 校**", "67 校写明「全体考生」· 其余学校也看 CSCA 成绩"],
                ["HSK 成绩", "**86 校**", "南方科技大学 34 个专业全部英文授课，不看 HSK"],
            ]),
            _p("**报名费的分布**（有金额的 79 校）："),
            _t(["报名费（元）", "校数", "部分学校"], [
                ["400", "22", "北京航空航天大学 · 厦门大学 · 中国农业大学 · 南开大学 · 山东大学 · 西北农林科技大学 · 河海大学 · 江南大学 · 西南交通大学 …"],
                ["420", "2", "电子科技大学 · 华南师范大学"],
                ["450", "1", "华南理工大学"],
                ["500", "23", "南京大学 · 北京师范大学 · 天津大学 · 东北大学 · 哈尔滨工业大学 · 西安交通大学 · 上海大学 · 暨南大学 …"],
                ["600", "13", "同济大学 · 北京理工大学 · 中央民族大学 · 吉林大学 · 四川大学 · 重庆大学 · 西北工业大学 · 中央财经大学 …"],
                ["660", "2", "对外经济贸易大学 · 中国政法大学"],
                ["800", "15", "北京大学 · 北京大学医学部 · 清华大学 · 复旦大学 · 上海交通大学 · 中国人民大学 · 浙江大学 · 华东师范大学 …"],
                ["830", "1", "上海财经大学"],
            ]),
            _n("统计按 87 校 2027 年招生简章整理。报名费与截止日以各校公告为准。"),
        ]},
        {"id": "top12", "label": "TOP 12", "h": "代表 12 校 — 报名费·截止日·个人陈述·推荐信", "body": [
            _p("87 校中，家长和学生最常问的 12 所学校的要点如下。带链接的学校可以打开本站的 2027 年招生简章详情。"),
            _t(["大学", "区分", "报名费", "2027 年截止", "个人陈述", "推荐信"], [
                ["北京大学", "985", "800 元", "2027-02-19（第 2 批 07-09）", "必需", "必需（免笔试·博雅计划）"],
                ["[北京大学医学部](pku-med-undergrad.html)", "985", "800 元", "2027-02-26（第 2 批 03-31）", "无", "无"],
                ["清华大学", "985", "800 元", "2027-02-28", "必需", "必需"],
                ["复旦大学", "985", "800 元", "2027-02-26（第 2 批 04-15）", "必需", "无"],
                ["上海交通大学", "985", "800 元", "2027-01-05（第 3 批 03-31）", "必需", "必需"],
                ["浙江大学", "985", "800 元", "2027-02-28（部分专业 05-31）", "必需", "必需"],
                ["[南京大学](nju-undergrad.html)", "985", "500 元", "2027-05-15", "必需", "必需"],
                ["[中国人民大学](ruc-undergrad-2027.html)", "985", "800 元", "2027-03-31", "必需", "必需"],
                ["[北京师范大学](bnu-undergrad.html)", "985", "500 元", "2027-03-15（纸质 03-31）", "必需", "必需"],
                ["[北京航空航天大学](buaa-undergrad-2027.html)", "985", "400 元", "2027-05-30", "无", "无"],
                ["[上海财经大学](sufe-undergrad.html)", "211·双一流", "830 元", "2027-05-20（奖学金 03-31）", "必需", "选交"],
                ["[武汉大学](whu-undergrad-2027.html)", "985", "未列金额", "2027-06-15（秋季）", "无", "无"],
            ]),
            _p("**同样是 985，材料也不一样。** 北京大学医学部和北京航空航天大学个人陈述和推荐信都不要求；清华大学、上海交通大学、浙江大学两样都要。**报名费的缴纳时点**也不同：南京大学在材料审核通过后、天津大学在录取后、北京大学医学部在面试前缴纳。"),
            _n("※ 以各校 2027 年招生简章为准。「未列金额」指简章未写报名费；「选交」指学校列为补充材料、可自行选择提交。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "本科必备材料 7 项", "body": [
            _p("87 校的要求集中在下面 7 项。学校不同，还会再加公证、有效期和份数的要求。"),
            _o([
                "**护照复印件** — 确认有效期，连同签证和居留许可页一起准备。大部分学校要求有效期到 2028 年 3 月以后。",
                "**高中毕业证和成绩单** — 毕业证明或预毕业证明，以及全学年成绩单；很多学校要求公证本。",
                "**HSK 成绩** — 按专业和授课语言需要 4~6 级，有效期 2 年。",
                "**CSCA 成绩** — 87 校全部查看，考试科目和考试语言按专业不同。",
                "**个人陈述和推荐信** — 个人陈述 60 校、推荐信 32 校必需，其余学校不要求。",
                "**体检和无犯罪记录证明** — 原则上为 6 个月内签发，部分学校可用承诺书代替。",
                "**经济证明** — 银行存款或担保书，各校要求的金额不同。",
            ]),
            _p("**HSK 和 CSCA 的例外。** 86 校看 HSK 成绩，只有南方科技大学不看（34 个专业全部英文授课，要求 IELTS 6.0 / TOEFL 75 / 多邻国 95 以上）。CSCA 则是 87 校全部查看，其中 67 校写明「全体考生」，其余学校也把 CSCA 成绩作为审核材料。"),
        ]},
        {"id": "schools", "label": "87 SCHOOLS", "h": "87 校的构成与完整表", "body": [
            _p("87 校按 **985 工程 35 校、211 工程 41 校（含「211·双一流」2 校）、双一流 11 校** 整理。每一所学校的报名费、截止日、个人陈述、推荐信和 14 项材料，收录在社区帖的 Excel 附件（87 校完整表）里。"),
            _p("本站的「2027 招生简章」目录按学校列出各校的 2027 年招生简章；本页是 87 校的横向对照，各校详细的条件、学费和日程以单独的简章页面为准。"),
            _n("※ 「985」「211」「双一流」是学校的层次分类。本表按 985、211、双一流三个类别共 87 校整理。"),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 5 个问题", "body": [
            _p("**Q. 报名费最高和最低的是哪里？** A. 有金额的 79 校中，最高是上海财经大学 830 元，最低是 400 元（22 校）。福州大学不收报名费（教材费自理）；中国科学技术大学、武汉大学、南京师范大学、湖南师范大学、中央美术学院、北京体育大学、南方科技大学 7 校简章未列金额。"),
            _p("**Q. 不要个人陈述和推荐信的 985 有哪几所？** A. 北京大学医学部、北京航空航天大学、吉林大学、东南大学、武汉大学、中南大学 6 所（中南大学另要求 1 分钟中文自我介绍视频）。87 校中两样都不要求的共 21 校。"),
            _p("**Q. 最早截止的是哪所学校？** A. 上海交通大学第 1 批 2027 年 1 月 5 日 23:59（第 2 批 1 月 6 日~2 月 28 日、第 3 批 3 月 1 日~3 月 31 日）。其后是北京大学 2 月 19 日，北京大学医学部和复旦大学第 1 批 2 月 26 日，清华大学第 2 批和浙江大学 2 月 28 日。"),
            _p("**Q. 有没有不看 HSK 的学校？** A. 只有南方科技大学。34 个专业全部英文授课，不看 HSK，要求 IELTS 6.0、TOEFL 75 或多邻国 95 以上，并提交 500 词英文个人陈述和 2 封推荐信。其余 86 校都看 HSK 成绩（按专业和授课语言 4~6 级）。"),
            _p("**Q. CSCA 一定要考吗？** A. 87 校全部查看 CSCA 成绩，其中 67 校写明「全体考生」。考试科目和考试语言按专业不同，报名前要先查清所报专业的 CSCA 科目。"),
        ]},
    ],
    "secs_en": [
        {"id": "numbers", "label": "NUMBERS", "h": "Three numbers first — the 87 universities together", "body": [
            _p("Across the 2027 bachelor's admissions guides of 87 universities, the three questions parents ask first — how much the application fee is, when applications close, and whether a personal statement and a reference are needed — get different answers at every school. This is the school-by-school tally."),
            _t(["Item", "Among 87 schools", "Notes"], [
                ["Application fee", "**¥400–830**", "Amount stated by 79 schools · highest is SUFE at ¥830"],
                ["No fee", "**1 school**", "Fuzhou University (textbooks at the student's cost)"],
                ["Amount unlisted", "**7 schools**", "USTC · Wuhan · Nanjing Normal · Hunan Normal · Central Academy of Fine Arts · Beijing Sport · SUSTech"],
                ["Personal statement / study plan", "**60 schools (69%)**", "Not asked for at 27"],
                ["Reference letter", "**32 schools (37%)**", "Optional at 5 (supplementary material) · not required at 50"],
                ["CSCA score", "**all 87 schools**", "67 state every applicant must sit it · the rest also look at CSCA scores"],
                ["HSK score", "**86 schools**", "SUSTech teaches all 34 majors in English and does not ask for HSK"],
            ]),
            _p("**How the fees are spread** (the 79 schools that state an amount):"),
            _t(["Fee (¥)", "Schools", "Examples"], [
                ["400", "22", "Beihang · Xiamen · China Agricultural · Nankai · Shandong · Northwest A&F · Hohai · Jiangnan · Southwest Jiaotong …"],
                ["420", "2", "UESTC · South China Normal"],
                ["450", "1", "South China University of Technology"],
                ["500", "23", "Nanjing · Beijing Normal · Tianjin · Northeastern · Harbin Institute of Technology · Xi'an Jiaotong · Shanghai · Jinan …"],
                ["600", "13", "Tongji · Beijing Institute of Technology · Minzu · Jilin · Sichuan · Chongqing · Northwestern Polytechnical · CUFE …"],
                ["660", "2", "UIBE · China University of Political Science and Law"],
                ["800", "15", "Peking · PKU Health Science Center · Tsinghua · Fudan · Shanghai Jiao Tong · Renmin · Zhejiang · East China Normal …"],
                ["830", "1", "Shanghai University of Finance and Economics"],
            ]),
            _n("Tallied from the 2027 admissions guides of the 87 universities; fees and deadlines follow each university's own announcement."),
        ]},
        {"id": "top12", "label": "TOP 12", "h": "12 representative universities — fee, deadline, personal statement, reference", "body": [
            _p("The key points for the 12 universities parents and students ask about most. Linked names open the full 2027 guide on this site."),
            _t(["University", "Tier", "Fee", "2027 deadline", "Personal statement", "Reference"], [
                ["Peking University", "985", "¥800", "19 Feb 2027 (round 2 · 9 Jul)", "Required", "Required (test-exempt · Boya)"],
                ["[PKU Health Science Center](pku-med-undergrad.html)", "985", "¥800", "26 Feb 2027 (round 2 · 31 Mar)", "None", "None"],
                ["Tsinghua University", "985", "¥800", "28 Feb 2027", "Required", "Required"],
                ["Fudan University", "985", "¥800", "26 Feb 2027 (round 2 · 15 Apr)", "Required", "None"],
                ["Shanghai Jiao Tong University", "985", "¥800", "5 Jan 2027 (round 3 · 31 Mar)", "Required", "Required"],
                ["Zhejiang University", "985", "¥800", "28 Feb 2027 (some majors 31 May)", "Required", "Required"],
                ["[Nanjing University](nju-undergrad.html)", "985", "¥500", "15 May 2027", "Required", "Required"],
                ["[Renmin University of China](ruc-undergrad-2027.html)", "985", "¥800", "31 Mar 2027", "Required", "Required"],
                ["[Beijing Normal University](bnu-undergrad.html)", "985", "¥500", "15 Mar 2027 (paper 31 Mar)", "Required", "Required"],
                ["[Beihang University](buaa-undergrad-2027.html)", "985", "¥400", "30 May 2027", "None", "None"],
                ["[Shanghai University of Finance and Economics](sufe-undergrad.html)", "211 · Double First-Class", "¥830", "20 May 2027 (scholarship 31 Mar)", "Required", "Optional"],
                ["[Wuhan University](whu-undergrad-2027.html)", "985", "Unlisted", "15 Jun 2027 (autumn)", "None", "None"],
            ]),
            _p("**Even among Project 985 universities the paperwork differs.** The PKU Health Science Center and Beihang ask for neither a personal statement nor a reference, while Tsinghua, Shanghai Jiao Tong and Zhejiang require both. **When the fee is paid** also varies: Nanjing University after the documents pass review, Tianjin University after admission, and the PKU Health Science Center before the interview."),
            _n("Based on each university's 2027 admissions guide. 'Unlisted' means the guide gives no fee; 'Optional' means the school lists it as supplementary material."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Seven documents every bachelor's applicant needs", "body": [
            _p("Across the 87 schools the requirements come down to the seven items below. Individual schools add notarisation, validity periods and extra copies."),
            _o([
                "**Passport copy** — check the expiry date and include the visa and residence permit pages; most schools want it valid beyond March 2028.",
                "**High school certificate and transcripts** — a diploma or pre-graduation certificate plus transcripts for every year; many schools ask for notarised copies.",
                "**HSK score** — Level 4 to 6 depending on the major and language of instruction, valid for two years.",
                "**CSCA score** — checked at all 87 schools; the subjects and test language depend on the major.",
                "**Personal statement and reference** — a personal statement is required at 60 schools and a reference at 32; the rest do not ask.",
                "**Medical check and police record** — issued within six months as a rule; some schools accept a signed statement instead.",
                "**Financial proof** — a bank balance or a sponsorship letter; the amount differs by school.",
            ]),
            _p("**The HSK and CSCA exceptions.** 86 schools look at HSK; only SUSTech does not (all 34 majors are taught in English, with IELTS 6.0, TOEFL 75 or Duolingo 95 or above). CSCA, by contrast, is checked at all 87 schools: 67 state that every applicant must sit it, and the rest also use the score in review."),
        ]},
        {"id": "schools", "label": "87 SCHOOLS", "h": "How the 87 schools break down, and the full table", "body": [
            _p("The 87 schools are grouped as **35 Project 985, 41 Project 211 (including two that are both 211 and Double First-Class) and 11 Double First-Class**. Each school's fee, deadline, personal statement, reference and 14 documents are collected in the Excel attachment on our community post."),
            _p("Our 2027 admissions guide index lists each university's own guide; this page is the cross-school comparison, and the detailed requirements, tuition and calendar for a school are on its own page."),
            _n("Project 985, Project 211 and Double First-Class are tiers of Chinese universities. This table covers 87 schools under those three headings."),
        ]},
        {"id": "faq", "label": "FAQ", "h": "Five questions asked most often", "body": [
            _p("**Q. Which school charges the most and the least?** A. Among the 79 schools that state an amount, the highest is Shanghai University of Finance and Economics at ¥830 and the lowest is ¥400 (22 schools). Fuzhou University charges no fee (textbooks at the student's cost); USTC, Wuhan, Nanjing Normal, Hunan Normal, Central Academy of Fine Arts, Beijing Sport and SUSTech leave the amount unlisted."),
            _p("**Q. Which Project 985 schools ask for neither a personal statement nor a reference?** A. Six: the PKU Health Science Center, Beihang, Jilin, Southeast, Wuhan and Central South (Central South also asks for a one-minute Chinese self-introduction video). Across all 87 schools, 21 ask for neither."),
            _p("**Q. Which school closes first?** A. Shanghai Jiao Tong University, round 1 on 5 January 2027 at 23:59 (round 2: 6 January–28 February; round 3: 1–31 March). Then Peking University on 19 February, the PKU Health Science Center and Fudan in round 1 on 26 February, and Tsinghua (round 2) and Zhejiang on 28 February."),
            _p("**Q. Is there a school that does not look at HSK?** A. Only SUSTech. All 34 majors are taught in English; it asks for IELTS 6.0, TOEFL 75 or Duolingo 95 and above, plus a 500-word English personal statement and two reference letters. The other 86 schools look at HSK scores (Level 4–6 by major and language of instruction)."),
            _p("**Q. Must I sit CSCA?** A. All 87 schools check CSCA scores, and 67 state that every applicant must sit it. The subjects and test language depend on the major, so check the CSCA subjects for your programme before applying."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/312", "label_zh": "다음 카페 요강 글 (V6Iw/312)", "label_en": "Cafe post (V6Iw/312)", "kind": "cafe"},
    ],
}


PAGES = [UNDERGRAD_OVERVIEW]
