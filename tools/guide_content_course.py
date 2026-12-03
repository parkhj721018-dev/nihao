# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 과정 안내 3종 (본과·조기유학·예과·어학연수)"""

PAGES = [

# ────────────────────────────────────────────────────────────── 本科
{
    "slug": "undergraduate",
    "cat": "course",
    "order": 1,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3",
    "checked": "2026. 11. 27 / 12. 03",
    "title_zh": "2027 中国大学本科招生：日程、CSCA 与申请条件",
    "title_en": "Chinese bachelor's degrees for 2027: dates, CSCA and requirements",
    "crumb_zh": "本科（学士）",
    "crumb_en": "Bachelor's degrees",
    "eyebrow_zh": "2027 本科 / 学士课程",
    "eyebrow_en": "2027 UNDERGRADUATE / BACHELOR'S",
    "h1_zh": "中国大学本科",
    "h1_en": "Bachelor's degrees in China",
    "sub_zh": "2027 年 9 月入学 · 中文授课与英文授课",
    "sub_en": "September 2027 intake · Chinese and English tracks",
    "desc_zh": "2027 年中国大学本科招生：北京大学 2 月 19 日、复旦 2 月 26 日、清华 2 月 28 日等截止日，CSCA 考试与 HSK 要求。",
    "desc_en": "Chinese bachelor's admissions for 2027: Peking University on 19 February, Fudan 26 February, Tsinghua 28 February, plus CSCA and HSK requirements.",
    "lead_zh": "本科入学有两条主线：中文授课与英文授课。2026/2027 学年起，浙江大学等校把 CSCA（来华留学本科入学学业能力考试）列为全体申请者的必交材料，没有考试成绩的申请会被直接排除。各校第一批多在 2 月至 3 月截止，比研究生早。",
    "lead_en": "Undergraduate entry runs on two tracks: Chinese-taught and English-taught. From the 2026/27 cycle, universities including Zhejiang require CSCA — the academic ability test for international undergraduate applicants — from every candidate, and a file without a score is excluded outright. First rounds mostly close in February and March, earlier than graduate admissions.",
    "tags_zh": ["第一批 2~3 月截止", "多校已强制 CSCA", "英语授课可免 HSK"],
    "tags_en": ["First rounds close Feb–Mar", "CSCA now required at many schools", "English tracks skip HSK"],
    "facts_zh": [
        ("入学时间", "2027 年 9 月"),
        ("申请时间", "2026 年 10 月 ~ 2027 年 6 月（按学校分批）"),
        ("主要材料", "高中毕业证明 · 成绩单 · 语言成绩 · CSCA · 推荐信 · 护照"),
        ("申请费", "400 ~ 800 元（按学校）"),
        ("学费", "约 23,000 ~ 30,000 元/年（中文授课）；英文授课与医学类更高"),
        ("语言", "中文授课 HSK 4~6 级（按学校与专业）；英文授课 IELTS 5.5~6.5"),
    ],
    "facts_en": [
        ("Start of study", "September 2027"),
        ("Application period", "October 2026 – June 2027, in rounds by university"),
        ("Main documents", "High school certificate · transcripts · language scores · CSCA · references · passport"),
        ("Application fee", "¥400–800 by university"),
        ("Tuition", "Roughly ¥23,000–30,000 a year for Chinese-taught; higher for English-taught and medicine"),
        ("Language", "HSK 4–6 for Chinese-taught by school and programme; IELTS 5.5–6.5 for English-taught"),
    ],
    "secs_zh": [
        {"id": "deadlines", "label": "DEADLINES", "h": "主要大学第一批截止日", "body": [
            ("table", {"head": ["大学", "2027 截止", "备注"], "rows": [
                ["北京大学", "**2027. 02. 19**（免笔试第一批）", "第二批 7 月 9 日；申请费 800 元；HSK 6 级 210 分或 SAT 1400、IB 36、A-Level ABB"],
                ["复旦大学", "**2027. 02. 26**", "第二批 4 月 15 日（部分专业）；申请费 800 元；须提交 CSCA"],
                ["清华大学", "**2027. 02. 28**（第二批）", "第一批 2026. 11. 20 已截止；申请费 800 元"],
                ["浙江大学", "**2027. 02. 28**", "部分专业 5 月 31 日；全体申请者须提交 CSCA"],
                ["北京师范大学", "**2027. 03. 15**", "纸质材料 3 月 31 日前寄达；申请费 500 元；学费文科 24,000 元、理工艺 27,700 元"],
                ["中国人民大学", "**2027. 03. 31 17:00**", "申请费 800 元；须提交 CSCA"],
                ["北京航空航天大学", "**2027. 05. 30**", "奖学金 4 月 30 日；申请费 400 元；年龄 18~22 岁"],
                ["中央财经大学", "**2027. 03. 24**", "第二批 6 月 16 日；申请费 600 元"],
            ]}),
            ("p", "表中为各校官网 2027 年公告确认的日期。同一学校不同专业可能另设截止日，报名前须看所报专业的说明。"),
        ]},
        {"id": "routes", "label": "ROUTES", "h": "三条可行的入学路线", "body": [
            ("list", [
                "**中文授课**：最常见。要求 HSK 4~6 级，按学校与专业不同；部分学校接受 CSCA 中文成绩替代 HSK（如北师大 CSCA 中文 75 分以上可免 HSK）。",
                "**英文授课**：用 IELTS、TOEFL 等成绩申请，不需要 HSK。可选专业少于中文授课，学费通常更高。",
                "**预科（1 年）后再升学**：中文或专业基础不足时先读预科，结业后升入本科。北京语言大学等校设有“本科直通车”类预科。",
            ]),
        ]},
        {"id": "csca", "label": "CSCA", "h": "CSCA 是什么", "body": [
            ("p", "CSCA 是面向来华留学本科申请者的学业能力考试，科目包括数学、专业汉语，部分理工专业还需物理或化学。浙江大学从 2026/2027 学年起要求全体本科申请者提交，北京大学、复旦大学、中国人民大学、北京科技大学、中央财经大学等校也在申请材料中列明 CSCA。"),
            ("p", "考试有固定场次，成绩公布需要时间：按 2026 年 12 月 19~20 日、2027 年 1 月 23~24 日等场次安排，成绩在应试后 10 个工作日内公布，且只承认一定日期以后的成绩。瞄准 2 月截止的学校，必须提前一场考完。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "通用材料", "body": [
            ("ol", [
                "高中毕业证明（应届生交预毕业证明）及成绩单，中文或英文，非中英文需公证译本。",
                "语言成绩：HSK 成绩单，或 IELTS、TOEFL 等英文成绩。",
                "CSCA 成绩单（要求提交的学校）。",
                "推荐信 1~2 封（按学校要求）。",
                "个人陈述或学习计划（部分学校要求）。",
                "护照资料页，有效期一般要求覆盖入学后一年以上。",
                "报名费缴纳凭证。",
            ]),
        ]},
        {"id": "cost", "label": "COST", "h": "学费水平", "body": [
            ("list", [
                "北京师范大学：文科 24,000 元/年、理工与艺术 27,700 元/年。",
                "北京航空航天大学：理工、经管、文法 25,000 元/年，生物医学工程与艺术 30,000 元/年。",
                "北京科技大学：23,300 元/年。",
                "复旦大学的英文授课本科为 100,000~140,000 元/年，MBBS（临床医学）75,000 元/年。",
            ]),
            ("p", "中文授课本科的学费多在 2.3 万至 3 万元之间，英文授课与医学类明显更高。住宿费与保险费另计。"),
        ]},
    ],
    "secs_en": [
        {"id": "deadlines", "label": "DEADLINES", "h": "First-round deadlines at major universities", "body": [
            ("table", {"head": ["University", "2027 deadline", "Notes"], "rows": [
                ["Peking University", "**19 February 2027** (first round, test waived)", "Second round on 9 July; ¥800 fee; HSK 6 with 210, or SAT 1400, IB 36, A-Level ABB"],
                ["Fudan University", "**26 February 2027**", "Second round 15 April for some programmes; ¥800 fee; CSCA required"],
                ["Tsinghua University", "**28 February 2027** (second round)", "First round closed on 20 November 2026; ¥800 fee"],
                ["Zhejiang University", "**28 February 2027**", "Some programmes to 31 May; CSCA required of all applicants"],
                ["Beijing Normal University", "**15 March 2027**", "Paper documents by 31 March; ¥500 fee; tuition ¥24,000 humanities, ¥27,700 science and arts"],
                ["Renmin University of China", "**31 March 2027, 17:00**", "¥800 fee; CSCA required"],
                ["Beihang University", "**30 May 2027**", "Scholarships on 30 April; ¥400 fee; age 18–22"],
                ["Central University of Finance and Economics", "**24 March 2027**", "Second round 16 June; ¥600 fee"],
            ]}),
            ("p", "Dates are those confirmed in each university's 2027 announcement. Programmes can set their own deadlines, so check the one you are applying to."),
        ]},
        {"id": "routes", "label": "ROUTES", "h": "Three workable routes", "body": [
            ("list", [
                "**Chinese-taught**: the common route. HSK 4–6 depending on school and programme; some universities accept a CSCA Chinese score instead (BNU waives HSK above 75 in CSCA Chinese).",
                "**English-taught**: IELTS or TOEFL instead of HSK. Fewer programmes and usually higher tuition.",
                "**One-year foundation, then a degree**: for students short of Chinese or subject preparation. Beijing Language and Culture University runs a foundation year with direct entry to bachelor's study.",
            ]),
        ]},
        {"id": "csca", "label": "CSCA", "h": "What CSCA is", "body": [
            ("p", "CSCA is the academic ability test for international applicants to Chinese bachelor's programmes, covering mathematics and subject-specific Chinese, with physics or chemistry for some science and engineering fields. Zhejiang requires it of every applicant from the 2026/27 cycle, and Peking, Fudan, Renmin, USTB and CUFE list it among required documents."),
            ("p", "Tests run on fixed dates and results take time: sessions such as 19–20 December 2026 and 23–24 January 2027, with results within ten working days and only scores from a set date accepted. For a February deadline, the test has to be taken one session earlier."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Common documents", "body": [
            ("ol", [
                "High school certificate (or pre-graduation certificate) and transcripts in Chinese or English, with notarised translations otherwise.",
                "Language results: HSK, or IELTS and TOEFL for English tracks.",
                "CSCA report where required.",
                "One or two recommendation letters, as the school requires.",
                "Personal statement or study plan for schools that ask for one.",
                "Passport data page, usually valid for at least a year beyond enrolment.",
                "Proof of the application fee.",
            ]),
        ]},
        {"id": "cost", "label": "COST", "h": "Tuition levels", "body": [
            ("list", [
                "Beijing Normal University: ¥24,000 a year for humanities, ¥27,700 for science, engineering and arts.",
                "Beihang University: ¥25,000 for engineering, business and humanities; ¥30,000 for biomedical engineering and arts.",
                "USTB: ¥23,300 a year.",
                "Fudan's English-taught bachelor's programmes: ¥100,000–140,000 a year; MBBS ¥75,000.",
            ]),
            ("p", "Chinese-taught bachelor's tuition mostly sits between ¥23,000 and ¥30,000; English-taught and medical programmes are markedly higher, with housing and insurance on top."),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "社区本科简章版块（韩语）", "label_en": "Undergraduate guides board on our community (Korean)", "url": "https://cafe.daum.net/nihaoabroad/Oul3"},
        {"kind": "official", "label_zh": "北京大学留学生本科招生 isd.pku.edu.cn", "label_en": "Peking University undergraduate admissions for international students", "url": "https://www.isd.pku.edu.cn/cn/"},
    ],
},

# ────────────────────────────────────────────────────────────── 中小学留学
{
    "slug": "early-study",
    "cat": "course",
    "order": 2,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul4",
    "checked": "2026. 11. 27 / 12. 03",
    "title_zh": "2027 中国中小学留学：四种入学路径与费用",
    "title_en": "Studying at a Chinese primary or secondary school in 2027: four routes and costs",
    "crumb_zh": "中小学留学",
    "crumb_en": "Primary and secondary school",
    "eyebrow_zh": "2027 中小学 / 北京",
    "eyebrow_en": "2027 SCHOOL YEARS / BEIJING",
    "h1_zh": "中国中小学留学",
    "h1_en": "Primary and secondary school in China",
    "sub_zh": "2027 年 9 月入学 · 四条入学路径",
    "sub_en": "September 2027 intake · four routes",
    "desc_zh": "2027 年中国中小学留学：公立学校语言班、民办汉语中心、外籍人员子女学校、韩国人学校四条路径的学费与申请时间。",
    "desc_en": "Chinese primary and secondary schooling for 2027: fees and timing for public-school language classes, private Chinese centres, international schools and the Korean school.",
    "lead_zh": "不会中文也可以进北京的中小学，只是入口不同。公立学校设“语言班”，先教一到两个学期中文再升入学历班；民办学校有汉语中心；外籍人员子女学校全程英语授课；另有韩国人学校沿用韩国课程。四条路的学费差距接近十倍，选路之前先算清预算与升学目标。",
    "lead_en": "A child without Chinese can still enter a Beijing school — the entry point differs. Public schools run language classes for one or two semesters before moving students into the regular stream; private schools have Chinese language centres; schools for the children of foreign nationals teach entirely in English; and the Korean school follows the Korean curriculum. Tuition across the four routes differs almost tenfold, so settle the budget and the end goal first.",
    "tags_zh": ["语言班零基础可入", "名额先到先得", "学费从每年 5 万到 23 万元"],
    "tags_en": ["Zero Chinese accepted", "Places fill on a first-come basis", "Tuition ¥50,000 to ¥230,000 a year"],
    "facts_zh": [
        ("入学时间", "2027 年 9 月（部分学校春季也可插班）"),
        ("申请时间", "公立多为全年招生、额满为止；民办多在 4~8 月与 11~2 月"),
        ("语言要求", "语言班零基础可申请；学历班需通过校内测试"),
        ("住宿", "公立部分提供宿舍；民办多为寄宿制"),
        ("学费范围", "公立语言班约 5 万元/年 · 外籍人员子女学校 19~23 万元/年"),
        ("名额", "中学阶段不公开实时余额，只能逐校确认"),
    ],
    "facts_en": [
        ("Start of study", "September 2027 (some schools admit mid-year)"),
        ("Application period", "Public schools mostly year-round until full; private schools around April–August and November–February"),
        ("Language requirement", "None for language classes; an internal test for the regular stream"),
        ("Housing", "Some public schools offer dormitories; private schools are mostly boarding"),
        ("Tuition range", "Public language classes about ¥50,000 a year · international schools ¥190,000–230,000"),
        ("Places", "Real-time availability is not published at secondary level; each school must be asked"),
    ],
    "secs_zh": [
        {"id": "routes", "label": "ROUTES", "h": "四条路径", "body": [
            ("table", {"head": ["路径", "特点", "中文要求", "学费参考"], "rows": [
                ["公立学校国际学生部·语言班", "中国课程，单独编班，从中文起步", "零基础可入", "每年约 5 万元（学期 2.3 万元起）"],
                ["民办学校汉语中心", "寄宿制，语言班→学历班→中国大学升学", "零基础可入", "每学期 4.8 万元（含住宿、餐费）"],
                ["外籍人员子女学校（英语）", "全英文授课，中文作为一门外语", "不需要", "每年 19~23 万元"],
                ["韩国人学校", "沿用韩国课程", "不需要", "高中每学期 2.4 万元"],
            ]}),
        ]},
        {"id": "examples", "label": "EXAMPLES", "h": "北京的具体例子", "body": [
            ("list", [
                "**北京师范大学附属中学**（公立·西城）：设语言班，学期末通过考试可进入学历班；学历班每学期 23,100 元，中国课程插班每学期 26,400 元，住宿每学期 10,000 元，全年招生、额满为止。",
                "**北京市第八十中学**（公立·朝阳）：高中与国际学生汉语研修班（12~18 岁）；语言班 40,000 元/年，中国课程班 50,000 元/年，住宿 16,000 元/年。",
                "**北京市十一学校**（公立·海淀）：“语言 1 班”为零基础，不设笔试只面试；秋季 4 月 15 日至 8 月 15 日受理。",
                "**北京一零一中学**（公立·海淀）：HSK 4 级未达者可进汉语进阶班；学费 100,000 元/年，宿舍 4 人间 10,000 元/年、2 人间 18,000 元/年。",
                "**北京市新英才学校汉语中心**（民办·顺义）：基础班起步，语言班→学历班→留学生高考班；每学期 48,000 元（含学费、教材、住宿、餐费与保险）。",
            ]),
        ]},
        {"id": "timing", "label": "TIMING", "h": "时间与名额", "body": [
            ("p", "上海多数公立学校国际部在 2026 年 11 月就结束 2027 年 9 月入学的受理，北京相对晚一些：多所学校全年招生或 4 月至 8 月受理。想 2027 年 9 月入学，现在把目标放在北京更现实。"),
            ("p", "中学阶段没有学校公开实时名额，官方文件里能确认的只有招生人数（如某校国际部 20 人）与“额满为限”。所以名单定下来之后，逐个学校确认名额是唯一的做法。"),
        ]},
        {"id": "notes", "label": "NOTES", "h": "选择时要注意", "body": [
            ("list", [
                "**名字是国际部，课程未必是国际课程。** 有的学校国际部已改为只收港澳台学生，报名前须确认招生对象。",
                "**要求“熟练掌握汉语”的学校不设语言班。** 这类学校必须有中文基础才能申请。",
                "**学费不等于总费用。** 住宿、餐费、校车、校服、教材与报名费另计，民办学校的“全包价”需确认包含哪些项目。",
                "**升学路径不同。** 走中国课程可以参加留学生高考升入中国大学；英语课程体系则面向海外升学。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "routes", "label": "ROUTES", "h": "Four routes", "body": [
            ("table", {"head": ["Route", "Character", "Chinese needed", "Tuition"], "rows": [
                ["Public school international division, language class", "Chinese curriculum, separate class, starting from Chinese basics", "None", "About ¥50,000 a year (from ¥23,000 a semester)"],
                ["Private school Chinese centre", "Boarding; language class then regular class, then Chinese university", "None", "¥48,000 a semester including board"],
                ["School for foreign nationals (English)", "Entirely in English; Chinese as a subject", "None", "¥190,000–230,000 a year"],
                ["Korean school", "Korean curriculum", "None", "¥24,000 a semester at high school"],
            ]}),
        ]},
        {"id": "examples", "label": "EXAMPLES", "h": "Concrete examples in Beijing", "body": [
            ("list", [
                "**The High School Affiliated to Beijing Normal University** (public, Xicheng): a language class, with entry to the diploma stream after the semester exam; ¥23,100 a semester for the diploma stream, ¥26,400 for the Chinese-curriculum class, ¥10,000 for housing; year-round intake until full.",
                "**Beijing No. 80 High School** (public, Chaoyang): high school and a Chinese language programme for ages 12–18; ¥40,000 a year for the language class, ¥50,000 for the Chinese curriculum, ¥16,000 for housing.",
                "**Beijing National Day School** (public, Haidian): its Language Class 1 starts from zero and uses an interview with no written test; autumn intake from 15 April to 15 August.",
                "**Beijing 101 Middle School** (public, Haidian): an advanced Chinese class for students below HSK 4; ¥100,000 a year, dormitory ¥10,000 (quad) or ¥18,000 (twin).",
                "**Beijing New Talent Academy Chinese Centre** (private, Shunyi): starts at beginner level and moves through language, diploma and the international-student gaokao class; ¥48,000 a semester including tuition, books, board, meals and insurance.",
            ]),
        ]},
        {"id": "timing", "label": "TIMING", "h": "Timing and places", "body": [
            ("p", "Most public-school international divisions in Shanghai closed their September 2027 intake in November 2026. Beijing moves later, with many schools taking applications year-round or from April to August, which makes Beijing the more realistic target for a September 2027 start."),
            ("p", "No secondary school publishes live availability. Official documents confirm only the announced intake (20 places at one international division, for example) and the phrase “until full”, so confirming each school individually is the only way once the shortlist is set."),
        ]},
        {"id": "notes", "label": "NOTES", "h": "What to watch", "body": [
            ("list", [
                "**An international division does not always teach an international curriculum.** Some now admit only Hong Kong, Macao and Taiwan students, so confirm the target group before applying.",
                "**Schools requiring fluent Chinese run no language class.** A child without Chinese cannot enter those.",
                "**Tuition is not the total.** Housing, meals, bus, uniform, books and the application fee are extra; where a private school quotes an all-in price, check what it includes.",
                "**The routes lead to different universities.** The Chinese curriculum ends in the international-student gaokao for Chinese universities; an English curriculum points overseas.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "社区中小学简章版块（韩语）", "label_en": "School-year guides board on our community (Korean)", "url": "https://cafe.daum.net/nihaoabroad/Oul4"},
        {"kind": "official", "label_zh": "北京师范大学附属中学国际部", "label_en": "The High School Affiliated to BNU, international division", "url": "https://www.bjsdfz.com"},
    ],
},

# ────────────────────────────────────────────────────────────── 예과·어학연수
{
    "slug": "preparatory-language",
    "cat": "course",
    "order": 3,
    "ko_url": "https://cafe.daum.net/nihaoabroad/7jVm",
    "checked": "2026. 11. 27 / 12. 03",
    "title_zh": "2027 语言进修与预科：北京语言大学课程与学费",
    "title_en": "Language study and foundation year in 2027: courses and fees at BLCU",
    "crumb_zh": "语言进修·预科",
    "crumb_en": "Language study & foundation",
    "eyebrow_zh": "2027 / 非学位课程",
    "eyebrow_en": "2027 / NON-DEGREE COURSES",
    "h1_zh": "语言进修与预科",
    "h1_en": "Language study and foundation year",
    "sub_zh": "以北京语言大学 2027 年课程为例 · 春季 3 月 3 日开课",
    "sub_en": "Using BLCU's 2027 courses as the example · spring term starts 3 March",
    "desc_zh": "2027 年北京语言大学语言进修与预科：3 月 3 日开课、2 月 1 日截止，一学期 13,600 元、一年 26,600 元，预科（本科直通车）一年 39,000 元。",
    "desc_en": "BLCU's 2027 language and foundation courses: spring term starts 3 March with a 1 February deadline, ¥13,600 a semester, ¥26,600 a year, foundation year ¥39,000.",
    "lead_zh": "语言进修不是学位课程，但它是很多人进入中国大学的第一步。北京语言大学 2027 年春季 3 月 3 日开课、2 月 1 日截止，一学期 13,600 元、一年 26,600 元；要升本科的读“本科直通车”预科，一年 39,000 元。分班考试决定起点，零基础也可以从第一级开始。",
    "lead_en": "Language study is not a degree, but for many it is the first step into a Chinese university. Beijing Language and Culture University starts its 2027 spring term on 3 March with a 1 February deadline: ¥13,600 a semester, ¥26,600 a year, and ¥39,000 for the foundation year that leads into a bachelor's degree. A placement test sets the starting level, and complete beginners begin at level one.",
    "tags_zh": ["2027.03.03 开课", "一学期 13,600 元", "预科一年 39,000 元"],
    "tags_en": ["Term starts 3 Mar 2027", "¥13,600 a semester", "Foundation year ¥39,000"],
    "facts_zh": [
        ("春季开课", "2027. 03. 03（12 周课程 4 月 6 日开课）"),
        ("春季报名截止", "2027. 02. 01（12 周课程 2027. 03. 15）"),
        ("秋季开课", "2027. 09. 08（报名截止 2027. 07. 31）"),
        ("语言进修学费", "4 周 4,800 元 · 一学期 13,600 元 · 一年 26,600 元"),
        ("强化课程", "一学期 21,800 元（每周 30 课时）"),
        ("预科（本科直通车）", "一学期 20,000 元 · 一年 39,000 元"),
        ("班级规模", "一般 18~20 人"),
        ("分班", "开课前分班考试"),
    ],
    "facts_en": [
        ("Spring term", "3 March 2027 (the 12-week course starts 6 April)"),
        ("Spring deadline", "1 February 2027 (15 March for the 12-week course)"),
        ("Autumn term", "8 September 2027 (deadline 31 July 2027)"),
        ("Language course fees", "¥4,800 for four weeks · ¥13,600 a semester · ¥26,600 a year"),
        ("Intensive course", "¥21,800 a semester, 30 hours a week"),
        ("Foundation year", "¥20,000 a semester · ¥39,000 a year"),
        ("Class size", "Usually 18–20"),
        ("Placement", "Test before the term starts"),
    ],
    "secs_zh": [
        {"id": "courses", "label": "COURSES", "h": "2027 年春季课程与学费", "body": [
            ("table", {"head": ["课程", "学习期间", "报名截止", "学费（元）"], "rows": [
                ["实用中文速成 · 4 周", "2027. 03. 03 ~ 03. 26", "2027. 02. 01", "4,800"],
                ["实用中文速成 · 一学期", "2027. 03. 03 ~ 06. 25", "2027. 02. 01", "13,600"],
                ["实用中文速成强化 · 一学期（每周 30 课时）", "2027. 03. 03 ~ 06. 25", "2027. 02. 01", "21,800"],
                ["商务中文 · 一学期", "2027. 03. 03 ~ 06. 25", "2027. 02. 01", "13,600"],
                ["CSCA 速通强化 · 一学期", "2027. 03. 03 ~ 06. 25", "2027. 02. 01", "21,800"],
                ["实用中文速成 · 一年", "2027. 03. 03 ~ 12. 31", "2027. 02. 01", "26,600"],
                ["中文进修 · 一年", "2027. 03. 03 ~ 2028. 01 初", "2027. 02. 01", "26,600"],
                ["中国语言与文化进修 · 一年", "2027. 03. 03 ~ 2028. 01 初", "2027. 02. 01", "26,600"],
                ["汉语高级翻译进修 · 一年", "2027. 03. 03 ~ 2028. 01 初", "2027. 02. 01", "26,600"],
                ["实用中文速成 · 12 周（不接受完全零基础）", "2027. 04. 06 ~ 06. 25", "2027. 03. 15", "10,200"],
                ["本科直通车（预科）· 一学期", "2027. 03. 03 ~ 2027. 07 初", "2027. 02. 01", "20,000"],
                ["本科直通车（预科）· 一年", "2027. 03. 03 ~ 2028. 01 初", "2027. 02. 01", "39,000"],
            ]}),
            ("p", "秋季学期 9 月 8 日开课、7 月 31 日截止，学费与春季相同。"),
        ]},
        {"id": "how", "label": "HOW IT WORKS", "h": "上课方式与分班", "body": [
            ("list", [
                "班级分初级、中级、高级，开课前参加分班考试，按水平编班；同一学期入学，起点也可能不同。",
                "普通课程每周 20 课时，强化课程每周 30 课时。普通课程多排在上午，下午开设 HSK 备考、写作、翻译、书法、太极等选修。",
                "每班一般 18~20 人。口语练习的机会取决于班额，报名前值得确认。",
                "一年课程在 4 月底至 5 月初有一周实践周。",
            ]),
        ]},
        {"id": "foundation", "label": "FOUNDATION", "h": "预科（本科直通车）", "body": [
            ("p", "目标是升入中国大学本科的学生，读“本科直通车”。分文科、理工科两个方向，在语言之外加入专业基础课与升学指导，结业后按成绩申请合作院校与专业。一年 39,000 元，一学期 20,000 元。"),
            ("p", "已经具备 HSK 4~5 级、只差专业词汇与应试训练的学生，也可以先读一学期再申请本科，比直接申请更稳妥。"),
        ]},
        {"id": "other", "label": "OTHER FEES", "h": "其他费用与签证", "body": [
            ("list", [
                "报名费（非学位课程）600 元；保险每学期 400 元、每年 800 元。",
                "一年以下的课程教材费通常包含在学费内，具体以学校通知为准。",
                "语言进修属于非学位课程，签证类型与学位课程不同，报名后按学校发的录取材料办理。",
                "住宿需另行申请，校内床位有限。",
            ]),
            ("note", "语言进修结束后想接着读本科或研究生，需要在结业前重新申请学位课程，学籍不自动接续。"),
        ]},
    ],
    "secs_en": [
        {"id": "courses", "label": "COURSES", "h": "Spring 2027 courses and fees", "body": [
            ("table", {"head": ["Course", "Period", "Deadline", "Fee (¥)"], "rows": [
                ["Practical Chinese, 4 weeks", "3–26 March 2027", "1 February 2027", "4,800"],
                ["Practical Chinese, one semester", "3 March – 25 June 2027", "1 February 2027", "13,600"],
                ["Practical Chinese intensive, one semester (30 hours a week)", "3 March – 25 June 2027", "1 February 2027", "21,800"],
                ["Business Chinese, one semester", "3 March – 25 June 2027", "1 February 2027", "13,600"],
                ["CSCA intensive, one semester", "3 March – 25 June 2027", "1 February 2027", "21,800"],
                ["Practical Chinese, one year", "3 March – 31 December 2027", "1 February 2027", "26,600"],
                ["Chinese language, one year", "3 March 2027 – early January 2028", "1 February 2027", "26,600"],
                ["Chinese language and culture, one year", "3 March 2027 – early January 2028", "1 February 2027", "26,600"],
                ["Advanced Chinese translation, one year", "3 March 2027 – early January 2028", "1 February 2027", "26,600"],
                ["Practical Chinese, 12 weeks (not for complete beginners)", "6 April – 25 June 2027", "15 March 2027", "10,200"],
                ["Foundation year, one semester", "3 March – early July 2027", "1 February 2027", "20,000"],
                ["Foundation year, one year", "3 March 2027 – early January 2028", "1 February 2027", "39,000"],
            ]}),
            ("p", "The autumn term starts on 8 September with a 31 July deadline, at the same fees."),
        ]},
        {"id": "how", "label": "HOW IT WORKS", "h": "Classes and placement", "body": [
            ("list", [
                "Classes run at beginner, intermediate and advanced levels, assigned by a placement test before the term; students starting in the same semester can begin at different levels.",
                "Standard courses run 20 hours a week and intensive courses 30. Standard classes are mostly in the morning, with HSK preparation, writing, translation, calligraphy and tai chi as afternoon options.",
                "Classes usually hold 18–20 students, and speaking practice depends on that number, so it is worth confirming.",
                "One-year courses include a practical week in late April or early May.",
            ]),
        ]},
        {"id": "foundation", "label": "FOUNDATION", "h": "The foundation year", "body": [
            ("p", "Students aiming at a Chinese bachelor's take the foundation year, split between humanities and science and engineering tracks. It adds subject preparation and application guidance to the language work, and graduates apply to partner universities with their results. It costs ¥39,000 a year or ¥20,000 a semester."),
            ("p", "Students who already hold HSK 4–5 and need subject vocabulary and exam practice can take one semester first, which is steadier than applying to a degree directly."),
        ]},
        {"id": "other", "label": "OTHER FEES", "h": "Other costs and the visa", "body": [
            ("list", [
                "Application fee for non-degree courses: ¥600. Insurance ¥400 a semester or ¥800 a year.",
                "Books are usually included in courses shorter than a year; the school's notice governs.",
                "Language study is a non-degree course with a different visa route from a degree; the admission documents issued by the school set the procedure.",
                "Housing is applied for separately and campus beds are limited.",
            ]),
            ("note", "Moving on to a bachelor's or master's means applying afresh before the language course ends; enrolment does not carry over automatically."),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "社区预科·语言进修版块（韩语）", "label_en": "Foundation and language guides board on our community (Korean)", "url": "https://cafe.daum.net/nihaoabroad/7jVm"},
        {"kind": "official", "label_zh": "北京语言大学 2027 年非学位课程招生 admission.blcu.edu.cn", "label_en": "BLCU 2027 non-degree admissions — admission.blcu.edu.cn", "url": "https://admission.blcu.edu.cn/2026/1112/c1572a3083/page.htm"},
    ],
},
]
