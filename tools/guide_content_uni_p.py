# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-11 야간 동기화분 2편

- 清华大学 × 香港中文大学 2027 经济学本科双学位（国际学生）
  근거: 清华大学 2027 双学位项目公告 (international.join-tsinghua.edu.cn/info/1082/1192.htm),
        칭화대 국제학생 학부 자격 안내, 港中大 2027-28 非本地生学费 (admission.cuhk.edu.hk/international/fees/),
        다음 카페 공개 글 Oul3/933 (2026-12-11 00:57 발행)
- 首都医科大学 2027 自费硕博
  근거: 수도의과대학 2027 자비 석·박사 모집요강 PDF (2026-12-07 게시),
        다음 카페 공개 글 Oul2 (2026-12-11 00:57 발행), 원고 work/cafe-2026-12-10-ccmu/
"""

PAGES = [

# ────────────────────────────────────────────── 清华大学 × 香港中文大学 双学位
{
    "slug": "tsinghua-cuhk-ddp",
    "cat": "undergrad",
    "order": 19,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3/933",
    "checked": "2026. 12. 11",
    "title_zh": "清华大学 × 香港中文大学 2027 经济学本科双学位招生（国际学生 · 2 月 28 日截止）",
    "title_en": "Tsinghua × CUHK 2027 dual bachelor's degree in economics for international students (closes 28 February)",
    "crumb_zh": "清华 × 港中大 经济学双学位",
    "crumb_en": "Tsinghua × CUHK (Economics)",
    "eyebrow_zh": "2027 本科 / 英语授课 / 北京 2 年 + 香港 2 年 / 两校学位",
    "eyebrow_en": "2027 UNDERGRADUATE / TAUGHT IN ENGLISH / 2 YEARS BEIJING + 2 YEARS HONG KONG / TWO DEGREES",
    "h1_zh": "清华大学 × 香港中文大学 经济学本科双学位",
    "h1_en": "Tsinghua University × CUHK dual degree in economics",
    "sub_zh": "四年制 · 英语授课 · 两校各两年 · 分别授予两校学士学位 · 国际学生 2 月 28 日截止",
    "sub_en": "Four years, taught in English, two years at each university, a degree from each, international applicants close on 28 February",
    "desc_zh": "清华大学与香港中文大学合办的 2027 年经济学本科双学位项目：四年制、全英文授课，学生在北京清华大学与香港中文大学各学习两年，达到两校毕业要求后分别获得两校学士学位。国际学生经清华大学通道申请，截止 2027 年 2 月 28 日 17:00（北京时间），报名费 800 元不退，需参加两校共同面试。",
    "desc_en": "The 2027 dual bachelor's degree in economics run jointly by Tsinghua University and The Chinese University of Hong Kong is a four-year, English-taught programme with two years at each university and a degree from each on completion. International students apply through Tsinghua by 28 February 2027, 17:00 Beijing time, pay a non-refundable 800 RMB application fee and attend a joint interview.",
    "lead_zh": "这个项目把两个城市、两所学校放进同一张课表：两年在北京清华，两年在香港沙田，毕业时拿到清华的经济学学士和港中大的社会科学学士（经济学）。全程英语，不需要 HSK。要留意的是两校公布的时间不一致——清华通道写到 2 月 28 日 17:00，港中大给国际学生的说明则写到“1 月初”。选哪个通道，决定你什么时候必须交齐材料。",
    "lead_en": "One timetable, two cities: two years at Tsinghua in Beijing, two at CUHK in Sha Tin, and at the end a Tsinghua bachelor's in economics plus a CUHK social science bachelor's in economics. Everything is taught in English, so no HSK is needed. The dates the two universities publish differ — Tsinghua's route closes at 17:00 on 28 February, while CUHK's note to international students says 'early January'. Which route you choose decides when your papers must be complete.",
    "tags_zh": ["截止 2027. 02. 28 17:00（清华通道）", "英语授课 · IELTS 7.0 竞争基准", "北京 2 年 + 香港 2 年 · 两校学位"],
    "tags_en": ["Closes 28 Feb 2027, 17:00 (Tsinghua route)", "English-taught · IELTS 7.0 competitive", "Two years Beijing + two years Hong Kong, two degrees"],
    "facts_zh": [
        ("学制", "**4 年**（清华 2 年 + 港中大 2 年）"),
        ("授课语言", "英语（无需 HSK）"),
        ("学位", "清华大学经济学学士 + 香港中文大学社会科学学士（经济学）"),
        ("申请截止", "清华通道 **2027. 02. 28 17:00（北京时间）** · 港中大国际学生说明为“1 月初”"),
        ("报名费", "**800 元人民币**，不退"),
        ("学费", "清华 **10 万元/年** · 港中大 2027-28 非本地生 **23 万港币/年**"),
        ("英语竞争基准", "IELTS **7.0** / TOEFL iBT **100**（竞争基准，非保证）"),
        ("面试", "两校共同面试（2~5 月）"),
    ],
    "facts_en": [
        ("Duration", "**Four years** (two at Tsinghua, two at CUHK)"),
        ("Language", "English; no HSK required"),
        ("Degrees", "Tsinghua bachelor's in economics + CUHK bachelor of social science in economics"),
        ("Deadline", "Tsinghua route **28 February 2027, 17:00 Beijing time**; CUHK's international note says 'early January'"),
        ("Application fee", "**800 RMB**, non-refundable"),
        ("Tuition", "Tsinghua **100,000 RMB a year**; CUHK 2027-28 non-local **230,000 HKD a year**"),
        ("English benchmark", "IELTS **7.0** / TOEFL iBT **100** (competitive, not a guarantee)"),
        ("Interview", "Joint interview, February to May"),
    ],
    "secs_zh": [
        {"id": "structure", "label": "STRUCTURE", "h": "四年怎么排：两年北京，两年香港", "body": [
            ("p", "课程由两校共同设计，学生按培养方案在两校各读两年。完成两校的毕业要求后，两校分别授予学位——不是在同一个学位上写两个校名。"),
            ("table", {"head": ["项目", "内容"], "rows": [
                ["第一、二年", "清华大学（北京）"],
                ["第三、四年", "香港中文大学（香港沙田）"],
                ["授课语言", "英语"],
                ["毕业", "两校学士学位各一份"],
            ]}),
            ("p", "双学位意味着两套毕业要求。学分认定、专业核心课和交换学期的衔接都按两校规定执行，申请前把自己的课程计划对着两校的培养方案看一遍，比只看排名更有用。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "申请：两个通道，两个截止日", "body": [
            ("p", "国际学生可以经清华大学申请，也可以经香港中文大学申请。两边公布的时间不同，这是这个项目最容易出错的地方。"),
            ("table", {"head": ["项目", "内容"], "rows": [
                ["清华通道", "**2027. 02. 28 17:00（北京时间）**"],
                ["港中大通道", "国际学生说明为 **“1 月初”**（含经清华申请者）"],
                ["报名费", "800 元人民币，不退；未缴费视为无效"],
            ]}),
            ("p", "两个日期相差近两个月。按较晚的日期准备，很可能在港中大通道已经错过；按较早的日期准备，则两条通道都还开着。"),
        ]},
        {"id": "review", "label": "REVIEW", "h": "审核与面试", "body": [
            ("p", "两校共同审核材料，确定候选人名单，再通过面试作出录取判断。面试是必经环节，安排在 2 月至 5 月之间。"),
            ("p", "港中大公布的英语竞争基准为 IELTS 7.0、TOEFL iBT 100，学业方面参考 A-Level、IB、SAT/AP 等成绩。达到基准只代表进入评审范围，不代表录取。"),
            ("p", "申请材料包括英文简历一页、500 字以内的英文个人陈述、高中成绩单与公开考试成绩。个人陈述篇幅短，写清为什么选经济学、为什么选这个双学位即可。"),
        ]},
        {"id": "cost", "label": "COST", "h": "费用：两个城市各算各的", "body": [
            ("table", {"head": ["项目", "内容"], "rows": [
                ["清华学费", "100,000 元/年"],
                ["清华保险", "800 元/年"],
                ["港中大学费", "230,000 港币/年（2027-28 非本地生）"],
                ["港中大住宿", "约 17,000 港币/年"],
            ]}),
            ("note", "港中大公布的为非本地生标准，双学位项目是否另有一套收费标准，以录取时的缴费通知为准。住宿与生活费按两座城市分别计算。"),
        ]},
    ],
    "secs_en": [
        {"id": "structure", "label": "STRUCTURE", "h": "How the four years run: two in Beijing, two in Hong Kong", "body": [
            ("p", "The curriculum is designed by both universities. Students spend two years at each under the joint study plan, and each university awards its own degree on completion — the degree is not one certificate carrying two names."),
            ("table", {"head": ["Item", "Content"], "rows": [
                ["Years 1-2", "Tsinghua University, Beijing"],
                ["Years 3-4", "The Chinese University of Hong Kong, Sha Tin"],
                ["Language", "English"],
                ["On graduation", "One degree from each university"],
            ]}),
            ("p", "Two degrees mean two sets of graduation requirements: credit transfer, core courses and the handover between campuses all follow each university's rules. Comparing your course plan against both study plans is more useful than comparing rankings."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Two routes, two deadlines", "body": [
            ("p", "International applicants may apply through Tsinghua or through CUHK. The two publish different dates, which is where most applications go wrong."),
            ("table", {"head": ["Item", "Content"], "rows": [
                ["Tsinghua route", "**28 February 2027, 17:00 Beijing time**"],
                ["CUHK route", "**'Early January'** for international students (including those applying via Tsinghua)"],
                ["Application fee", "800 RMB, non-refundable; an unpaid application is invalid"],
            ]}),
            ("p", "The two dates are almost two months apart. Preparing to the later one can mean missing CUHK's route altogether; preparing to the earlier one keeps both routes open."),
        ]},
        {"id": "review", "label": "REVIEW", "h": "Review and interview", "body": [
            ("p", "The two universities review applications jointly, draw up a shortlist and decide through an interview held between February and May."),
            ("p", "CUHK publishes competitive benchmarks of IELTS 7.0 and TOEFL iBT 100, with A-Level, IB and SAT/AP results also considered. Meeting a benchmark opens the review; it does not guarantee admission."),
            ("p", "The file includes a one-page English CV, an English personal statement of no more than 500 words, high-school transcripts and public examination results. The statement is short: why economics, and why this dual degree."),
        ]},
        {"id": "cost", "label": "COST", "h": "Costs in two currencies", "body": [
            ("table", {"head": ["Item", "Content"], "rows": [
                ["Tsinghua tuition", "100,000 RMB a year"],
                ["Tsinghua insurance", "800 RMB a year"],
                ["CUHK tuition", "230,000 HKD a year (2027-28 non-local rate)"],
                ["CUHK residence", "About 17,000 HKD a year"],
            ]}),
            ("note", "CUHK's figure is its published non-local rate. Whether the dual-degree cohort has a separate fee schedule is settled by the invoice at admission. Accommodation and living costs are counted separately for each city."),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "韩语原版简章（社区帖子，Oul3/933）", "label_en": "Korean original guide (community post Oul3/933)", "url": "https://cafe.daum.net/nihaoabroad/Oul3/933"},
        {"kind": "official", "label_zh": "清华大学 2027 经济学双学位项目公告（2026-11-21，国际学生）", "label_en": "Tsinghua 2027 Dual Undergraduate Degree Programme in Economics, international applicants (21 November 2026)", "url": "https://international.join-tsinghua.edu.cn/info/1082/1192.htm"},
        {"kind": "official", "label_zh": "清华大学 2027 国际学生本科资格", "label_en": "Tsinghua 2027 eligibility for international undergraduates", "url": "https://international.join-tsinghua.edu.cn/Admission1/Eligibility.htm"},
        {"kind": "official", "label_zh": "香港中文大学 2027-28 非本地生学费", "label_en": "CUHK 2027-28 non-local tuition", "url": "https://admission.cuhk.edu.hk/international/fees/"},
    ],
},

# ────────────────────────────────────────────── 首都医科大学 自费硕博
{
    "slug": "ccmu-grad",
    "cat": "grad",
    "order": 40,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul2/838",
    "checked": "2026. 12. 11",
    "title_zh": "首都医科大学 2027 自费硕博招生（HSK 5 级·全科 B+ · 4 月 30 日截止）",
    "title_en": "Capital Medical University 2027 self-funded master's and PhD (HSK 5, B+ average, closes 30 April)",
    "crumb_zh": "首都医科大学 硕博",
    "crumb_en": "Capital Medical University (Graduate)",
    "eyebrow_zh": "2027 自费硕博 / HSK 新 5 级 · 全科 B+ / 材料 4 月 30 日截止",
    "eyebrow_en": "2027 SELF-FUNDED MASTER'S AND PHD / HSK 5 AND B+ AVERAGE / PAPERS DUE 30 APRIL",
    "h1_zh": "首都医科大学 自费硕士·博士",
    "h1_en": "Capital Medical University: self-funded master's and PhD",
    "sub_zh": "全日制 3 年（最长 5 年）· 硕士 5 万元/年 · 博士 6 万元/年 · 一个学院内可报两个相近专业",
    "sub_en": "Three years full time (five at most), 50,000 RMB a year for a master's and 60,000 for a PhD, two related majors within one school",
    "desc_zh": "首都医科大学 2027 年自费外国留学生硕士、博士招生：材料截止 2027 年 4 月 30 日，报名费 800 元现金不退；要求 HSK 新 5 级与本科阶段全科 B+ 以上，硕士年龄 40 岁以下、博士 45 岁以下；学制 3 年，学费硕士 5 万元、博士 6 万元一年。",
    "desc_en": "Capital Medical University's 2027 self-funded master's and doctoral admission for international students closes on 30 April 2027, with an 800 RMB cash application fee that is not refunded. Applicants need HSK level 5 and a B+ average across their bachelor's courses, must be under 40 (master's) or 45 (PhD), and pay 50,000 or 60,000 RMB a year over a three-year programme.",
    "lead_zh": "首都医科大学是北京市重点建设的医科院校，临床教学由 23 个临床医学院（22 所附属医院）承担。硕士、博士招生按学院（附属医院）为单位进行，所以申请的第一步不是选专业名称，而是选医院和导师。2027 年自费批次的材料截止到 4 月 30 日。",
    "lead_en": "Capital Medical University is Beijing's flagship medical school, with clinical teaching delivered through 23 clinical schools and 22 affiliated hospitals. Master's and doctoral admission is organised by school and hospital, so the first decision is not a subject name but a hospital and a supervisor. The 2027 self-funded round takes papers until 30 April.",
    "tags_zh": ["材料截止 2027. 04. 30", "HSK 新 5 级 · 全科 B+", "硕士 40 岁 / 博士 45 岁以下"],
    "tags_en": ["Papers due 30 April 2027", "HSK level 5 and a B+ average", "Under 40 for a master's, 45 for a PhD"],
    "facts_zh": [
        ("申请截止", "**2027. 04. 30**（材料，邮寄或到校提交）"),
        ("报名费", "**800 元人民币**，现金，不退"),
        ("年龄", "硕士 **40 岁以下** · 博士 **45 岁以下**"),
        ("语言", "**HSK 新 5 级** + 本科阶段全科 **B+ 以上**"),
        ("英语", "校内英语考试合格，或 TOEFL iBT 90 / IELTS 6.5 / GRE 305"),
        ("学费", "硕士 **50,000 元/年** · 博士 **60,000 元/年**"),
        ("学制", "全日制 **3 年**（最长 5 年）"),
        ("志愿", "一个学院（附属医院）内最多两个相近专业"),
    ],
    "facts_en": [
        ("Deadline", "**30 April 2027** for papers, by post or in person"),
        ("Application fee", "**800 RMB**, cash, non-refundable"),
        ("Age", "Under **40** for a master's, under **45** for a PhD"),
        ("Language", "**HSK level 5** and a **B+ average** across bachelor's courses"),
        ("English", "The university's own test, or TOEFL iBT 90 / IELTS 6.5 / GRE 305"),
        ("Tuition", "**50,000 RMB a year** for a master's, **60,000** for a PhD"),
        ("Duration", "**Three years** full time, five at most"),
        ("Choice", "Up to two related majors within one school or affiliated hospital"),
    ],
    "secs_zh": [
        {"id": "who", "label": "WHO", "h": "谁可以申请：先看年龄、HSK 和成绩", "body": [
            ("p", "硕士要求学士学位、年龄一般不超过 40 岁；博士要求硕士学位、年龄一般不超过 45 岁。两者都要求 HSK 新 5 级，并且本科（硕士）阶段全部课程达到 B+ 以上。"),
            ("p", "英语是第二道门槛：通过学校组织的英语考试，或提交 TOEFL iBT 90、IELTS 6.5、新 GRE 305（2021 年 1 月 1 日以后）之一。"),
            ("p", "临床医学、口腔医学、中医学等专业学位还有额外条件——须持有中国大陆学位，或经教育部留学服务中心认证的学位。"),
        ]},
        {"id": "how", "label": "HOW", "h": "按学院和医院申请，不是按学校申请", "body": [
            ("p", "招生以学院（附属医院）为单位。同一个学院内可以报两个相近专业，但不能在不同医院各报一个。先定医院和导师，再定专业，是这个学校申请的顺序。"),
            ("p", "材料共十种，包括个人陈述（中文 800 字或 1,500 字）、两封手写签名的推荐信，以及在中国境内居住的中国公民出具的担保书。报名费 800 元只收现金，且不退还。"),
            ("p", "6 月确定录取，7 月寄发录取通知书，8 月底注册。逾期两周未注册，资格取消。"),
        ]},
        {"id": "cost", "label": "COST", "h": "学费与年限", "body": [
            ("table", {"head": ["Item", "Content"], "rows": [
                ["硕士学费", "50,000 元/年"],
                ["博士学费", "60,000 元/年"],
                ["学制", "全日制 3 年，最长 5 年"],
                ["报名费", "800 元，现金，不退"],
            ]}),
            ("note", "住宿费、保险费与生活费另计。临床轮转安排由各学院（医院）确定。"),
        ]},
    ],
    "secs_en": [
        {"id": "who", "label": "WHO", "h": "Who can apply: age, HSK and grades first", "body": [
            ("p", "A master's applicant needs a bachelor's degree and is generally under 40; a doctoral applicant needs a master's and is generally under 45. Both need HSK level 5 and a B+ average across every course of the previous degree."),
            ("p", "English is the second gate: pass the university's own English test, or submit TOEFL iBT 90, IELTS 6.5 or the new GRE 305 taken after 1 January 2021."),
            ("p", "Professional degrees in clinical medicine, stomatology and traditional Chinese medicine carry an extra condition: a degree from mainland China, or one certified by the Chinese Service Center for Scholarly Exchange."),
        ]},
        {"id": "how", "label": "HOW", "h": "Apply to a school and a hospital, not to the university", "body": [
            ("p", "Admission is organised by school and affiliated hospital. Two related majors may be chosen within one school, but not one major at each of two hospitals. Choose the hospital and supervisor first, then the major."),
            ("p", "There are ten documents, including a personal statement of 800 or 1,500 Chinese characters, two handwritten recommendation letters and a guarantee from a Chinese citizen living in China. The 800 RMB fee is cash only and is not refunded."),
            ("p", "Admission is decided in June, offers are posted in July and registration falls at the end of August. Registration more than two weeks late cancels the place."),
        ]},
        {"id": "cost", "label": "COST", "h": "Tuition and length", "body": [
            ("table", {"head": ["Item", "Content"], "rows": [
                ["Master's tuition", "50,000 RMB a year"],
                ["PhD tuition", "60,000 RMB a year"],
                ["Duration", "Three years full time, five at most"],
                ["Application fee", "800 RMB, cash, non-refundable"],
            ]}),
            ("note", "Accommodation, insurance and living costs are separate. Clinical rotations are arranged by each school and hospital."),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "韩语原版简章（社区帖子，Oul2）", "label_en": "Korean original guide (community post, Oul2)", "url": "https://cafe.daum.net/nihaoabroad/Oul2"},
        {"kind": "official", "label_zh": "首都医科大学 2027 年自费外国留学生硕士·博士招生简章（2026-12-07 发布）", "label_en": "Capital Medical University 2027 self-funded master's and doctoral guideline (7 December 2026)", "url": "https://yjsh.ccmu.edu.cn/zsgz/zsjz/f04f5550481c4846b4f7306fbd4da937.htm"},
    ],
},

]
