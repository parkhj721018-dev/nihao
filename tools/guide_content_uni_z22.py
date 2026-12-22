# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-17 09시 동기화분 추가 2편

- 北京化工大学 2027 국제학생 학부 — 카페 Oul3/984 (2026. 12. 16 23:54 공개 발행, 12-22 20:30 확장판 Oul3/1048 로 링크 갱신)
- 南京大学 2027 봄 장기 중국어 연수 — 카페 7jVm/142 (2026. 12. 17 08:27 공개 발행)

근거
北京化工大学 国际教育学院
  https://apply.buct.edu.cn/15426/list.htm (2027-2028 학부 신청 페이지)
  https://engineer.buct.edu.cn/2026/1118/c10611a224545/page.htm (중불 엘리트 공정 2027 简章, 2026-11-06)
  「2027 国际学生本科生招生简章」PDF (school brochure, 2026-11 — 전공·CSCA 과목표)
南京大学 海外教育学院
  https://hwxy.nju.edu.cn/lxnd/zsxx/hyxx/zqhyjx/index.html (长期汉语进修, 2026-10-26)

원문에 있는 값만 실었고, 학교 직통 연락처와 유학원 배제 문구는 넣지 않았다.
"""

PAGES = [

# ────────────────────────────────────────────── 北京化工大学 2027 학부
{
    "slug": "buct-undergrad-2027",
    "cat": "undergrad",
    "order": 65,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3/1048",
    "checked": "2026. 12. 22",
    "title_zh": "北京化工大学 2027 国际学生本科 — 英文授课 7 个专业，2027 年 6 月 30 日截止",
    "title_en": "Beijing University of Chemical Technology 2027 international bachelor's — seven programmes in English, closing 30 June 2027",
    "crumb_zh": "北京化工大学 本科（2027 年）",
    "crumb_en": "Beijing University of Chemical Technology (bachelor's, 2027)",
    "eyebrow_zh": "英文 7·法文 1·中文 47 个专业 / 学费 20,000 元一年 / 6 月 30 日截止 / CSCA 选考科目按专业",
    "eyebrow_en": "SEVEN IN ENGLISH, ONE IN FRENCH, 47 IN CHINESE / 20,000 RMB A YEAR / CLOSING 30 JUNE / CSCA ELECTIVES BY MAJOR",
    "h1_zh": "北京化工大学 2027 年国际学生本科",
    "h1_en": "Beijing University of Chemical Technology: 2027 bachelor's programmes for international students",
    "sub_zh": "北京 · 1958 年建校 · 教育部直属「双一流」· 朝阳·昌平两个校区 · 化学·材料·工程 ESI 全球前 1‰",
    "sub_en": "Beijing · founded 1958 · Double First-Class university under the Ministry of Education · Chaoyang and Changping campuses · chemistry, materials and engineering in the ESI global top 0.1%",
    "desc_zh": "北京化工大学 2027 年国际学生本科 2027 年 6 月 30 日截止，英文授课 7 个专业、法文授课 1 个（中法精英班）、中文授课 47 个专业。学费一律 20,000 元一年，中法双语双学位项目 49,750 元。中文授课要 HSK 4 级 180 分与 CSCA 专业中文，英文授课要雅思 6.0 或托福 85，法语授课要 B2；CSCA 选考科目按专业定，多数为数学·化学。年龄 18~25 岁。",
    "desc_en": "Beijing University of Chemical Technology closes 2027 international undergraduate applications on 30 June 2027, with seven programmes in English, one in French and 47 in Chinese. Tuition is 20,000 RMB a year, or 49,750 for the joint dual-degree programme. Chinese-taught routes need HSK 4 at 180 plus CSCA subject Chinese; English-taught routes need IELTS 6.0 or TOEFL 85, French-taught B2. CSCA electives follow the major, mostly mathematics and chemistry. Applicants must be 18 to 25.",
    "lead_zh": "一所学校里有**三条语言线**：英文授课 **7 个专业**，中法精英班（**法文+英文**）1 个，中文授课 47 个专业。语言门槛随授课语言而变，但 **CSCA 全部申请人都要交**，选考科目由专业定（多数为**数学·化学**，计算机·机械·信息为**数学·物理**）。截止 **2027 年 6 月 30 日**，CSC A 类为 **2027 年 4 月 30 日**。学费一年 **20,000 元**，但**双人间宿舍一年 21,600 元**，住宿比学费更重。",
    "lead_en": "One university with **three language tracks**: **seven programmes in English**, one Sino-French elite programme **taught in French and English**, and 47 in Chinese. Entry conditions split by language, but **everyone sits the CSCA**, whose electives the major decides — mostly **mathematics and chemistry**, with **mathematics and physics** for computer, mechanical and information routes. The deadline is **30 June 2027**, with CSC Type A closing on **30 April 2027**. Tuition is **20,000 RMB a year**, yet a **twin room costs 21,600 RMB a year**, so housing outweighs tuition.",
    "tags_zh": ["截至 2027. 06. 30", "英文 7·法文 1·中文 47", "学费 2 万·宿舍 2.16 万"],
    "tags_en": ["Closes 30 June 2027", "Seven in English, one in French", "Tuition 20,000, housing 21,600"],
    "facts_zh": [
        ("学校", "**北京化工大学** · **1958 年**建校 · 教育部直属「**双一流**」高校 · **朝阳**与**昌平**两个校区 · 化学·材料科学·工程进入 **ESI 全球前 1‰**"),
        ("申请截止", "**2027 年 6 月 30 日**（全部专业）· **中国政府奖学金 A 类 2027 年 4 月 30 日**"),
        ("招生专业", "**英文授课 7 个**：化学工程与工艺 · 高分子材料与工程 · 计算机科学与技术 · 化学 · 生物工程 · 化学与制药工程（中法精英班，法文+英文）· 国际经济发展合作+高分子材料（UIBE+BUCT 双学位）· **中文授课 47 个专业**，分布于化学工程·材料·机电·信息·经济管理·化学·数理·文法·生命·艺术设计 10 个学院"),
        ("申请资格", "**高中毕业或以上**、可申请大学 · **18~25 周岁**（未满 18 岁须提交在北京的监护人材料）· 持有效因私护照的非中国籍公民 · 华裔按教育部**教外函〔2020〕12 号**"),
        ("语言 · 中文授课", "**HSK 4 级 180 分以上** + **CSCA 专业中文成绩**"),
        ("语言 · 英文授课", "**IELTS 6.0 或 TOEFL 85 以上**，或学校认定的同等证明 · 英语为母语者免交"),
        ("语言 · 法文授课", "**法语 B2 证明**，或学校认定的同等证明 · 法语为母语者免交"),
        ("CSCA", "**全部申请人须提交 CSCA 成绩** · 英文与中文授课按专业指定选考科目：化学工程·高分子·化学·生物工程·化学制药·双学位 = **数学·化学**，计算机 = **数学·物理**；中文授课理工多为**理科中文·数学·化学（或物理）**，经济·文法·艺术为**文科中文·数学**"),
        ("学费", "**20,000 元/年**（普通专业）· **49,750 元**（UIBE+BUCT 双学位项目）"),
        ("其他费用", "**报名费 500 元**（双学位 660 元）· **保险 800 元/年** · **居留许可 400 元/年**（出入境管理部门收取）· **宿舍：朝阳 2 人间 21,600 元/学年 · 昌平 2 人间 21,600 元 · 昌平 1 人间 25,200 元**"),
        ("申请材料", "**个人简历与学习计划**（学校模板）· 护照照片页与中国签证页（如有）· **高中成绩单（公证，中文或英文）** · **高中毕业证（公证）** · 语言成绩 · **CSCA 选考科目成绩** · **外国人体格检查表** · **无犯罪记录证明** · 未满 18 岁另交北京监护人公证材料"),
        ("流程与缴费", "在线注册 → 初审 → **缴纳报名费** → CSCA 考试 → **综合面试（线上）** → 预录取通知 → 正式录取通知书与 **JW201/JW202** · 报名费与学费定金以**银行转账、人民币**缴纳，缴纳后不退"),
    ],
    "facts_en": [
        ("School", "**Beijing University of Chemical Technology**, founded in **1958**, a **Double First-Class** university under the Ministry of Education, with **Chaoyang** and **Changping** campuses; chemistry, materials science and engineering sit in the **ESI global top 0.1%**"),
        ("Deadline", "**30 June 2027** for every programme; the **Chinese Government Scholarship Type A closes 30 April 2027**"),
        ("Programmes", "**Seven in English**: chemical engineering and technology, polymer materials and engineering, computer science and technology, chemistry, bioengineering, chemical and pharmaceutical engineering (the Sino-French elite class, in French and English), and international economic development cooperation with polymer materials (the UIBE+BUCT dual degree). **47 in Chinese**, across ten schools: chemical engineering, materials, mechanical and electrical, information, economics and management, chemistry, mathematics and physics, humanities and law, life sciences, and art and design"),
        ("Eligibility", "**High-school graduate or above** qualified for university entry, **aged 18 to 25** (under 18 needs a guardian's documents in Beijing), a non-Chinese citizen with a valid private passport; applicants of Chinese descent follow Ministry of Education document **JWH〔2020〕12**"),
        ("Chinese-taught language", "**HSK 4 at 180 or above** plus a **CSCA subject Chinese result**"),
        ("English-taught language", "**IELTS 6.0 or TOEFL 85 or above**, or an equivalent the university recognises; native English speakers are exempt"),
        ("French-taught language", "**French at B2**, or an equivalent the university recognises; native French speakers are exempt"),
        ("CSCA", "**Every applicant submits a CSCA result**; the electives follow the major — **mathematics and chemistry** for chemical engineering, polymers, chemistry, bioengineering, chemical-pharmaceutical and the dual degree, **mathematics and physics** for computer science; Chinese-taught science routes usually add **science Chinese**, while economics, humanities, law and art take **humanities Chinese and mathematics**"),
        ("Tuition", "**20,000 RMB a year** for ordinary programmes; **49,750 RMB** for the UIBE+BUCT dual degree"),
        ("Other costs", "**Application fee 500 RMB** (660 for the dual degree), **insurance 800 RMB a year**, **residence permit 400 RMB a year** charged by the immigration authority, and **housing at 21,600 RMB a year for a twin room on either campus, or 25,200 for a single room at Changping**"),
        ("Documents", "**A CV and study plan** on the university's template, the passport data page and any Chinese visa page, **notarised high-school transcripts** in Chinese or English, **a notarised high-school diploma**, the language certificate, **CSCA elective results**, the **Foreigner Physical Examination Form**, a **non-criminal record certificate**, and notarised guardianship papers for a Beijing guardian if under 18"),
        ("Process and payment", "Register online, pass the first review, **pay the application fee**, sit the CSCA, take an **online interview**, receive a preliminary offer, then the admission letter and **JW201/JW202**. Fees and the tuition deposit go by **bank transfer in RMB only** and are not refunded once paid"),
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "英文 7 个、法文 1 个、中文 47 个", "body": [
            ("p", "2027 年本科有三条语言线。**英文授课 7 个专业**：化学工程与工艺、高分子材料与工程、计算机科学与技术、化学、生物工程、化学与制药工程（中法精英班，法文+英文）、国际经济发展合作+高分子材料（UIBE+BUCT 双学位）。**中文授课 47 个专业**分布在化学工程、材料、机电、信息、经济管理、化学、数理、文法、生命、艺术设计十个学院。"),
            ("table", {"head": ["授课语言", "专业", "语言要求", "CSCA 选考"], "rows": [
                ["英文", "化学工程与工艺·高分子·化学·生物工程·化学制药·双学位", "**IELTS 6.0 / TOEFL 85**", "**数学·化学**"],
                ["英文", "计算机科学与技术", "**IELTS 6.0 / TOEFL 85**", "**数学·物理**"],
                ["法文+英文", "化学与制药工程（中法精英班）", "**法语 B2**", "**数学·化学**"],
                ["中文", "化工·材料·化学·生命等理工", "**HSK 4 级 180**", "理科中文·数学·化学"],
                ["中文", "机电·信息·数理", "**HSK 4 级 180**", "理科中文·数学·物理"],
                ["中文", "经济管理·文法·艺术设计", "**HSK 4 级 180**", "文科中文·数学"],
            ]}),
            ("note", "英文授课不要求 HSK，但仍要 CSCA，只是不考专业中文。中文授课则要 HSK 4 级 **180** 加专业中文成绩。"),
        ]},
        {"id": "cost", "label": "COST", "h": "学费 2 万，宿舍 2 万 1,600", "body": [
            ("table", {"head": ["项目", "金额", "备注"], "rows": [
                ["学费 · 普通专业", "**20,000 元/年**", ""],
                ["学费 · 双学位", "**49,750 元**", "UIBE+BUCT"],
                ["报名费", "**500 元**", "双学位 660 元，不退"],
                ["保险", "**800 元/年**", ""],
                ["居留许可", "**400 元/年**", "出入境管理部门收取"],
                ["宿舍 · 朝阳 2 人间", "**21,600 元/学年**", "每人"],
                ["宿舍 · 昌平 2 人间", "**21,600 元/学年**", "每人"],
                ["宿舍 · 昌平 1 人间", "**25,200 元/学年**", ""],
            ]}),
            ("p", "两年间宿舍与两年学费几乎持平：2 人间 4 年共 **86,400 元**，学费 4 年共 **80,000 元**；选 1 人间，住宿 4 年就是 **100,800 元**。"),
            ("note", "报名费和学费定金只收人民币银行转账，缴了不退。外币汇款不予处理。"),
        ]},
        {"id": "apply", "label": "HOW TO APPLY", "h": "8 种材料，线上申请后 5 步走完", "body": [
            ("table", {"head": ["材料", "要求"], "rows": [
                ["1 简历·学习计划", "学校模板（申请系统下载区）"],
                ["2 护照·签证页", "信息页与在华签证页（如有）"],
                ["3 高中成绩单", "**公证**，中文或英文"],
                ["4 高中毕业证", "**公证**，中文或英文"],
                ["5 语言成绩", "HSK 4 级 180 / IELTS 6.0·TOEFL 85 / 法语 B2"],
                ["6 CSCA 成绩", "按专业选考科目"],
                ["7 体格检查表", "学校模板下载"],
                ["8 无犯罪记录", "当地警察机关开具"],
            ]}),
            ("p", "流程是**在线注册并上传 → 初审 → 缴报名费 → 参加 CSCA → 线上综合面试 → 预录取 → 正式录取通知书与 JW201/JW202**。未满 18 岁另交在北京居住的监护人公证材料。"),
            ("note", "CSCA 要等初审通过、缴报名费之后参加，所以笔试与面试之间还要留出考试和出分的时间。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "A 类 4 月 30 日，市·校内奖学金 6 月", "body": [
            ("p", "**中国政府奖学金 A 类**由本国驻华使（领）馆受理，申请时把北京化工大学填为第一志愿，机构编号 **10010**，本科申请人截止 **2027 年 4 月 30 日**。"),
            ("p", "**北京市外国留学生奖学金**与**北京化工大学奖学金**（1 等学费+宿舍·2 等学费·3 等学费一半）按学校公告在 **6 月**申请，按材料评审，名额满时提前关闭。"),
            ("note", "自费窗口（6 月 30 日）和 A 类（4 月 30 日）不是同一条线：走 A 类的人要按 A 类日程先交。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1958 年建校的化工特色「双一流」", "body": [
            ("p", "北京化工大学 **1958 年**建校，是教育部直属「**双一流**」高校，以化学工程、材料、化学与工程见长，化学、材料科学、工程进入 **ESI 全球前 1‰**。学校有**朝阳**与**昌平**两个校区，国际学生的本科与研究生课程由国际教育学院承担。"),
            ("p", "英文与中法双语课程开在化工、材料、信息、化学、生命与国际教育等学院，双学位项目由学校与对外经济贸易大学联合开设。"),
            ("note", "两个校区宿舍价格相同，但上课地点不同；选宿舍前先确认专业在哪个校区上课。"),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "Seven in English, one in French, 47 in Chinese", "body": [
            ("p", "The 2027 intake runs on three language tracks. **Seven programmes are taught in English**: chemical engineering and technology, polymer materials and engineering, computer science and technology, chemistry, bioengineering, chemical and pharmaceutical engineering (the Sino-French elite class, in French and English), and international economic development cooperation with polymer materials (the UIBE+BUCT dual degree). **47 are taught in Chinese**, spread across chemical engineering, materials, mechanical and electrical, information, economics and management, chemistry, mathematics and physics, humanities and law, life sciences, and art and design."),
            ("table", {"head": ["Language", "Programmes", "Requirement", "CSCA electives"], "rows": [
                ["English", "Chemical engineering, polymers, chemistry, bioengineering, chemical-pharmaceutical, dual degree", "**IELTS 6.0 / TOEFL 85**", "**Mathematics and chemistry**"],
                ["English", "Computer science and technology", "**IELTS 6.0 / TOEFL 85**", "**Mathematics and physics**"],
                ["French and English", "Chemical and pharmaceutical engineering (Sino-French elite class)", "**French B2**", "**Mathematics and chemistry**"],
                ["Chinese", "Chemical engineering, materials, chemistry, life sciences and other science routes", "**HSK 4 at 180**", "Science Chinese, mathematics, chemistry"],
                ["Chinese", "Mechanical, information, mathematics and physics", "**HSK 4 at 180**", "Science Chinese, mathematics, physics"],
                ["Chinese", "Economics and management, humanities and law, art and design", "**HSK 4 at 180**", "Humanities Chinese, mathematics"],
            ]}),
            ("note", "English-taught routes skip HSK but still sit the CSCA, without the subject Chinese paper. Chinese-taught routes need HSK 4 at **180** plus a subject Chinese result."),
        ]},
        {"id": "cost", "label": "COST", "h": "20,000 RMB tuition and 21,600 for a room", "body": [
            ("table", {"head": ["Item", "Amount", "Note"], "rows": [
                ["Tuition, ordinary", "**20,000 RMB a year**", ""],
                ["Tuition, dual degree", "**49,750 RMB**", "UIBE+BUCT"],
                ["Application fee", "**500 RMB**", "660 for the dual degree, non-refundable"],
                ["Insurance", "**800 RMB a year**", ""],
                ["Residence permit", "**400 RMB a year**", "Charged by immigration"],
                ["Housing, twin room at Chaoyang", "**21,600 RMB a year**", "Per person"],
                ["Housing, twin room at Changping", "**21,600 RMB a year**", "Per person"],
                ["Housing, single room at Changping", "**25,200 RMB a year**", ""],
            ]}),
            ("p", "Two years of housing nearly equals two years of tuition: a twin room comes to **86,400 RMB** over four years against **80,000** in tuition, and a single room reaches **100,800** over four years."),
            ("note", "The application fee and the tuition deposit are taken only by bank transfer in RMB and are not refunded; foreign-currency remittances are not processed."),
        ]},
        {"id": "apply", "label": "HOW TO APPLY", "h": "Eight documents and five online steps", "body": [
            ("table", {"head": ["Document", "Requirement"], "rows": [
                ["1 CV and study plan", "University template from the application system"],
                ["2 Passport and visa page", "Data page and any Chinese visa page"],
                ["3 High-school transcripts", "**Notarised**, in Chinese or English"],
                ["4 High-school diploma", "**Notarised**, in Chinese or English"],
                ["5 Language result", "HSK 4 at 180, IELTS 6.0 / TOEFL 85, or French B2"],
                ["6 CSCA result", "Electives matching the major"],
                ["7 Physical examination", "University template"],
                ["8 Non-criminal record", "Issued by the local police"],
            ]}),
            ("p", "The order is **register and upload, first review, pay the application fee, sit the CSCA, an online interview, a preliminary offer, then the admission letter and JW201/JW202**. Applicants under 18 add notarised papers for a guardian living in Beijing."),
            ("note", "The CSCA comes after the first review and the fee, so leave time between the written test and the interview for the exam and its results."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Type A closes 30 April, city and campus awards in June", "body": [
            ("p", "**Chinese Government Scholarship Type A** is handled by the Chinese embassy or consulate in the applicant's country, with BUCT named as first choice and agency number **10010**; the undergraduate deadline is **30 April 2027**."),
            ("p", "The **Beijing municipal scholarship for international students** and the **BUCT scholarship** (first prize covers tuition and housing, second tuition, third half of tuition) are applied for in **June** on the university's notice, judged on documents and closed early when places fill."),
            ("note", "The self-funded window (30 June) and Type A (30 April) are different tracks; a Type A applicant has to follow the earlier calendar."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "A chemical engineering Double First-Class university founded in 1958", "body": [
            ("p", "Beijing University of Chemical Technology was founded in **1958** and is a **Double First-Class** university under the Ministry of Education, known for chemical engineering, materials and chemistry, with all three in the **ESI global top 0.1%**. It runs **Chaoyang** and **Changping** campuses, and the School of International Education handles international undergraduate and postgraduate teaching."),
            ("p", "The English and Sino-French tracks sit in chemical engineering, materials, information, chemistry, life sciences and international education, and the dual degree is run jointly with the University of International Business and Economics."),
            ("note", "Both campuses cost the same for housing but are different places to study; confirm which campus your major uses before choosing a room."),
        ]},
    ],
    "sources": [
        {"label_zh": "北京化工大学国际教育学院 — 2027-2028 国际学生本科申请", "label_en": "BUCT School of International Education — 2027-2028 international undergraduate applications", "url": "https://apply.buct.edu.cn/15426/list.htm"},
        {"label_zh": "北京化工大学 — 2027 国际学生本科生招生简章（PDF，2026-11）", "label_en": "BUCT — 2027 admission book for international undergraduates (PDF, November 2026)", "url": "https://www.timeshighereducation.com/cms-academic/sites/default/files/institution_downloads/2026-12/2027Admission%20Book%20for%20International%20PG%20Programs.pdf"},
        {"label_zh": "北京化工大学巴黎居里工程师学院 — 2027 国际学生本科生招生简章（2026-11-06）", "label_en": "BUCT Paris Curie Engineer School — 2027 international undergraduate guide (6 November 2026)", "url": "https://engineer.buct.edu.cn/2026/1118/c10611a224545/page.htm"},
        {"label_zh": "ELIC 留学中国 — 2027 年北京化工大学国际学生本科生招生简章（简章全文转载，2026-12-16）", "label_en": "ELIC Study in China — 2027 BUCT undergraduate prospectus, full-text repost (16 December 2026)", "url": "https://china.elic.com.cn/2026/12/16/2027%e5%b9%b4%e5%8c%97%e4%ba%ac%e5%8c%96%e5%b7%a5%e5%a4%a7%e5%ad%a6%e5%9b%bd%e9%99%85%e5%ad%a6%e7%94%9f%e6%9c%ac%e7%a7%91%e7%94%9f%e6%8b%9b%e7%94%9f%e7%ae%80%e7%ab%a0/"},
        {"kind": "cafe", "label_zh": "韩语原版简章 — 北京化工大学 2027 本科（Oul3/1048）", "label_en": "Daum cafe — BUCT 2027 bachelor's (Korean, Oul3/1048)", "url": "https://cafe.daum.net/nihaoabroad/Oul3/1048"},
    ],
},

# ────────────────────────────────────────────── 南京大学 2027 봄 장기 중국어 연수
{
    "slug": "nju-language-2027",
    "cat": "course",
    "order": 22,
    "ko_url": "https://cafe.daum.net/nihaoabroad/7jVm/142",
    "checked": "2026. 12. 17",
    "title_zh": "南京大学 2027 春季长期汉语进修 — 一学期 10,500 元，2026 年 12 月 25 日截止",
    "title_en": "Nanjing University spring 2027 long-term Chinese course — 10,500 RMB a semester, closing 25 December 2026",
    "crumb_zh": "南京大学 长期汉语进修（2027 春季）",
    "crumb_en": "Nanjing University (Chinese course, spring 2027)",
    "eyebrow_zh": "古楼校区 / 每周 20 学时 / 半年~2 年 / 一学期 10,500 元 / 12 月 25 日截止",
    "eyebrow_en": "GULOU CAMPUS / 20 HOURS A WEEK / SIX MONTHS TO TWO YEARS / 10,500 RMB A SEMESTER / CLOSING 25 DECEMBER",
    "h1_zh": "南京大学 2027 年春季长期汉语进修",
    "h1_en": "Nanjing University: spring 2027 long-term Chinese language course",
    "sub_zh": "南京 · 1902 年三江师范学堂源流 · C9 联盟 · 211·985·双一流 · 古楼校区 · 小班分级教学",
    "sub_en": "Nanjing · tracing back to Sanjiang Normal College in 1902 · C9 League · Project 211 and 985, Double First-Class · Gulou campus · small classes by level",
    "desc_zh": "南京大学海外教育学院 2027 年春季长期汉语进修 2026 年 12 月 25 日截止，春季 10 月 10 日开放，额满提前关闭。一学期学费 10,500 元、一学年 21,000 元，报名费 500 元不退，保险 400 元一学期。学习期限半年到 2 年，每周 20 学时，在南京市区古楼校区上课，18 岁以上、无汉语基础也可申请，只需护照、学历证明和个人陈述三份材料。",
    "desc_en": "Nanjing University's spring 2027 long-term Chinese course closes on 25 December 2026 (the spring window opens on 10 October and shuts early when places fill). Tuition is 10,500 RMB a semester or 21,000 a year, with a 500 RMB fee that is not refunded and 400 RMB insurance a semester. Study runs six months to two years at 20 hours a week on the Gulou campus in central Nanjing; applicants aged 18 or over need only a passport, a diploma and a personal statement, and beginners are accepted.",
    "lead_zh": "材料只有三份（**护照、最高学历证明、个人陈述**），门槛也只有两条（**年满 18 周岁、身体健康**）。零基础也有入门班。要注意的是**名额满了就提前关闭**，所以 12 月 25 日是最后一天，不是宽裕的一天。学费 **一学期 10,500 元、一学年 21,000 元**，报名费 **500 元不退**，保险 **400 元一学期**，上课在南京市区**古楼校区**，每周 **20 学时**。",
    "lead_en": "Only three documents are needed — **a passport, the highest diploma and a personal statement** — and only two conditions — **18 or over and in good health**. Beginners are taken. The catch is that **places close the window early**, so 25 December is the last day rather than a comfortable one. Tuition is **10,500 RMB a semester or 21,000 a year**, the **500 RMB fee is not refunded**, insurance is **400 RMB a semester**, and classes run **20 hours a week** on the **Gulou campus** in central Nanjing.",
    "tags_zh": ["2026. 12. 25 截止", "材料 3 种·零基础可申", "一学期 10,500 元"],
    "tags_en": ["Closes 25 December 2026", "Three documents, beginners welcome", "10,500 RMB a semester"],
    "facts_zh": [
        ("学校", "**南京大学** · **1902 年三江师范学堂**源流，1950 年改为现名 · **C9 联盟**、**211·985·双一流** · 汉语进修由**海外教育学院**承办"),
        ("项目", "**长期汉语进修（非学历）** · 学习期限 **半年 ~ 2 年** · **每周 20 学时** · **南京 古楼校区** · 小班分级教学，修完发**进修证书**"),
        ("申请时间", "**春季学期：2026 年 10 月 10 日 ~ 12 月 25 日**（额满即止）· **秋季学期：2027 年 3 月 10 日 ~ 6 月 25 日**（额满即止）"),
        ("开课", "**每年 2 月、9 月**开学，具体日期见录取通知书"),
        ("申请资格", "**年满 18 周岁** · 身体健康 · 持**有效外国护照** · **无汉语基础可申请**（入学分级测试后进入相应等级）"),
        ("课程", "**语言课**：综合汉语（初·中·高）· 汉语听说 · 汉语写作 · 报刊阅读 · **文化课**：中高级商贸汉语 · 看电影学汉语 · 汉字与中国文化 · 社会热点讨论 · 中国古诗选读 · 简明中国历史 · 中国现当代文学 · **文化体验**：太极拳·茶艺·剪纸 · **中文+菜单式**：中国历史模块·中国当代经贸模块（**分级测试达到高级**方可进入）"),
        ("学费", "**一学期 10,500 元** · **一学年 21,000 元**"),
        ("其他费用", "**报名费 500 元（不退）** · **保险费 400 元/学期** · **教材费按实价**"),
        ("申请材料", "**3 种**：护照信息页（在华者加签证页）· **最高学历证明**（非中英文须附公证或发证单位翻译件）· **个人陈述**（学校模板）"),
        ("录取流程", "在线申请（不收纸质材料）→ **5 个工作日内**初审结果 → 通过者在线缴报名费 → 最终录取（邮件·站内信）→ 录取后 **1 个月内**发电子录取通知书与 **JW202/DQ 表**下载方法"),
        ("签证与体检", "凭录取通知书与 JW202/DQ 表在本国使（领）馆办理 **X 学习签证** · **外国人体格检查表有效期 6 个月**，是入境后申请居留许可的必需文件"),
        ("宿舍", "**古楼 西苑**留学生公寓（上海路金银街 20 号）· **古楼 平仓巷** 1 号 2 栋·3 栋 · **仙林** 21 幢留学生公寓 · **先到先得**，额满即止"),
    ],
    "facts_en": [
        ("School", "**Nanjing University**, tracing back to **Sanjiang Normal College in 1902** and named as it is today in 1950; a **C9 League** university in **Project 211 and 985** and **Double First-Class**, with the Chinese course run by the **Institute for International Students**"),
        ("Programme", "**Long-term Chinese language course (non-degree)**, **six months to two years**, **20 class hours a week**, on the **Gulou campus** in Nanjing, in small classes by level, with a completion certificate"),
        ("Windows", "**Spring: 10 October to 25 December 2026** (closes when full); **autumn: 10 March to 25 June 2027** (closes when full)"),
        ("Start", "Classes begin in **February and September**, with exact dates on the admission letter"),
        ("Eligibility", "**Aged 18 or over**, in good health, holding a **valid foreign passport**; **beginners are accepted** and placed by the level test"),
        ("Curriculum", "**Language**: comprehensive Chinese at elementary, intermediate and advanced level, listening and speaking, writing, newspaper reading. **Culture**: business Chinese at intermediate and advanced level, learning Chinese through film, characters and Chinese culture, discussion of social issues, selected classical poetry, a concise history of China, modern and contemporary Chinese literature. **Experience**: tai chi, tea art, paper cutting. **Chinese plus menu modules**: Chinese history, contemporary Chinese economy and trade, open only to those reaching **advanced level** on the level test"),
        ("Tuition", "**10,500 RMB a semester**, **21,000 RMB a year**"),
        ("Other costs", "**Application fee 500 RMB, non-refundable**; **insurance 400 RMB a semester**; **teaching materials at cost**"),
        ("Documents", "**Three**: the passport data page (with the visa page for applicants already in China), the **highest diploma** (notarised or translated by the issuing body if not in Chinese or English) and a **personal statement** on the university's template"),
        ("How admission works", "Apply online (no paper documents) and get a first review **within five working days**; those who pass pay the fee online and receive the final decision by email and site message; **within a month** of admission the university sends the electronic admission letter and how to download the **JW202/DQ form**"),
        ("Visa and health check", "The admission letter and JW202/DQ form support an **X study visa** at the Chinese embassy or consulate. The **Foreigner Physical Examination Form is valid six months** and is required for the residence permit after arrival"),
        ("Housing", "**Gulou Xiyuan** international apartments (20 Jinyin Street, Shanghai Road), **Gulou Pingcangxiang** buildings 2 and 3, and **Xianlin building 21**; allocated **first come, first served** until full"),
    ],
    "secs_zh": [
        {"id": "program", "label": "PROGRAMME", "h": "半年到 2 年，每周 20 学时，古楼校区", "body": [
            ("p", "长期汉语进修是**非学历**课程，学习期限 **半年到 2 年**，**每周 20 学时**，全部在南京市区内的**古楼校区**上课。课程按汉语水平分班：**起点·初级·中级**的语言课，以及给高级水平学生开的**中文+菜单式**课程，小班教学。"),
            ("table", {"head": ["类别", "课程"], "rows": [
                ["语言", "综合汉语（初·中·高）· 汉语听说（初·中·高）· 汉语写作（中·高）· 报刊阅读（中·高）"],
                ["文化", "中级·高级商贸汉语 · 看电影学汉语 · 汉字与中国文化 · 社会热点讨论 · 中国古诗选读 · 简明中国历史 · 中国现当代文学"],
                ["文化体验", "**太极拳 · 茶艺 · 剪纸**"],
                ["中文+菜单式", "**中国历史模块 · 中国当代经贸模块**（分级测试达高级方可进入）"],
            ]}),
            ("p", "此外还有参观南京及周边历史文化景点的文化活动，以及与中国学生交流、汉语朗诵演讲比赛、教学参观等语言实践。"),
            ("note", "课程结束后发**进修证书**，不是学位。以后要报南京大学本科或研究生，得按那条路的条件另外准备。"),
        ]},
        {"id": "schedule", "label": "SCHEDULE", "h": "春季 12 月 25 日，秋季 6 月 25 日，额满即止", "body": [
            ("table", {"head": ["学期", "申请期间", "开学"], "rows": [
                ["春季", "**2026 年 10 月 10 日 ~ 12 月 25 日**", "2 月"],
                ["秋季", "**2027 年 3 月 10 日 ~ 6 月 25 日**", "9 月"],
            ]}),
            ("p", "两个窗口都是**额满为止**，名额满了系统提前关闭。2027 年春季的 12 月 25 日是最后一天，不是安稳的日子。"),
            ("note", "提交后 **5 个工作日**内出初审结果；通过初审并缴报名费后才进入最终评审，所以别把申请压到 12 月下旬。"),
        ]},
        {"id": "apply", "label": "HOW TO APPLY", "h": "材料 3 种，全部在线提交", "body": [
            ("table", {"head": ["材料", "要求"], "rows": [
                ["1 护照信息页", "在华者加中国签证页"],
                ["2 最高学历证明", "非中英文须附公证或发证单位翻译件"],
                ["3 个人陈述", "学校提供模板"],
            ]}),
            ("p", "申请**只走在线系统**，不收纸质材料。流程是：提交申请 → 5 个工作日内初审 → 通过者在线缴 **500 元报名费** → 邮件与站内信通知最终录取 → 录取后 1 个月内发电子录取通知书与 **JW202/DQ 表**下载方法。"),
            ("p", "被录取人凭录取通知书与 JW202/DQ 表在本国中国使（领）馆办理 **X 学习签证**，并在规定时间带 **外国人体格检查表原件**到校报到。"),
            ("note", "体格检查表**只有 6 个月有效**，又是入境后办居留许可的必需文件；体检时间要卡在入境前，不能太早。"),
        ]},
        {"id": "cost", "label": "COST", "h": "一学期 10,500 元，报名费 500 元不退", "body": [
            ("table", {"head": ["项目", "一学期", "一学年"], "rows": [
                ["学费", "**10,500 元**", "**21,000 元**"],
                ["报名费", "**500 元（不退）**", "500 元（不退）"],
                ["保险", "**400 元**", "800 元"],
                ["教材", "按实价", "按实价"],
            ]}),
            ("p", "签证费与体检费不含在学费里。宿舍费另计，按学校住宿信息与房型结算。"),
            ("note", "一年下来学费与保险合计 21,800 元，加报名费与教材；生活费和住宿按南京行情另算。"),
        ]},
        {"id": "housing", "label": "HOUSING", "h": "宿舍三处，先到先得", "body": [
            ("p", "学校安排的留学生宿舍有三处：**古楼西苑**留学生公寓（上海路金银街 20 号）、**古楼平仓巷** 1 号 2 栋·3 栋、**仙林校区 21 幢**留学生公寓。三处都按申请顺序分配，名额满了就关。"),
            ("p", "上课在古楼校区，所以古楼的两处通勤更方便；仙林校区在不同校区，往返要花时间。"),
            ("note", "宿舍**不保证**。没分到校内床位时，要提前准备学校周边的租房方案。"),
        ]},
        {"id": "school", "label": "SCHOOL & CITY", "h": "1902 年三江师范学堂源流，C9 联盟", "body": [
            ("p", "南京大学源自 **1902 年三江师范学堂**，1950 年改用现名，是 **C9 联盟**成员，并列入 **211·985·双一流**。汉语进修由**海外教育学院**承办。"),
            ("p", "南京是江苏省会，从上海坐高铁一个多小时；市内高校集中，学汉语的同时了解其他学校的信息也方便。"),
            ("note", "南京大学的学位课程与语言进修是两条线，语言进修结业后要报学位，得单独满足那个课程的入学条件。"),
        ]},
    ],
    "secs_en": [
        {"id": "program", "label": "PROGRAMME", "h": "Six months to two years, 20 hours a week, Gulou campus", "body": [
            ("p", "The long-term course is **non-degree**, running **six months to two years** at **20 class hours a week**, all on the **Gulou campus** in central Nanjing. Classes are levelled — language courses at **beginner, elementary and intermediate** level, plus **Chinese plus menu** modules for advanced students — and taught in small groups."),
            ("table", {"head": ["Group", "Courses"], "rows": [
                ["Language", "Comprehensive Chinese (elementary, intermediate, advanced), listening and speaking, writing, newspaper reading"],
                ["Culture", "Intermediate and advanced business Chinese, Chinese through film, characters and culture, discussion of social issues, classical poetry, a concise history of China, modern and contemporary literature"],
                ["Experience", "**Tai chi, tea art, paper cutting**"],
                ["Chinese plus menu", "**Chinese history module, contemporary Chinese economy and trade module** (advanced level on the test required)"],
            ]}),
            ("p", "Cultural visits around Nanjing and language practice — exchanges with Chinese students, recitation and speech contests, teaching visits — sit alongside the classes."),
            ("note", "The course ends with a **completion certificate**, not a degree. A later application to an NJU degree follows that programme's own requirements."),
        ]},
        {"id": "schedule", "label": "SCHEDULE", "h": "Spring closes 25 December, autumn 25 June, while places last", "body": [
            ("table", {"head": ["Semester", "Window", "Start"], "rows": [
                ["Spring", "**10 October to 25 December 2026**", "February"],
                ["Autumn", "**10 March to 25 June 2027**", "September"],
            ]}),
            ("p", "Both windows **close when the quota fills**, and the system shuts early once it does. For spring 2027, 25 December is the last day rather than a comfortable one."),
            ("note", "The first review comes **within five working days**, and the final decision only follows payment of the fee, so do not leave the application to late December."),
        ]},
        {"id": "apply", "label": "HOW TO APPLY", "h": "Three documents, entirely online", "body": [
            ("table", {"head": ["Document", "Requirement"], "rows": [
                ["1 Passport data page", "Plus the Chinese visa page if already in China"],
                ["2 Highest diploma", "Notarised or translated by the issuing body if not in Chinese or English"],
                ["3 Personal statement", "University template"],
            ]}),
            ("p", "Applications go through the **online system only**, with no paper copies. The order is: submit, first review within five working days, pay the **500 RMB fee**, final decision by email and site message, then within a month the electronic admission letter and how to download the **JW202/DQ form**."),
            ("p", "Admitted students apply for an **X study visa** at the Chinese embassy or consulate with the letter and the form, and register with the **original Foreigner Physical Examination Form**."),
            ("note", "The health form is **valid only six months** and is required for the residence permit after arrival, so time the examination close to departure."),
        ]},
        {"id": "cost", "label": "COST", "h": "10,500 RMB a semester and a 500 RMB fee", "body": [
            ("table", {"head": ["Item", "One semester", "One year"], "rows": [
                ["Tuition", "**10,500 RMB**", "**21,000 RMB**"],
                ["Application fee", "**500 RMB, non-refundable**", "500 RMB"],
                ["Insurance", "**400 RMB**", "800 RMB"],
                ["Materials", "At cost", "At cost"],
            ]}),
            ("p", "Visa and medical examination costs are outside tuition, and housing is charged separately by room type."),
            ("note", "A year comes to 21,800 RMB in tuition and insurance before the fee and materials, with housing and living costs on top."),
        ]},
        {"id": "housing", "label": "HOUSING", "h": "Three residences, first come", "body": [
            ("p", "The university offers three international residences: **Gulou Xiyuan** apartments at 20 Jinyin Street, **Gulou Pingcangxiang** buildings 2 and 3, and **building 21 on the Xianlin campus**. All are allocated in application order and close when full."),
            ("p", "Classes are on the Gulou campus, so the two Gulou residences commute better; Xianlin is a separate campus with travel time attached."),
            ("note", "A room is **not guaranteed**. Have an off-campus plan ready in case no bed is assigned."),
        ]},
        {"id": "school", "label": "SCHOOL & CITY", "h": "From Sanjiang Normal College in 1902, a C9 university", "body": [
            ("p", "Nanjing University traces back to **Sanjiang Normal College in 1902**, took its present name in 1950, belongs to the **C9 League** and sits in **Project 211 and 985** and **Double First-Class**. The **Institute for International Students** runs the Chinese course."),
            ("p", "Nanjing is the capital of Jiangsu, a little over an hour from Shanghai by high-speed rail, and its universities are clustered, which helps a language student gather information about other schools."),
            ("note", "The language course and the university's degree programmes are separate tracks; a degree application afterwards has to meet that programme's conditions."),
        ]},
    ],
    "sources": [
        {"label_zh": "南京大学海外教育学院 — 长期汉语进修（2026-10-26）", "label_en": "Nanjing University Institute for International Students — long-term Chinese language course (26 October 2026)", "url": "https://hwxy.nju.edu.cn/lxnd/zsxx/hyxx/zqhyjx/index.html"},
        {"kind": "cafe", "label_zh": "韩语原版简章 — 南京大学 2027 春季长期汉语进修", "label_en": "Daum cafe — Nanjing University spring 2027 Chinese course (Korean)", "url": "https://cafe.daum.net/nihaoabroad/7jVm/142"},
    ],
},

]
