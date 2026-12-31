# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-17 23시 30분 동기화분 2편 (신규)

- 武汉大学 2027 국제학생 학부 — 카페 Oul3/1001 (12-17 22:28 공개 발행)
- 南京大学 2027 석·박사 — 카페 Oul2/857 (12-17 22:24 공개 발행)

같은 회차에 공개된 江南大学 학부(Oul3/1000)·中国海洋大学 어학연수(7jVm/150)는
이미 홈페이지에 2027 페이지(jiangnan-undergrad · ouc-language)가 있어 새 페이지를
만들지 않고 카페 링크만 새 글로 바꿨다.

근거
武汉大学 留学生招生 (2027 国际学生本科招生简章)
  https://admission.whu.edu.cn/
南京大学 外国留学生在线申请
  https://nju.17gz.org/

카페 글과 대조해 원문에 있는 값만 실었다. 유학원(중개) 배제 문구와 학교 직통
연락처(전화·메일)는 넣지 않았다.
"""

PAGES = [

# ────────────────────────────────────────────────────────────── 우한대 학부
{
    "slug": "whu-undergrad-2027",
    "cat": "undergrad",
    "order": 74,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3/1001",
    "checked": "2026. 12. 17",
    "title_zh": "武汉大学 2027 国际本科 — 春季 12 月 30 日·秋季 6 月 15 日截止，CSCA 必考",
    "title_en": "Wuhan University 2027 bachelor's — spring closes 30 December, autumn 15 June, CSCA required",
    "crumb_zh": "武汉大学 本科（2027）",
    "crumb_en": "Wuhan University (bachelor's, 2027)",
    "eyebrow_zh": "武汉 · 1893 年自强学堂 · 985·211·双一流 / HSK 4 级 180 / CSCA 全体考生 / 春季 12 月 30 日·秋季 6 月 15 日",
    "eyebrow_en": "WUHAN · FROM THE ZIQIANG ACADEMY OF 1893 · 985 AND 211 · DOUBLE FIRST-CLASS / HSK 4 AT 180 / CSCA FOR EVERY APPLICANT / 30 DECEMBER AND 15 JUNE",
    "h1_zh": "武汉大学 2027 年国际学生本科",
    "h1_en": "Wuhan University: 2027 bachelor's programmes for international students",
    "sub_zh": "湖北武汉 · 珞珈山校区 · 本科 4~6 年 · 中文授课为主，少量英语授课 · 老少山樱花与老图书馆",
    "sub_en": "Wuhan, Hubei · Luojia Mountain campus · four to six years · mostly Chinese-taught with a few English tracks · cherry avenue and the old library",
    "desc_zh": "武汉大学 2027 年国际学生本科：春季学期申请 2026 年 10 月 20 日至 12 月 30 日，秋季学期 2026 年 10 月 1 日至 2027 年 6 月 15 日。中文授课 HSK 4 级 180 分，英文授课 TOEFL 80 或 IELTS 6.0，全部本科申请者须提交 CSCA 成绩。年龄 18~30 周岁，护照有效期至 2027 年 12 月，经济担保 5,000 美元以上。",
    "desc_en": "Wuhan University takes 2027 international bachelor's applications from 20 October to 30 December 2026 for the spring intake and from 1 October 2026 to 15 June 2027 for autumn. Chinese-taught tracks ask HSK 4 at 180; English-taught tracks take TOEFL 80 or IELTS 6.0, and every bachelor's applicant submits CSCA results. Applicants must be 18 to 30, hold a passport valid to December 2027 and show at least 5,000 US dollars of financial support.",
    "lead_zh": "**两扇门开着**：春季 **12 月 30 日**、秋季 **2027 年 6 月 15 日**。已经拿到 HSK 和 CSCA 的人可以赶春季；材料还差的，按秋季倒排更稳。本科所有申请者都要交 **CSCA**，学校把这分数同时用在入学审查和奖学金评审上。",
    "lead_en": "**Two doors are open**: the spring intake closes on **30 December**, the autumn on **15 June 2027**. Anyone who already holds HSK and CSCA results can still make spring; if documents are unfinished, plan backwards from autumn. Every bachelor's applicant submits **CSCA** results, which the university uses for admission review and scholarship assessment alike.",
    "tags_zh": ["春季 12 月 30 日 · 秋季 6 月 15 日", "HSK 4 级 180 / IELTS 6.0", "CSCA 全体考生必交"],
    "tags_en": ["Spring 30 December, autumn 15 June", "HSK 4 at 180 or IELTS 6.0", "CSCA for every applicant"],
    "facts_zh": [
        ("学校", "**武汉大学** · 1893 年**自强学堂**起源 · 湖北武汉**珞珈山**校区 · **985·211 工程**·世界一流大学建设高校"),
        ("申请时间", "**2027 春季** 2026 年 10 月 20 日 ~ **12 月 30 日** · **2027 秋季** 2026 年 10 月 1 日 ~ **2027 年 6 月 15 日** · 2028 春季从 2027 年 10 月起"),
        ("学制", "本科 **4~6 年** · 多数专业**中文授课**，部分专业英语授课 · 新生注册 **8~9 月**"),
        ("申请资格", "非中国国籍、身心健康 · **2027 年 9 月 1 日为准满 18~30 周岁** · 未满 18 周岁须提交在华监护人保证书"),
        ("语言（中文）", "**新 HSK 4 级 180 分以上** · 母语为汉语或高中全程中文授课者经学校认可可免"),
        ("语言（英文）", "**TOEFL 80 · TOEFL Essentials 8 · IELTS 6.0** 三者之一 · 母语为英语或前一学位全英文授课者可免"),
        ("CSCA", "**本科申请者全体提交** · 学校同时用作**入学审查与奖学金评审**依据 · 9 月入学可参加 2026 年 12 月 19~20 日或 2027 年 1 月 23~24 日场次"),
        ("插班", "**汉语言专业**开放插班 · HSK 4 级 180 + 大学 1 年以上汉语学习 → **2 年级** · HSK 5 级 180 → **3 年级** · 均须通过学校考核"),
        ("材料", "护照（有效期至 **2027 年 12 月**）· 高中毕业证明与全学年成绩单 · 语言成绩 · CSCA 成绩 · **经济担保 5,000 美元以上** · **6 个月内体检表** · 在华学习经历者另交前校在读表现证明"),
        ("国籍要求", "父母一方为中国公民或本人由大陆·香港·澳门·台湾移居取得外国国籍者：外国国籍 **4 年以上** + 最近 4 年（至 2027 年 4 月 30 日）中 **2 年以上在海外实际居住** · 提交退籍证明、入籍证明、2023-04-30~2027-04-30 出入境记录"),
        ("注册与复核", "注册时核对**护照原件·录取通知书·JW202·学生签证** · 条件不符可取消入学资格 · 国籍复核在入学后进行"),
    ],
    "facts_en": [
        ("University", "**Wuhan University** · descended from the **Ziqiang Academy of 1893** · Luojia Mountain campus, Wuhan, Hubei · Project **985 and 211** · Double First-Class"),
        ("Dates", "**Spring 2027**: 20 October to **30 December 2026** · **Autumn 2027**: 1 October 2026 to **15 June 2027** · spring 2028 opens in October 2027"),
        ("Length", "**Four to six years** · most majors **in Chinese**, a few in English · registration in **August and September**"),
        ("Eligibility", "Non-Chinese nationality, healthy · **aged 18 to 30 on 1 September 2027** · applicants under 18 need a guardian guarantee in China"),
        ("Chinese track", "**New HSK 4 at 180 or above** · waived for native speakers or those who did all of high school in Chinese, subject to approval"),
        ("English track", "**TOEFL 80, TOEFL Essentials 8 or IELTS 6.0** · waived for native English speakers or a previous degree taught in English"),
        ("CSCA", "**Required of every bachelor's applicant** · used for **admission review and scholarship assessment** · September entrants can sit the 19–20 December 2026 or 23–24 January 2027 sessions"),
        ("Transfer entry", "**Chinese language majors** accept transfer students · HSK 4 at 180 plus a year of university Chinese enters **year two** · HSK 5 at 180 enters **year three** · both need the school's assessment"),
        ("Documents", "Passport valid to **December 2027** · high-school certificate and full transcripts · language results · CSCA results · **financial guarantee of 5,000 US dollars or more** · **medical report within six months** · a conduct letter if you have studied in China before"),
        ("Nationality rule", "Where a parent is Chinese or the applicant moved from the mainland, Hong Kong, Macao or Taiwan: **four years** of foreign nationality plus **two years actually lived abroad** within the four years to 30 April 2027 · renunciation and naturalisation papers plus entry and exit records from 30 April 2023 to 30 April 2027"),
        ("Registration", "Passport original, admission letter, JW202 and student visa are checked at registration · nationality is re-checked after enrolment"),
    ],
    "secs_zh": [
        {"id": "calendar", "label": "CALENDAR", "h": "春季和秋季，怎么选", "body": [
            ("table", {"head": ["学期", "申请期间", "截止"], "rows": [
                ["2027 春季", "2026-10-20 ~ 12-30", "**12 月 30 日**"],
                ["2027 秋季", "2026-10-01 ~ 2027-06-15", "**2027 年 6 月 15 日**"],
                ["2028 春季", "2027-10 ~ 12", "2027 年 12 月"],
            ]}),
            ("p", "所有日期按**北京时间**。春季已经开放，秋季一直到 2027 年 6 月 15 日。下一轮春季要等 2027 年 10 月，所以现在准备的人只有两条路——**赶 12 月 30 日的春季**，或者**6 月前收尾走秋季**。"),
            ("note", "文件初审通过后由报考学部再审，结果**邮件通知**。注册 8~9 月，材料不齐会卡在注册这一步。"),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 4 级是底线，英语另算", "body": [
            ("table", {"head": ["通道", "提交材料", "免交"], "rows": [
                ["中文授课", "**新 HSK 4 级 180 分以上**", "母语汉语或高中全中文授课（学校认可）"],
                ["英文授课", "**TOEFL 80 · TOEFL Essentials 8 · IELTS 6.0**", "母语英语或前一学位全英文授课"],
            ]}),
            ("p", "中文授课的门槛比多数 985 学校低一档——**HSK 4 级 180 分**就能报，不是 5 级。但**CSCA 是全体必交**，没有例外，这一点要提前排考期。"),
            ("p", "**汉语言专业**可以插班：HSK 4 级 180 分加大学一年以上汉语成绩进 2 年级，HSK 5 级 180 分进 3 年级。两条路都要通过学校考核。"),
        ]},
        {"id": "docs", "label": "DOCUMENTS", "h": "护照、担保、体检三样最花时间", "body": [
            ("list", [
                "**护照** — 有效期要到 **2027 年 12 月**以后，不足就先换发。",
                "**经济担保** — **5,000 美元以上**即可，比不少学校低。",
                "**体检表** — **6 个月内**开具。",
                "**高中材料** — 毕业证明与全学年成绩单，中文或英文；其他语言要附公证翻译。",
                "**CSCA·HSK** — 成绩单在截止日前上传，考期要倒排。",
            ]),
            ("p", "父母一方为中国公民、或本人从大陆·香港·澳门·台湾移居取得外国国籍的，还要多一套**国籍材料**：外国国籍满 4 年、最近 4 年里 2 年以上在海外实际居住，并提交退籍证明、入籍证明和 **2023-04-30~2027-04-30** 的出入境记录。"),
            ("note", "国籍复核在入学后还会再做一次，未通过则取消入学资格。"),
        ]},
    ],
    "secs_en": [
        {"id": "calendar", "label": "CALENDAR", "h": "Spring or autumn", "body": [
            ("table", {"head": ["Intake", "Application window", "Deadline"], "rows": [
                ["Spring 2027", "20 Oct – 30 Dec 2026", "**30 December**"],
                ["Autumn 2027", "1 Oct 2026 – 15 Jun 2027", "**15 June 2027**"],
                ["Spring 2028", "October – December 2027", "December 2027"],
            ]}),
            ("p", "All dates are **Beijing time**. Spring is open now and autumn runs to 15 June 2027. The next spring round waits until October 2027, so there are two routes: make **30 December** for spring, or close everything before June for autumn."),
            ("note", "Files that pass the first check go to the faculty you applied to, and the result arrives **by email**. Registration falls in August and September."),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 4 is the floor; English is separate", "body": [
            ("table", {"head": ["Track", "What you submit", "Waived for"], "rows": [
                ["Chinese-taught", "**New HSK 4 at 180 or above**", "Native speakers; all-Chinese high school, subject to approval"],
                ["English-taught", "**TOEFL 80, TOEFL Essentials 8 or IELTS 6.0**", "Native English speakers; a previous degree in English"],
            ]}),
            ("p", "The Chinese bar sits a notch below most 985 universities: **HSK 4 at 180**, not 5. But **CSCA is required of everyone** with no exception, so book the test session early."),
            ("p", "**Chinese language majors** take transfer students: HSK 4 at 180 plus a year of university Chinese enters year two, HSK 5 at 180 enters year three, and both need the school's assessment."),
        ]},
        {"id": "docs", "label": "DOCUMENTS", "h": "Passport, guarantee, medical report", "body": [
            ("list", [
                "**Passport** — valid to **December 2027** or later; renew it first if not.",
                "**Financial guarantee** — **5,000 US dollars or more**, lower than many universities ask.",
                "**Medical report** — issued **within six months**.",
                "**High-school papers** — certificate and full transcripts in Chinese or English, with notarised translation otherwise.",
                "**CSCA and HSK** — uploaded before the deadline, so work the test dates backwards.",
            ]),
            ("p", "Where a parent is Chinese or the applicant moved from the mainland, Hong Kong, Macao or Taiwan, a **nationality file** follows: four years of foreign nationality, two years actually lived abroad within the last four, plus renunciation and naturalisation papers and entry and exit records for **30 April 2023 to 30 April 2027**."),
            ("note", "Nationality is checked again after enrolment, and failure cancels admission."),
        ]},
    ],
    "sources": [
        {"url": "https://admission.whu.edu.cn/", "label_zh": "武汉大学 留学生招生（2027 国际学生本科招生简章）", "label_en": "Wuhan University international admissions, 2027 bachelor's guide"},
        {"url": "https://cafe.daum.net/nihaoabroad/Oul3/1001", "label_zh": "다음 카페 요강 글 (Oul3/1001)", "label_en": "Cafe post (Oul3/1001)", "kind": "cafe"},
    ],
},

# ────────────────────────────────────────────────────────────── 난징대 석·박사
{
    "slug": "nju-grad-2027",
    "cat": "grad",
    "order": 75,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/299",
    "checked": "2026. 12. 17 / 12. 31",
    "title_zh": "南京大学 2027 硕士·博士（自费）— 3 月 1 日至 5 月 20 日，文科 HSK 5 级",
    "title_en": "Nanjing University 2027 master's and doctoral (self-funded) — 1 March to 20 May, HSK 5 for humanities",
    "crumb_zh": "南京大学 研究生（2027）",
    "crumb_en": "Nanjing University (graduate, 2027)",
    "eyebrow_zh": "南京 · 1902 年三江师范学堂 · 985·211·双一流 / 文科 HSK 5 级·理科 4 级 / 3 月 1 日 ~ 5 月 20 日 / 申请费 600 元",
    "eyebrow_en": "NANJING · FROM THE SANJIANG NORMAL COLLEGE OF 1902 · 985 AND 211 · DOUBLE FIRST-CLASS / HSK 5 FOR HUMANITIES, 4 FOR SCIENCE / 1 MARCH TO 20 MAY / 600 RMB FEE",
    "h1_zh": "南京大学 2027 年国际学生硕士·博士（自费）",
    "h1_en": "Nanjing University: 2027 master's and doctoral programmes for international students",
    "sub_zh": "江苏南京 · 鼓楼·仙林校区 · 硕士 2~3 年·博士 4 年 · 文科 HSK 5 级，理科 HSK 4 级 · 申请费 600 元",
    "sub_en": "Nanjing, Jiangsu · Gulou and Xianlin campuses · two to three years for a master's, four for a doctorate · HSK 5 for humanities, HSK 4 for science · 600 RMB application fee",
    "desc_zh": "南京大学 2027 年 9 月入学国际学生硕士·博士自费招生：网上申请 2027 年 3 月 1 日至 5 月 20 日，申请费 600 元不退。中文授课文科 HSK 5 级 180 分、理科 HSK 4 级 180 分；英文授课 IELTS 6.0 或 TOEFL 85。硕士学费人文社科 25,000 元、理工商科 28,000 元、医学 48,000 元；博士 30,000·35,000·54,000 元。中国政府和奖学金（B 类）另于 1 月 20 日截止。",
    "desc_en": "Nanjing University opens self-funded 2027 graduate applications for September entry from 1 March to 20 May 2027, with a non-refundable 600 RMB fee. Chinese-taught humanities need HSK 5 at 180 and science HSK 4 at 180; English-taught tracks take IELTS 6.0 or TOEFL 85. Master's tuition is 25,000 RMB in humanities, 28,000 in science and business, 48,000 in medicine; doctoral fees are 30,000, 35,000 and 54,000. The Chinese Government Scholarship (Type B) closes earlier, on 20 January.",
    "lead_zh": "两条时间线**同时**要盯：**CSC（B 类）1 月 20 日**，自费 **3 月 1 日 ~ 5 月 20 日**。材料初审 **3 个工作日**内回音，之后由报考学院复审，部分专业加**远程笔试和面试**。结果 **5~6 月**公布。",
    "lead_en": "Two timelines run **at once**: the Chinese Government Scholarship (Type B) closes on **20 January**, self-funded applications run from **1 March to 20 May**. The first document check answers within **three working days**, the faculty then reviews, and some majors add a **remote written test and interview**. Results come in **May and June**.",
    "tags_zh": ["自费 3 月 1 日 ~ 5 月 20 日", "文科 HSK 5 级 / 理科 4 级", "硕士 25,000 元起"],
    "tags_en": ["Self-funded 1 March to 20 May", "HSK 5 humanities, HSK 4 science", "Master's from 25,000 RMB"],
    "facts_zh": [
        ("学校", "**南京大学** · 1902 年**三江师范学堂**起源 · 江苏南京**鼓楼·仙林**校区 · **985·211 工程**·世界一流大学建设高校"),
        ("申请时间", "自费 **2027 年 3 月 1 日 ~ 5 月 20 日** · **9 月入学** · 初审 **3 个工作日**内 · 学院复审 **4~5 月** · 结果 **5~6 月**"),
        ("学制", "硕士 **2~3 年** · 博士 **4 年** · 注册日以录取通知书为准"),
        ("申请资格", "非中国国籍、身心健康 · **满 40 周岁以下** · 硕士需学士学位、博士需硕士学位 · 应届生提交 **2027 年 7 月前可毕业**的预毕业证明"),
        ("语言（中文）", "**文科 HSK 5 级 180 分 · 理科 HSK 4 级 180 分** · 毕业标准：文科 HSK 6 级、理科 HSK 5 级"),
        ("语言（英文）", "**IELTS 6.0 · TOEFL 85（Essentials 9）· Duolingo 100** 三者之一 · 毕业标准 HSK 3 级 180"),
        ("费用", "**申请费 600 元（不退）** · 保险 400 元/学期（学年 800 元）"),
        ("学费（硕士）", "人文社科 **25,000 元** · 理工·商科 **28,000 元** · 医学 **48,000 元** / 年"),
        ("学费（博士）", "人文社科 **30,000 元** · 理工·商科 **35,000 元** · 医学 **54,000 元** / 年 · MBA·MPAcc 按项目总额另收"),
        ("材料", "护照首页 · 学位证与全学年成绩单 · **副教授以上推荐信 2 封**（均须与报考专业相关）· HSK 或英语成绩 · **个人陈述**（1,000 字以上）· **6 个月内体检表** · 博士加硕士论文摘要 · 建筑·城市规划提交作品集 · GRE 可选"),
        ("奖学金（CSC B 类）", "**2027 年 1 月 20 日截止** · 免学费与宿舍 · 硕士 **月 3,000 元**、博士 **月 3,500 元** 生活费 · 每年 3~5 月年审，成绩不达标可中断"),
    ],
    "facts_en": [
        ("University", "**Nanjing University** · descended from the **Sanjiang Normal College of 1902** · Gulou and Xianlin campuses, Nanjing, Jiangsu · Project **985 and 211** · Double First-Class"),
        ("Dates", "Self-funded **1 March to 20 May 2027** · **September entry** · first check within **three working days** · faculty review **April and May** · results **May and June**"),
        ("Length", "Master's **two to three years** · doctorate **four years** · registration date on the admission letter"),
        ("Eligibility", "Non-Chinese nationality, healthy · **under 40** · a bachelor's for a master's, a master's for a doctorate · final-year students submit proof they will graduate **by July 2027**"),
        ("Chinese track", "**Humanities HSK 5 at 180, science HSK 4 at 180** · to graduate: HSK 6 in humanities, HSK 5 in science"),
        ("English track", "**IELTS 6.0, TOEFL 85 (Essentials 9) or Duolingo 100** · to graduate: HSK 3 at 180"),
        ("Fees", "**600 RMB application fee, not refunded** · insurance 400 RMB a term, 800 a year"),
        ("Master's tuition", "Humanities and social sciences **25,000 RMB** · science, engineering and business **28,000** · medicine **48,000** a year"),
        ("Doctoral tuition", "Humanities and social sciences **30,000 RMB** · science, engineering and business **35,000** · medicine **54,000** a year · MBA and MPAcc are charged for the whole programme"),
        ("Documents", "Passport page · degree certificate and full transcripts · **two references from associate professors or above**, both in the field applied for · HSK or English results · **personal statement of 1,000 characters or more** · **medical report within six months** · doctoral applicants add a master's thesis summary · architecture and urban planning add a portfolio · GRE optional"),
        ("CSC Type B", "**Closes 20 January 2027** · tuition and dormitory waived · **3,000 RMB a month** for master's, **3,500** for doctoral students · reviewed every March to May, and the award can stop if grades fall short"),
    ],
    "secs_zh": [
        {"id": "steps", "label": "STEPS", "h": "从申请到入学", "body": [
            ("table", {"head": ["阶段", "时间", "内容"], "rows": [
                ["网上申请", "3 月 1 日 ~ 5 月 20 日", "系统填写与材料上传"],
                ["初审回音", "申请后 3 个工作日", "需补材料要在截止前提交"],
                ["学院复审", "4 月 ~ 5 月", "部分专业远程笔试·面试"],
                ["结果", "5 月 ~ 6 月", "系统与邮件通知"],
            ]}),
            ("p", "申请在**南京大学外国留学生在线系统**提交。递交后 **3 个工作日**内收到初审结果；要求补材料时必须在 **5 月 20 日**前上传，逾期不再受理。**申请费 600 元不退**。"),
            ("note", "录取后 **5~6 月**发录取通知书和 JW202 指引，**9 月**注册。注册时重新核对学位证与成绩单原件。"),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "入学标准和毕业标准不同", "body": [
            ("table", {"head": ["通道", "入学", "毕业"], "rows": [
                ["中文授课", "**文科 HSK 5 级 180 · 理科 HSK 4 级 180**", "文科 HSK 6 级 · 理科 HSK 5 级"],
                ["英文授课", "**IELTS 6.0 · TOEFL 85 · Duolingo 100**", "HSK 3 级 180"],
            ]}),
            ("p", "入学时达不到标准**申请不会被接收**，所以语言成绩先确认。马来西亚、新加坡等地完成 **12 年华文教育**的申请者，可以用高中毕业证代替 HSK。"),
            ("note", "英文授课并不是“只学英文”——毕业时要 HSK 3 级，这一点要提前算进两年或四年的计划。"),
        ]},
        {"id": "money", "label": "MONEY", "h": "学费与 CSC", "body": [
            ("table", {"head": ["课程", "人文·社会", "理工·商科", "医学"], "rows": [
                ["硕士", "**25,000 元**", "**28,000 元**", "**48,000 元**"],
                ["博士", "**30,000 元**", "**35,000 元**", "**54,000 元**"],
            ]}),
            ("p", "学费按**年**计。**CSC B 类** 1 月 20 日截止，比自费早两个月；被录取后免学费与宿舍，硕士月 3,000 元、博士月 3,500 元生活费。两条路可以**同时准备**——先交 CSC，结果不理想再走自费（3 月 1 日起）。"),
            ("note", "推荐信用副教授以上的两封，且都要与报考专业相关；体检表用指定格式，缺项、无照片或无医院盖章都不被承认。"),
        ]},
    ],
    "secs_en": [
        {"id": "steps", "label": "STEPS", "h": "From application to enrolment", "body": [
            ("table", {"head": ["Stage", "When", "What"], "rows": [
                ["Online application", "1 March to 20 May", "Form and document upload"],
                ["First check", "Three working days", "Extra files must arrive before the deadline"],
                ["Faculty review", "April to May", "Remote test and interview for some majors"],
                ["Result", "May to June", "Announced in the system and by email"],
            ]}),
            ("p", "Applications go through **Nanjing University's online system for international students**. A first answer comes within **three working days**; if documents are missing they must be uploaded before **20 May**. The **600 RMB fee is not refunded**."),
            ("note", "Admission letters and JW202 guidance follow in **May and June**, with registration in **September**, when degree certificates and transcripts are checked again."),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "Entry and graduation bars differ", "body": [
            ("table", {"head": ["Track", "To enter", "To graduate"], "rows": [
                ["Chinese-taught", "**Humanities HSK 5 at 180, science HSK 4 at 180**", "HSK 6 in humanities, HSK 5 in science"],
                ["English-taught", "**IELTS 6.0, TOEFL 85 or Duolingo 100**", "HSK 3 at 180"],
            ]}),
            ("p", "Applications below the entry bar are not accepted, so confirm the score first. Applicants who completed **twelve years of Chinese-medium schooling** in Malaysia, Singapore and elsewhere may submit their high-school certificate instead of HSK."),
            ("note", "An English-taught programme is not English only: HSK 3 is needed to graduate, which belongs in the two- or four-year plan from the start."),
        ]},
        {"id": "money", "label": "MONEY", "h": "Tuition and the CSC", "body": [
            ("table", {"head": ["Programme", "Humanities", "Science and business", "Medicine"], "rows": [
                ["Master's", "**25,000 RMB**", "**28,000 RMB**", "**48,000 RMB**"],
                ["Doctorate", "**30,000 RMB**", "**35,000 RMB**", "**54,000 RMB**"],
            ]}),
            ("p", "Tuition is charged **per year**. The **CSC Type B** closes on 20 January, two months before the self-funded route, and covers tuition, dormitory and a monthly stipend of 3,000 RMB for master's and 3,500 for doctoral students. The two can run **side by side**: file the scholarship first and fall back on the self-funded window from 1 March."),
            ("note", "Both references must come from associate professors or above and match the field applied for. The medical report must use the set form, with a photo and a hospital stamp."),
        ]},
    ],
    "sources": [
        {"url": "https://nju.17gz.org/", "label_zh": "南京大学 外国留学生在线申请系统", "label_en": "Nanjing University online application for international students"},
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/299", "label_zh": "다음 카페 요강 글 (V6Iw/299)", "label_en": "Cafe post (V6Iw/299)", "kind": "cafe"},
    ],
},

]
