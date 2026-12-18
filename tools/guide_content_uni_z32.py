# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-18 13시 동기화분 3편 (신규)

- 上海外国语大学 2027 国际学生本科 — 카페 Oul3/1003 (12-18 09:18 공개 발행)
- 暨南大学 2027 招收华人及其他外籍学生（来华留学生）本科 — 카페 Oul3/1007 (12-18 12:59 공개 발행)
- 北京化工大学 2027 国际学生研究生（硕士·博士）— 카페 Oul2/858 (12-18 09:17 공개 발행)

같은 회차에 공개된 나머지 7건은 모두 기존 페이지가 있어 링크만 교체했다.
  저장사범대 Oul3/1002(zjnu-undergrad) · 화동정법대 Oul3/1004(ecupl-undergrad) ·
  동화대 Oul3/1005(dhu-undergrad) · 하해대 Oul3/1006(hohai-undergrad) ·
  천진외국어대 석사 Oul2/859(tjfsu-grad) · 상하이사범대 어학 7jVm/151(shnu-language-2027, 신규) ·
  난카이대 어학 7jVm/152·153(nankai-language-2027, 신규)

근거(직접 확인)
上海外国语大学 留学生办公室 2027 年外国留学生本科招生简章
  https://www.oisa.shisu.edu.cn/index.php/index/lxxm/cid/87.html
  (2026-12-18 조회 시 학교 서버 응답 지연 — 전문은 ELIC 미러와 csca.app 요약으로 대조)
暨南大学 2027年招收华人及其他外籍学生（来华留学生）简章
  https://zsb.jnu.edu.cn/2026/1126/c40322a867665/page.htm (2026-11-30)
北京化工大学 2027 国际学生研究生招生简章 PDF
  https://apply.buct.edu.cn/_upload/article/files/1b/a8/e9a7168341e2ac868396e9d7cf98/e1fc571f-ae05-46bb-83ad-548b7d26ecec.pdf
  招生简章 목록 https://sie.buct.edu.cn/2547/list.htm

원문에 있는 값만 실었고, 원문의 유학원 배제 문구와 학교 직통 연락처(전화·메일)는 넣지 않았다.
"""

PAGES = [

# ────────────────────────────────────────────────────────────── 상하이외대 학부
{
    "slug": "sisu-undergrad-2027",
    "cat": "undergrad",
    "order": 75,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3/1003",
    "checked": "2026. 12. 18",
    "title_zh": "上海外国语大学 2027 国际学生本科 — 56 个专业，申请制 7 月 18 日、考试制 4 月 15 日截止",
    "title_en": "Shanghai International Studies University 2027 bachelor's — 56 majors, 18 July or 15 April deadlines",
    "crumb_zh": "上海外国语大学 本科（2027）",
    "crumb_en": "Shanghai International Studies University (bachelor's, 2027)",
    "eyebrow_zh": "上海 · 1949 年创建 · 教育部直属 211·双一流 / 56 个本科专业（语言 35）· 授课语言 54 种 / HSK 4 级 180 或 5 级 180 / CSCA 全体必考",
    "eyebrow_en": "SHANGHAI · FOUNDED 1949 · MOE-AFFILIATED 211 AND DOUBLE FIRST-CLASS / 56 MAJORS, 35 IN LANGUAGES, 54 LANGUAGES TAUGHT / HSK 4 AT 180 OR HSK 5 AT 180 / CSCA FOR EVERY APPLICANT",
    "h1_zh": "上海外国语大学 2027 年国际学生本科",
    "h1_en": "Shanghai International Studies University: 2027 bachelor's programmes for international students",
    "sub_zh": "上海虹口·松江校区 · 本科 4 年 · 中文授课，语言类 35 个 · 申请制与入学考试两条通道",
    "sub_en": "Hongkou and Songjiang campuses, Shanghai · four years · Chinese-taught, 35 language majors · two routes: application review or entrance exam",
    "desc_zh": "上海外国语大学 2027 年国际学生本科：56 个本科专业中语言类 35 个、非语言类 21 个，分 12 个专业群。中文学院/国际文化交流学院的汉语言、汉语国际教育、国际经济与贸易（汉语）以材料审核录取，2027 年 7 月 18 日截止（3 月插班 2026 年 12 月 30 日）；其他学院 2027 年 4 月 15 日截止，4 月最后一周入学考试。汉语言等三个专业 HSK 4 级 180，其他专业 HSK 5 级 180，全员提交 CSCA。学费汉语言 22,000 元、其他专业 24,800 元一年，申请费 500 元或 750 元。",
    "desc_en": "Shanghai International Studies University opens 2027 bachelor's admissions with 56 majors — 35 in languages and 21 in other fields, grouped into 12 schools. Chinese Language, Teaching Chinese to Speakers of Other Languages and International Economics and Trade (Chinese) in the Chinese Studies college are admitted on documents by 18 July 2027 (March transfer entry 30 December 2026); other colleges close 15 April 2027 with an entrance exam in the last week of April. The three document-route majors ask HSK 4 at 180, all others HSK 5 at 180, and everyone submits CSCA. Tuition is 22,000 RMB for Chinese Language and 24,800 RMB for other majors a year; the application fee is 500 or 750 RMB.",
    "lead_zh": "**两条门，两种时间**：材料审核的三个专业开到 **7 月 18 日**，要考入学考试的其他专业 **4 月 15 日**关门。HSK 四级能进的是汉语言、汉语国际教育、国际经济与贸易（汉语）——其余都要 **HSK 五级 180**。还有一点容易忽视：**不能申请自己的母语语种专业**，韩国学生不能报朝鲜语。",
    "lead_en": "**Two doors, two timetables**: the three document-review majors stay open until **18 July**, while every other major closes on **15 April** with an entrance exam. HSK 4 opens Chinese Language, Teaching Chinese to Speakers of Other Languages and International Economics and Trade (Chinese); everything else asks **HSK 5 at 180**. One rule is easy to miss: **you cannot apply for a major in your own native language**, so a Korean applicant cannot choose Korean studies.",
    "tags_zh": ["申请制 7 月 18 日 · 考试制 4 月 15 日", "HSK 4 级 180 / 5 级 180", "56 个专业 · 语言 35 · 授课语言 54 种"],
    "tags_en": ["18 July document route, 15 April exam route", "HSK 4 at 180 or HSK 5 at 180", "56 majors, 35 in languages"],
    "facts_zh": [
        ("学校", "**上海外国语大学（SISU）** · 1949 年 12 月创建，新中国成立后第一所高等外语学府 · 教育部直属 · **211 工程·双一流** · 上海**虹口·松江**两个校区"),
        ("规模", "**56 个本科专业**（语言类 **35** 个·非语言类 **21** 个）· **12 个专业群** · 授课语言 **54 种** · **学制 4 年**"),
        ("申请时间（申请制）", "中文学院/国际文化交流学院：汉语言、汉语国际教育、国际经济与贸易（汉语）· **2027-07-18** 截止 · 3 月插班 **2026-12-30**"),
        ("申请时间（考试制）", "其他学院：金融、会计、国际经济与贸易、数据科学与大数据技术、精算、法学、政治学、外交、外语、新闻、管理、教育、语言学等 · **2027-04-15** 截止 · **4 月最后一周**入学考试"),
        ("申请资格", "高中毕业及以上 · **满 18 周岁、35 周岁以下**（至 2027-09-01 未满 18 周岁须交《监护人保证书》，监护人须为中国大陆居住、有经济收入的成年人）· 非中国籍，符合教外函〔2020〕12 号"),
        ("国籍要求", "父母一方为中国公民或原为中国公民者：**2023-05-01~2027-04-30 在外国实际居住 2 年以上**（一年住满 9 个月按一年计，以出入境签章为准）"),
        ("语言（中文）", "中文学院三个专业 **HSK 4 级 180** · 其他专业 **HSK 5 级 180** · **不得申请母语语种专业**（例：韩国学生不能报朝鲜语）"),
        ("CSCA", "**全体必考** · 专业中文＋数学 · 数据科学与大数据技术（自然语言处理与金融大数据）加考 **物理或化学（二选一）** · ⚠️ 简章专业表把汉语言专业只列「数学」，与总则「专业中文和数学」的句子不同——申请前向学校确认"),
        ("学费", "**汉语言专业 22,000 元/年** · **其他专业 24,800 元/年**"),
        ("申请费", "申请制 **500 元**（境外 75 美元）· 考试制 **750 元**（境外 125 美元）· 提交后不退"),
        ("插班（编入）", "汉语言·汉语国际教育：HSK 4 级 195＋1 学期 → 一年级第二学期 · HSK 5 级 180＋1 年 → 二年级 · HSK 5 级 210＋1·2 年级 → 三年级 · 国际经济与贸易（汉语）：HSK 5 级 180＋经济类 1 学期 → 一年级第二学期 · HSK 6 级 180＋1 年 → 二年级"),
        ("插班考试", "线上 14:00 · 一年级第二学期 **2027-01-19** · 二·三年级 **2027-07-06 / 08-10** · 成绩合格且原课成绩良好者入相应年级"),
        ("材料", "高中毕业证与全学年成绩单（原件或公证本，中文或英文）· HSK 成绩 · CSCA 成绩 · 护照复印件 · 无犯罪记录证明 · 在中国高中毕业者加交父母护照复印件 · 原中国籍者交国籍及海外居住材料"),
        ("住宿", "**录取后按通知预订** · 虹口校区按录取邮件与系统通知 · 松江校区按申请时指定链接下载住宿预约书上传"),
    ],
    "facts_en": [
        ("University", "**Shanghai International Studies University (SISU)** · founded December 1949, the first higher foreign-language institute of the PRC · under the Ministry of Education · **Project 211 and Double First-Class** · Hongkou and Songjiang campuses in Shanghai"),
        ("Scale", "**56 bachelor's majors** (**35** in languages, **21** in other fields) · **12 programme groups** · **54 languages** taught · **four years**"),
        ("Document route", "Chinese Studies college: Chinese Language, Teaching Chinese to Speakers of Other Languages, International Economics and Trade (Chinese) · closes **18 July 2027** · March transfer entry closes **30 December 2026**"),
        ("Exam route", "All other colleges: Finance, Accounting, International Economics and Trade, Data Science and Big Data Technology, Actuarial Science, Law, Politics, Diplomacy, foreign languages, Journalism, Management, Education, Linguistics and more · closes **15 April 2027** · entrance exam in the **last week of April**"),
        ("Eligibility", "Senior high school diploma or above · **aged 18 to under 35** (under 18 by 1 September 2027 must submit a guardian guarantee; the guardian must be an adult living in mainland China with income) · non-Chinese nationality under MOE Document 12 (2020)"),
        ("Nationality rule", "Where a parent is Chinese or the applicant was formerly Chinese: **two years actually lived abroad between 1 May 2023 and 30 April 2027** (nine months in a year counts as a year, per entry and exit stamps)"),
        ("Chinese language", "The three Chinese Studies college majors: **HSK 4 at 180** · other majors: **HSK 5 at 180** · **cannot apply for a major in your native language** (a Korean applicant cannot choose Korean)"),
        ("CSCA", "**Required of everyone** · Professional Chinese plus Mathematics · Data Science and Big Data Technology (NLP and financial big data) adds **Physics or Chemistry** · Note: the programme table lists only Mathematics for Chinese Language while the general clause names Professional Chinese and Mathematics — confirm with the university before applying"),
        ("Tuition", "**Chinese Language 22,000 RMB a year** · **other majors 24,800 RMB a year**"),
        ("Application fee", "Document route **500 RMB** (75 USD from abroad) · exam route **750 RMB** (125 USD) · non-refundable"),
        ("Transfer entry", "Chinese Language and TCSOL: HSK 4 at 195 plus one semester enters year one, second semester · HSK 5 at 180 plus one year enters year two · HSK 5 at 210 plus one or two years enters year three · International Economics and Trade (Chinese): HSK 5 at 180 plus one semester of economics enters year one, second semester · HSK 6 at 180 plus one year enters year two"),
        ("Transfer exam", "Online at 14:00 · year one, second semester **19 January 2027** · years two and three **6 July / 10 August 2027** · a pass plus good previous grades admits you to the matching year"),
        ("Documents", "High-school certificate and full transcripts (original or notarised, Chinese or English) · HSK results · CSCA results · passport copy · non-criminal record certificate · applicants who finished high school in China add their parents' passport copies · former Chinese nationals add nationality and overseas-residence papers"),
        ("Accommodation", "**Booked after admission per notice** · Hongkou campus follows the admission email and system notice · Songjiang campus uses the accommodation booking form linked at application"),
    ],
    "secs_zh": [
        {"id": "calendar", "label": "CALENDAR", "h": "两扇门：7 月 18 日和 4 月 15 日", "body": [
            ("table", {"head": ["通道", "学院·专业", "截止", "下一步"], "rows": [
                ["申请制（材料审核）", "中文学院/国际文化交流学院：汉语言（经贸类·中英双语·汉学与中国学）· 汉语国际教育 · 国际经济与贸易（汉语）", "**2027-07-18**", "3 月插班 **2026-12-30** 截止"],
                ["考试制（入学考试）", "国际金融贸易学院·法学院·国际关系与公共事务学院·外语各学院·新闻传播学院·国际工商管理学院·国际教育学院·语言科学研究院等", "**2027-04-15**", "**4 月最后一周**入学考试（中文面试，英文笔试与面试）"],
            ]}),
            ("p", "简章把 2027 年秋季一年级入学分成两条通道：**中文学院/国际文化交流学院**三个专业只看材料，能拖到 **7 月 18 日**；其他学院 4 月 15 日关门，之后在 4 月最后一周考试。同一年级的入学只有一次，选错通道就要等 2028 年。"),
            ("note", "3 月插班（编入）的申请另在 **2026 年 12 月 30 日**截止，与秋季新生不是同一批。"),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 四级只开三个专业，其余要五级", "body": [
            ("table", {"head": ["通道", "HSK", "对应专业"], "rows": [
                ["中文学院（申请制）", "**HSK 4 级 180**", "汉语言 · 汉语国际教育 · 国际经济与贸易（汉语）"],
                ["其他学院（考试制）", "**HSK 5 级 180**", "金融·会计·数据科学·法学·外交·外语·新闻·管理·教育·语言学等"],
            ]}),
            ("p", "**CSCA 是全体必考**。总则写「专业中文和数学」，数据科学与大数据技术（自然语言处理与金融大数据）再加 **物理或化学** 一门。简章附的专业表把汉语言一栏只列了「数学」，与总则表述不同，所以汉语言专业的 CSCA 科目要先向学校确认。"),
            ("p", "**母语语种专业不能报**。简章明确「不招收母语为该语种的学生」，韩国学生不能报朝鲜语，可以选择英语、其他外语、国际经济与贸易（汉语）或新闻·经营类。"),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "十二个专业群，语言 35 个加非语言 21 个", "body": [
            ("p", "56 个本科专业分在 **12 个专业群**：**欧洲语学院**（德语·法语·西班牙语·葡萄牙语·意大利语）、**俄罗斯东欧中亚学院**（俄语）、**东方语学院**（阿拉伯语·朝鲜语等）、**日本文化经济学院**（日语·国际经济与贸易（日语））、**英语学院**（英语·翻译）、**国际教育学院**（教育技术学·英语（教育）·商务英语）、**法学院**（法学）、**国际关系与公共事务学院**（政治学与行政学·国际政治·外交学）、**新闻传播学院**（新闻传播学类）、**国际工商管理学院**（管理科学与工程类·工商管理类）、**国际金融贸易学院**（金融学·会计学·国际经济与贸易·数据科学与大数据技术·精算学）、**语言科学研究院**（语言学）。"),
            ("p", "语言类 35 个、非语言类 21 个——这批数据与「授课语言 54 种」放在一起，就是上外的底子：**想读外语、外交、新闻或国际贸易的人，能在这里找到语种对口的四年**。"),
        ]},
        {"id": "transfer", "label": "TRANSFER", "h": "插班：HSK 和已修学期决定年级", "body": [
            ("table", {"head": ["目标年级", "汉语言·汉语国际教育", "国际经济与贸易（汉语）"], "rows": [
                ["一年级第二学期", "HSK 4 级 195＋汉语言本科 1 学期以上", "HSK 5 级 180＋经济类本科 1 学期以上"],
                ["二年级", "HSK 5 级 180＋汉语言本科 1 年以上", "HSK 6 级 180＋经济类本科 1 年以上"],
                ["三年级", "HSK 5 级 210＋汉语言本科 1·2 年级以上", "—"],
            ]}),
            ("p", "插班也要参加线上考试：**一年级第二学期 2027 年 1 月 19 日**，**二·三年级 7 月 6 日或 8 月 10 日下午 2 点**。成绩合格且原学校课程成绩良好，才进入对应年级。"),
            ("note", "插班申请走的是中文学院的申请制通道，3 月入学的截止日是 2026 年 12 月 30 日。"),
        ]},
        {"id": "money", "label": "MONEY", "h": "学费和报名费按授课语言与通道分", "body": [
            ("table", {"head": ["项目", "金额", "备注"], "rows": [
                ["学费（汉语言）", "**22,000 元/年**", "语言类中的汉语言专业"],
                ["学费（其他专业）", "**24,800 元/年**", "其余全部本科专业"],
                ["报名费（申请制）", "**500 元** / 75 美元", "提交后不退"],
                ["报名费（考试制）", "**750 元** / 125 美元", "提交后不退"],
                ["住宿", "录取后按通知预订", "虹口·松江两校区方式不同"],
            ]}),
            ("p", "学费是按年交，语言类和非语言类专业只差 2,800 元——**选择上外时，预算的差别不在专业，而在通道**：申请制报名费 500 元，考试制 750 元。"),
            ("note", "中国留学基金委、上海市政府奖学金等另行申请；这份 2027 本科简章没有列校级奖学金的金额。"),
        ]},
    ],
    "secs_en": [
        {"id": "calendar", "label": "CALENDAR", "h": "Two doors: 18 July and 15 April", "body": [
            ("table", {"head": ["Route", "College and majors", "Deadline", "Next step"], "rows": [
                ["Document review", "Chinese Studies college: Chinese Language (business, Chinese-English bilingual, Sinology and Chinese studies) · TCSOL · International Economics and Trade (Chinese)", "**18 July 2027**", "March transfer entry closes **30 December 2026**"],
                ["Entrance exam", "International Finance and Trade · Law · International Relations and Public Affairs · foreign-language colleges · Journalism · Business Administration · Education · Linguistics and more", "**15 April 2027**", "Entrance exam in the **last week of April** (Chinese interview, English written test and interview)"],
            ]}),
            ("p", "The 2027 autumn first-year intake is split across two routes: three majors in the **Chinese Studies college** are decided on documents and stay open to **18 July**, while all other colleges close on 15 April and hold the exam in the last week of April. There is one first-year entry a year, so choosing the wrong route means waiting for 2028."),
            ("note", "Applications for the March transfer entry close separately on **30 December 2026**, a different round from autumn first-year admission."),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 4 opens three majors; the rest need HSK 5", "body": [
            ("table", {"head": ["Route", "HSK", "Majors"], "rows": [
                ["Chinese Studies college (documents)", "**HSK 4 at 180**", "Chinese Language · TCSOL · International Economics and Trade (Chinese)"],
                ["Other colleges (exam)", "**HSK 5 at 180**", "Finance, Accounting, Data Science, Law, Diplomacy, foreign languages, Journalism, Management, Education, Linguistics and more"],
            ]}),
            ("p", "**CSCA is required of every applicant.** The general clause names Professional Chinese and Mathematics, and Data Science and Big Data Technology (NLP and financial big data) adds **Physics or Chemistry**. The programme table attached to the guide lists only Mathematics for Chinese Language, which differs from the general clause, so confirm the CSCA subjects for Chinese Language with the university first."),
            ("p", "**You cannot apply for a major in your own native language.** The guide excludes native speakers of the language taught, so a Korean applicant cannot choose Korean and instead turns to English, another foreign language, International Economics and Trade (Chinese), or Journalism and Business."),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "Twelve programme groups, 35 language majors and 21 others", "body": [
            ("p", "The 56 majors are grouped into **12 programme groups**: the **College of European and Latin American Studies** (German, French, Spanish, Portuguese, Italian), the **School of Russian and Eurasian Studies** (Russian), the **School of Asian and African Studies** (Arabic, Korean and others), the **School of Japanese Studies** (Japanese, International Economics and Trade (Japanese)), the **School of English Studies** (English, Translation), the **School of Education** (Educational Technology, English (Education), Business English), the **Law School**, the **School of International Relations and Public Affairs** (Politics and Public Administration, International Politics, Diplomacy), the **School of Journalism and Communication**, the **School of Business and Management** (Management Science and Engineering; Business Administration), the **School of International Finance and Trade** (Finance, Accounting, International Economics and Trade, Data Science and Big Data Technology, Actuarial Science) and the **Institute of Linguistics**."),
            ("p", "35 language majors and 21 others, beside **54 languages taught** — that is the core of SISU: applicants aiming at languages, diplomacy, journalism or international trade find a four-year match for their language here."),
        ]},
        {"id": "transfer", "label": "TRANSFER", "h": "Transfer entry: HSK and completed semesters decide the year", "body": [
            ("table", {"head": ["Target year", "Chinese Language / TCSOL", "International Economics and Trade (Chinese)"], "rows": [
                ["Year one, second semester", "HSK 4 at 195 plus one semester of Chinese Language", "HSK 5 at 180 plus one semester of economics"],
                ["Year two", "HSK 5 at 180 plus one year of Chinese Language", "HSK 6 at 180 plus one year of economics"],
                ["Year three", "HSK 5 at 210 plus years one and two of Chinese Language", "—"],
            ]}),
            ("p", "Transfer applicants also sit an online exam: **19 January 2027** for year one, second semester, and **6 July or 10 August at 14:00** for years two and three. A pass plus good previous grades admits you to the matching year."),
            ("note", "Transfer applications use the Chinese Studies college document route; the March entry closes on 30 December 2026."),
        ]},
        {"id": "money", "label": "MONEY", "h": "Tuition and fees differ by language and route", "body": [
            ("table", {"head": ["Item", "Amount", "Note"], "rows": [
                ["Tuition (Chinese Language)", "**22,000 RMB a year**", "the language-list Chinese major"],
                ["Tuition (other majors)", "**24,800 RMB a year**", "all other bachelor's majors"],
                ["Application fee (documents)", "**500 RMB** / 75 USD", "non-refundable"],
                ["Application fee (exam)", "**750 RMB** / 125 USD", "non-refundable"],
                ["Accommodation", "booked after admission per notice", "Hongkou and Songjiang differ"],
            ]}),
            ("p", "Tuition is charged by the year and differs by only 2,800 RMB between language and other majors — **the budget difference at SISU is the route, not the major**: 500 RMB for the document route, 750 RMB for the exam route."),
            ("note", "CSC and Shanghai government scholarships are applied for separately; this 2027 bachelor's guide lists no university scholarship amounts."),
        ]},
    ],
    "sources": [
        {"url": "https://www.oisa.shisu.edu.cn/index.php/index/lxxm/cid/87.html", "label_zh": "上海外国语大学 留学生办公室 — 2027 年外国留学生本科招生简章", "label_en": "SISU International Students Office — 2027 undergraduate admission guide"},
        {"url": "https://cafe.daum.net/nihaoabroad/Oul3/1003", "label_zh": "다음 카페 요강 글 (Oul3/1003)", "label_en": "Cafe post (Oul3/1003)", "kind": "cafe"},
    ],
},

# ────────────────────────────────────────────────────────────── 지난대 학부
{
    "slug": "jinan-univ-undergrad-2027",
    "cat": "undergrad",
    "order": 76,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3/1007",
    "checked": "2026. 12. 18",
    "title_zh": "暨南大学 2027 本科（华人及其他外籍学生）— 111 个专业，第一轮 2 月 28 日、第二轮 5 月 31 日截止",
    "title_en": "Jinan University 2027 bachelor's for overseas Chinese and foreign students — 111 majors, 28 February and 31 May rounds",
    "crumb_zh": "暨南大学 本科（2027）",
    "crumb_en": "Jinan University (bachelor's, 2027)",
    "eyebrow_zh": "广州·深圳·珠海五校区 · 1906 年创办「华侨最高学府」· 211·双一流 / HSK 5 级 180 / 全英文国际学院 IELTS 5.5·TOEFL 80 / 报名费 500 元",
    "eyebrow_en": "FIVE CAMPUSES IN GUANGZHOU, SHENZHEN, ZHUHAI · FOUNDED 1906, 'THE TOP SCHOOL FOR OVERSEAS CHINESE' · 211 AND DOUBLE FIRST-CLASS / HSK 5 AT 180 / ENGLISH-TAUGHT INTERNATIONAL SCHOOL IELTS 5.5 OR TOEFL 80 / 500 RMB FEE",
    "h1_zh": "暨南大学 2027 年招收华人及其他外籍学生（来华留学生）本科",
    "h1_en": "Jinan University: 2027 bachelor's admissions for overseas Chinese and other foreign students",
    "sub_zh": "广东广州·深圳·珠海三地五校区 · 本科 4 年（临床医学 6 年）· 111 个本科专业 · 申请审核与两校联招考试两条路",
    "sub_en": "Three cities, five campuses: Guangzhou, Shenzhen and Zhuhai · four years (Clinical Medicine six) · 111 bachelor's majors · application review or the joint entrance exam",
    "desc_zh": "暨南大学 2027 年招收华人及其他外籍学生（来华留学生）本科：111 个本科专业，申请审核入学 2027 年 1 月 1 日至 2 月 28 日、4 月 1 日至 5 月 31 日两轮；两校联招 3 月 1 日至 15 日报名，5 月 29 日至 30 日考试。中文授课 HSK 5 级 180，全英文国际学院 IELTS 5.5、TOEFL iBT 80 或 SAT 1030。18 至 25 周岁，高中毕业，全员提交 CSCA 成绩。学费专业学院 19,000 元起、国际学院 28,000 元起，报名费 500 元，宿舍每年 975 至 6,000 元。",
    "desc_en": "Jinan University's 2027 bachelor's admissions for overseas Chinese and foreign students cover 111 majors, with application review in two rounds (1 January to 28 February and 1 April to 31 May 2027) and the JNU-Huaqiao joint entrance exam registered 1 to 15 March and sat 29 to 30 May. Chinese-taught majors ask HSK 5 at 180; the all-English International School takes IELTS 5.5, TOEFL iBT 80 or SAT 1030. Applicants are 18 to 25 with a high-school diploma and submit CSCA results. Tuition starts at 19,000 RMB in the faculties and 28,000 RMB in the International School, the application fee is 500 RMB and dormitories cost 975 to 6,000 RMB a year.",
    "lead_zh": "**两轮材料审核＋一次联招考试**：材料审核第一轮 **2 月 28 日**、第二轮 **5 月 31 日**，两轮条件相同，一轮就够；想走考试的学生 3 月 1 日起报名 **两校联招**，3 月 18 日至 26 日必须本人到石牌校区现场确认，**5 月 29 日至 30 日**考试。中文授课要 **HSK 五级 180**，全英文国际学院要 **IELTS 5.5（各 5.0 以上）或 TOEFL 80**。",
    "lead_en": "**Two document-review rounds and one joint exam**: round one closes on **28 February** and round two on **31 May**, with the same conditions, so one round is enough. Those choosing the exam register for the **JNU-Huaqiao joint entrance exam** from 1 March, must confirm in person at the Shipai campus between 18 and 26 March, and sit the exam on **29 and 30 May**. Chinese-taught majors ask **HSK 5 at 180**; the all-English International School asks **IELTS 5.5 (5.0 in each section) or TOEFL 80**.",
    "tags_zh": ["材料审核 2 月 28 日 · 5 月 31 日", "HSK 5 级 180 / IELTS 5.5", "111 个专业 · 全英文 8 个"],
    "tags_en": ["Document review 28 February and 31 May", "HSK 5 at 180 or IELTS 5.5", "111 majors, 8 in English"],
    "facts_zh": [
        ("学校", "**暨南大学** · 1906 年创办 · **「华侨最高学府」** · 国家双一流建设高校 · 广东省高水平大学重点建设高校 · 广州·深圳·珠海**三地五校区** · **111 个本科专业**（国家级一流专业建设点 52 个）· 药学双一流"),
        ("招生对象", "**华人及其他外籍学生（来华留学生，非中国籍公民）** · 品行端正·无犯罪记录·身心健康"),
        ("申请时间（申请审核）", "**第一轮 2027-01-01 ~ 02-28** · **第二轮 2027-04-01 ~ 05-31**（两轮条件·流程相同，交一次即可）"),
        ("申请时间（两校联招）", "网上报名 **2027-03-01 ~ 15** · 现场确认 **03-18 ~ 26**（暨南大学**石牌校区**，须本人；未确认预报名自动失效）· 考试 **05-29 ~ 30**"),
        ("学制", "**4 年** · 临床医学 **6 年** · 预防医学·口腔医学·中医学 **5 年** · 预科 1 年"),
        ("申请资格", "高中毕业或同等学历 · **18 ~ 25 周岁** · 非中国籍 · 无犯罪记录·品行端正·身心健康的华人及其他外籍学生"),
        ("国籍要求", "父母双方或一方为中国公民并定居外国，或原大陆·港澳台居民移民取得外国国籍者：**外国护照或国籍证明 4 年以上**，且 **2023-05-01~2027-04-30 在外实际居住 2 年以上**（一年住满 9 个月按一年计）"),
        ("语言（中文）", "中文授课专业 **HSK 5 级 180 以上**"),
        ("语言（英文）", "国际学院全英文专业：**IELTS 5.5（各部分 5.0 以上）· TOEFL iBT 80（2026-01-21 起考试须 4 分）· SAT 1030 以上** 三选一 · 语言成绩 **2 年内**有效"),
        ("CSCA", "报名材料必交 **CSCA 成绩单** · 科目按《2027 年招生专业与考试科目一览表》：文科中文＋数学 / 理科中文＋数学＋物理（化学）/ 国际学院全英文：数学等"),
        ("学费（专业学院）", "文经管类 **19,000 元/年** · 理工·外语·体育 **22,000** · 医药学 **25,000** · 艺术类 **24,000**（戏剧影视导演·录音艺术·播音与主持艺术 **29,000**）"),
        ("学费（国际学院）", "全英文 **文经管 28,000** · **会计学 32,000**（含加拿大 CGA 课程）· **理工 30,000** · **医学 40,000** · 华文学院 **22,000** · 预科 A **32,800**·B **34,800**·国际预科 **17,000**（元/学年）"),
        ("住宿", "广州石牌 **975 ~ 4,000** · 广州番禺 **1,440** · 广州广园东 **6,000** · 珠海 **1,700** · 深圳 **2,600**（元/学年）· 房间有床·行李架·衣柜·写字台·椅子·电话·网络插口·空调·卫生间，**不提供包房**"),
        ("报名费", "**500 元/人**（不退）· 医疗保险入学时统一自费购买"),
        ("材料", "**9 种**：在线报名表（lxlz.jnu.edu.cn）· 护照复印件（信息页及全部签证盖章页）· CSCA 成绩单 · 毕业证与高中各学年成绩单（标准化考试成绩有则交）· 语言成绩 · 个人陈述 · **推荐信 1 封**（海外招生处·使领馆·侨团侨社·侨界知名人士·毕业高中）· 无犯罪记录证明（6 个月内）· 其他（国籍材料）"),
        ("奖学金", "**6 种**：中国政府奖学金（使领馆，通常在 11 月~次年 4 月）· 广东省政府来粤留学生奖学金（直接申请，优秀学生第一学年 **1 万元**）· 暨南大学-中国科技发展基金会华人新生奖学金（每人 **3 万元**，按 CSCA 成绩评选）· 国务院侨务办公室华文教育本科专业奖学金（毕业后回所在国从事华文教育 4 年协议）· 丝绸之路中国政府奖学金（CSC 系统＋暨大系统同步）· 国际中文教师奖学金汉语国际教育专业（chinese.cn＋暨大系统同步）"),
        ("全英文国际学院 (8 专业)", "番禺校区：国际经济与贸易·会计学·金融学·药学·计算机科学与技术·国际新闻与传播 · 石牌校区：食品营养与健康·临床医学（6 年）"),
        ("2027 新增专业", "**6 个**：区域国别学·智能感知工程·高分子材料与工程·通信工程·新能源科学与工程·低空技术与工程（以 * 标注）"),
        ("体检与调整", "医药类专业（临床医学·预防医学·口腔医学·中医学·护理学·药学·中药学·生物制药）新生体检发现**色盲色弱**，调整至医药类以外专业 · 体育教育·播音·书法学·动画·戏剧影视导演·戏剧影视文学·录音艺术原则上须**第一志愿**报考并交作品或获奖证书"),
    ],
    "facts_en": [
        ("University", "**Jinan University** · founded 1906 · known as **the top school for overseas Chinese** · national Double First-Class university · Guangdong high-level university · **five campuses in Guangzhou, Shenzhen and Zhuhai** · **111 bachelor's majors** (52 national first-class programmes) · pharmacy is a Double First-Class discipline"),
        ("Who may apply", "**Overseas Chinese and other foreign students (non-Chinese citizens)** · good conduct, no criminal record, sound health"),
        ("Application review", "**Round 1: 1 January to 28 February 2027** · **Round 2: 1 April to 31 May 2027** (same conditions; one round is enough)"),
        ("Joint exam", "Online registration **1 to 15 March 2027** · in-person confirmation **18 to 26 March** at the **Shipai campus** (the applicant in person; unconfirmed pre-registrations lapse) · exam **29 to 30 May**"),
        ("Length", "**Four years** · Clinical Medicine **six** · Preventive Medicine, Stomatology and Chinese Medicine **five** · preparatory year one"),
        ("Eligibility", "Senior high school diploma or equivalent · **aged 18 to 25** · non-Chinese citizen · no criminal record, good conduct, sound health"),
        ("Nationality rule", "Where both or one parent is a Chinese citizen settled abroad, or a former mainland, Hong Kong, Macao or Taiwan resident naturalised abroad: **four years or more of foreign nationality** and **two years actually lived abroad between 1 May 2023 and 30 April 2027** (nine months in a year counts as a year)"),
        ("Chinese track", "Chinese-taught majors: **HSK 5 at 180 or above**"),
        ("English track", "International School all-English majors: **IELTS 5.5 (5.0 in each part), TOEFL iBT 80 (4 on tests taken from 21 January 2026) or SAT 1030** · language scores valid for **two years**"),
        ("CSCA", "**CSCA report required in the application** · subjects per the 2027 programme and subject table: liberal-arts Chinese plus Mathematics, science Chinese plus Mathematics plus Physics or Chemistry, and Mathematics and others for the all-English International School"),
        ("Tuition (faculties)", "Humanities, economics and management **19,000 RMB a year** · science, engineering, languages and sport **22,000** · medicine and pharmacy **25,000** · arts **24,000** (Directing, Recording Arts and Broadcasting **29,000**)"),
        ("Tuition (International School)", "All-English **humanities, economics and management 28,000** · **accounting 32,000** (includes the Canadian CGA programme) · **science and engineering 30,000** · **medicine 40,000** · College of Chinese Language and Culture **22,000** · preparatory A **32,800**, B **34,800**, international preparatory **17,000** (RMB a year)"),
        ("Accommodation", "Guangzhou Shipai **975 to 4,000** · Guangzhou Panyu **1,440** · Guangzhou Guangyuan East **6,000** · Zhuhai **1,700** · Shenzhen **2,600** RMB a year · rooms have bed, luggage rack, wardrobe, desk, chair, telephone, internet socket, air conditioning and bathroom; **no private rooms**"),
        ("Application fee", "**500 RMB** per person (non-refundable) · medical insurance bought separately at enrolment"),
        ("Documents", "**Nine items**: online form (lxlz.jnu.edu.cn) · passport copy (photo page and all visa and stamp pages) · CSCA report · diploma and high-school transcripts (plus SAT, ACT, A-Level, AP or IB if held) · language scores · personal statement · **one reference letter** (from an overseas admissions office, embassy or consulate, overseas Chinese organisation, prominent community figure or your high school) · non-criminal record certificate (within six months) · other nationality papers"),
        ("Scholarships", "**Six schemes**: Chinese Government Scholarship (embassies, usually November to April) · Guangdong Provincial Scholarship (apply directly; **10,000 RMB** for the first year for strong students) · JNU-China Science and Technology Development Foundation New Overseas Chinese Student Scholarship (**30,000 RMB** each, on CSCA results) · Overseas Chinese Affairs Office Chinese-language education scholarship (four-year teaching agreement after graduation) · Silk Road Chinese Government Scholarship (CSC system and JNU system together) · International Chinese Language Teachers Scholarship for TCSOL (chinese.cn and JNU system together)"),
        ("All-English International School (8)", "Panyu campus: International Economics and Trade, Accounting, Finance, Pharmacy, Computer Science and Technology, International Journalism and Communication · Shipai campus: Food Nutrition and Health, Clinical Medicine (six years)"),
        ("New in 2027", "**Six majors**: Regional and Country Studies, Intelligent Perception Engineering, Polymer Materials and Engineering, Communication Engineering, New Energy Science and Engineering, Low-altitude Technology and Engineering (marked * in the table)"),
        ("Health and portfolios", "Medicine and pharmacy students (Clinical Medicine, Preventive Medicine, Stomatology, Chinese Medicine, Nursing, Pharmacy, Chinese Pharmacy, Biopharmaceuticals) found **colour-blind or colour-weak** at the enrolment check are moved outside medicine and pharmacy · Sport Education, Broadcasting, Calligraphy, Animation, Directing, Dramatic Literature and Recording Arts must normally be **first choice** with a portfolio or awards"),
    ],
    "secs_zh": [
        {"id": "calendar", "label": "CALENDAR", "h": "材料审核两轮，联招考试一轮", "body": [
            ("table", {"head": ["通道", "报名", "考试·确认", "备注"], "rows": [
                ["申请审核入学 · 第一轮", "**2027-01-01 ~ 02-28**", "—", "符合条件的择优录取"],
                ["申请审核入学 · 第二轮", "**2027-04-01 ~ 05-31**", "—", "与第一轮条件相同"],
                ["两校联招考试", "**2027-03-01 ~ 15**", "现场确认 03-18 ~ 26 · 考试 **05-29 ~ 30**", "第一志愿报考暨南大学"],
            ]}),
            ("p", "**材料审核两轮条件相同**，一轮交完就可以，不用两轮都交。两校联招是暨南大学与华侨大学联合招生考试，网上报名后必须本人到 **石牌校区** 现场确认，未确认的预报名自动失效；特殊情况可书面委托一名亲属代办。"),
            ("note", "报名系统为 https://lxlz.jnu.edu.cn。日期如有调整，在暨南大学本科招生网公布。"),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "中文要 HSK 五级 180，全英文要雅思 5.5", "body": [
            ("table", {"head": ["通道", "要求", "备注"], "rows": [
                ["中文授课", "**HSK 5 级 180 以上**", "母语中文或海外华文中学毕业等情况按简章免交"],
                ["国际学院 全英文", "**IELTS 5.5（各 5.0 以上）／TOEFL iBT 80／SAT 1030**", "TOEFL 2026-01-21 起考试须 4 分；成绩 2 年内有效"],
                ["CSCA", "**报名必交成绩单**", "按《2027 招生专业与考试科目一览表》分文·理科"],
            ]}),
            ("p", "暨南大学是「华侨最高学府」，招生对象写明是 **华人及其他外籍学生**。评分线在中文授课里定得不高不低——**HSK 五级 180**，比不少 985 的文科要求低一档；走全英文国际学院的话，**雅思 5.5（每部分 5.0）**就够了。"),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "111 个本科专业，全英文 8 个，2027 新增 6 个", "body": [
            ("p", "学校设 **111 个本科专业**，本科招生覆盖广州石牌、番禺、广园东，珠海、深圳五校区。**全英文授课的国际学院**有 8 个专业：番禺校区的国际经济与贸易、会计学、金融学、药学、计算机科学与技术、国际新闻与传播，石牌校区的食品营养与健康、临床医学（6 年）。"),
            ("p", "2027 年标注 * 的 **新增专业 6 个**：区域国别学、智能感知工程、高分子材料与工程、通信工程、新能源科学与工程、低空技术与工程。"),
            ("p", "**医药类专业**录取后体检若发现色盲色弱，会调整到医药类以外的专业；**体育教育、播音与主持艺术、书法学、动画、戏剧影视导演、戏剧影视文学、录音艺术** 7 个专业原则上须第一志愿报考，并提交作品或获奖证书。"),
        ]},
        {"id": "money", "label": "MONEY", "h": "学费按学院分档，宿舍按校区分档", "body": [
            ("table", {"head": ["学院", "类别", "学费（元/学年）"], "rows": [
                ["专业学院", "文经管类", "**19,000**"],
                ["专业学院", "理工·外语·体育类", "**22,000**"],
                ["专业学院", "医药学类", "**25,000**"],
                ["专业学院", "艺术类", "**24,000**（导演·录音·播音 **29,000**）"],
                ["国际学院（全英文）", "文经管 · 会计学 · 理工 · 医学", "**28,000 · 32,000 · 30,000 · 40,000**"],
                ["华文学院", "各专业", "**22,000**"],
                ["预科", "A 班 · B 班 · 国际预科", "**32,800 · 34,800 · 17,000**"],
            ]}),
            ("table", {"head": ["校区", "宿舍（元/学年）"], "rows": [
                ["广州石牌", "975 ~ 4,000"], ["广州番禺", "1,440"], ["广州广园东", "6,000"], ["珠海", "1,700"], ["深圳", "2,600"],
            ]}),
            ("p", "报名费 **500 元**（不退），医疗保险在入学时统一自费购买。以上收费以 **2027 年广东省物价局核定**为准。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIPS", "h": "六种奖学金，两条直接向学校申请", "body": [
            ("p", "**中国政府奖学金** 通过中国驻当地使领馆申请，通常在 2026 年 11 月至 2027 年 4 月，填表时院校注明「暨南大学」。**广东省政府来粤留学生奖学金** 直接向暨南大学申请，优秀学生第一学年 **1 万元**。**暨南大学-中国科技发展基金会华人新生奖学金** 每人 **3 万元**，按 CSCA 成绩评选。"),
            ("p", "**国务院侨务办公室华文教育本科专业奖学金** 经使领馆或其委托的学校·机构申请，须签订毕业后回所在国从事华文教育满 4 年的协议。**丝绸之路中国政府奖学金** 要在 CSC 系统（studyinchina.csc.edu.cn）和暨大报名系统同步报名；**国际中文教师奖学金（汉语国际教育）** 要在 chinese.cn 和暨大系统同步报名。"),
            ("note", "能同时申请的奖学金以各项目简章为准，一个项目一档。"),
        ]},
        {"id": "docs", "label": "DOCUMENTS", "h": "九种材料，推荐信只要一封", "body": [
            ("list", [
                "**报名表** — 暨南大学报名系统 https://lxlz.jnu.edu.cn 在线填写。",
                "**护照复印件** — 信息页及所有签证·盖章页。",
                "**CSCA 成绩单** — csca.cn 报名并上传。",
                "**毕业证·成绩单** — 高中及以上学历毕业证及高中各学年成绩单；SAT·ACT·A-Level·AP·IB 等有则交。",
                "**语言成绩** — HSK 或雅思·托福，2 年内有效。",
                "**个人陈述** — 自我介绍、过往学习经历及来华学习计划。",
                "**推荐信 1 封** — 暨南大学海外招生处、中国驻外使领馆、侨团侨社、侨界知名人士或毕业高中。",
                "**无犯罪记录证明** — 出具日期在报名日前 6 个月以内。",
                "**其他材料** — 原大陆·港澳台居民入籍者、外国出生取得外籍且父母一方为中国公民者，交国籍证明与近四年出入境记录（截至 2027-04-30）。",
            ]),
            ("p", "应届高中毕业生可先交预毕业证明，入学后验毕业证原件。非中·英文材料需附中文或英文翻译公证件，入学后交原件核验。"),
            ("p", "**预科**：未达到本科录取标准者可读预科。**A 班** 1 年，结业考试合格、品德良好可直升暨大本科；**B 班** 约 **20%** 成绩优秀者可免试保送，其余可考 A 班直升考试或两校联招·全国联招；**国际预科（试验班）** 仅限通过申请审核批次报读的华侨·华人及其他外籍学生。"),
        ]},
    ],
    "secs_en": [
        {"id": "calendar", "label": "CALENDAR", "h": "Two document-review rounds, one joint exam", "body": [
            ("table", {"head": ["Route", "Application", "Exam and confirmation", "Note"], "rows": [
                ["Application review, round 1", "**1 January to 28 February 2027**", "—", "best qualified applicants admitted"],
                ["Application review, round 2", "**1 April to 31 May 2027**", "—", "same conditions as round 1"],
                ["JNU-Huaqiao joint exam", "**1 to 15 March 2027**", "In-person confirmation 18 to 26 March · exam **29 to 30 May**", "JNU as first choice"],
            ]}),
            ("p", "**Both document-review rounds have the same conditions**, so one application is enough. The joint entrance exam is run with Huaqiao University: after registering online, the applicant must confirm **in person at the Shipai campus**; unconfirmed pre-registrations lapse. In special cases one relative may confirm on written authorisation."),
            ("note", "The application system is https://lxlz.jnu.edu.cn. Any date changes are announced on JNU's undergraduate admissions site."),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "Chinese needs HSK 5 at 180; all-English needs IELTS 5.5", "body": [
            ("table", {"head": ["Track", "Requirement", "Note"], "rows": [
                ["Chinese-taught", "**HSK 5 at 180 or above**", "waivers per the guide for native speakers and overseas Chinese schools"],
                ["International School, all-English", "**IELTS 5.5 (5.0 each) / TOEFL iBT 80 / SAT 1030**", "TOEFL taken from 21 January 2026 needs 4; scores valid two years"],
                ["CSCA", "**report required with the application**", "liberal arts or science subjects per the 2027 table"],
            ]}),
            ("p", "Jinan University, the **top school for overseas Chinese**, admits **overseas Chinese and other foreign students**. The Chinese-taught bar of **HSK 5 at 180** sits a notch below many 985 universities in humanities, and the all-English International School takes **IELTS 5.5 with 5.0 in each part**."),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "111 bachelor's majors, 8 in English, 6 new in 2027", "body": [
            ("p", "The university offers **111 bachelor's majors** across five campuses: Guangzhou Shipai, Panyu and Guangyuan East, Zhuhai and Shenzhen. The **all-English International School** has eight majors: International Economics and Trade, Accounting, Finance, Pharmacy, Computer Science and Technology and International Journalism and Communication at Panyu, and Food Nutrition and Health and Clinical Medicine (six years) at Shipai."),
            ("p", "**Six majors are new in 2027** (marked *): Regional and Country Studies, Intelligent Perception Engineering, Polymer Materials and Engineering, Communication Engineering, New Energy Science and Engineering, and Low-altitude Technology and Engineering."),
            ("p", "**Medicine and pharmacy** students found colour-blind or colour-weak at the enrolment medical check are moved outside medicine and pharmacy. Seven programmes — Sport Education, Broadcasting, Calligraphy, Animation, Directing, Dramatic Literature and Recording Arts — normally need to be **first choice** with a portfolio or awards."),
        ]},
        {"id": "money", "label": "MONEY", "h": "Tuition by college, dormitory by campus", "body": [
            ("table", {"head": ["College", "Category", "Tuition (RMB a year)"], "rows": [
                ["Faculties", "humanities, economics and management", "**19,000**"],
                ["Faculties", "science, engineering, languages and sport", "**22,000**"],
                ["Faculties", "medicine and pharmacy", "**25,000**"],
                ["Faculties", "arts", "**24,000** (Directing, Recording Arts, Broadcasting **29,000**)"],
                ["International School (all-English)", "humanities/economics/management · accounting · science/engineering · medicine", "**28,000 · 32,000 · 30,000 · 40,000**"],
                ["College of Chinese Language and Culture", "all majors", "**22,000**"],
                ["Preparatory", "A · B · international preparatory", "**32,800 · 34,800 · 17,000**"],
            ]}),
            ("table", {"head": ["Campus", "Dormitory (RMB a year)"], "rows": [
                ["Guangzhou Shipai", "975 to 4,000"], ["Guangzhou Panyu", "1,440"], ["Guangzhou Guangyuan East", "6,000"], ["Zhuhai", "1,700"], ["Shenzhen", "2,600"],
            ]}),
            ("p", "The application fee is **500 RMB** (non-refundable) and medical insurance is bought separately at enrolment. Fees are subject to **approval by the Guangdong Provincial Price Bureau for 2027**."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIPS", "h": "Six schemes; two go directly to the university", "body": [
            ("p", "The **Chinese Government Scholarship** is applied for through Chinese embassies and consulates, usually from November 2026 to April 2027, naming **Jinan University** as the institution. The **Guangdong Provincial Scholarship** goes directly to JNU and pays **10,000 RMB** in the first year for strong students. The **JNU-China Science and Technology Development Foundation New Overseas Chinese Student Scholarship** pays **30,000 RMB** each on CSCA results."),
            ("p", "The **Overseas Chinese Affairs Office Chinese-language education scholarship** is applied for through embassies or their appointed schools and bodies, with an agreement to teach Chinese for four years back home after graduation. The **Silk Road Chinese Government Scholarship** needs applications in both the CSC system (studyinchina.csc.edu.cn) and JNU's system; the **International Chinese Language Teachers Scholarship (TCSOL)** needs both chinese.cn and JNU's system."),
            ("note", "Combinations of scholarships follow each scheme's own guide; one award per scheme."),
        ]},
        {"id": "docs", "label": "DOCUMENTS", "h": "Nine items, and only one reference letter", "body": [
            ("list", [
                "**Application form** — filled online at https://lxlz.jnu.edu.cn.",
                "**Passport copy** — photo page and all visa and stamp pages.",
                "**CSCA report** — register and upload through csca.cn.",
                "**Diploma and transcripts** — senior high school or higher diploma and all high-school year transcripts; SAT, ACT, A-Level, AP or IB if held.",
                "**Language results** — HSK or IELTS/TOEFL, valid for two years.",
                "**Personal statement** — introduction, past study and study plan in China.",
                "**One reference letter** — from JNU's overseas admissions office, a Chinese embassy or consulate, an overseas Chinese organisation, a prominent community figure or your high school.",
                "**Non-criminal record certificate** — issued within six months before applying.",
                "**Other papers** — former mainland, Hong Kong, Macao or Taiwan residents naturalised abroad, or overseas-born applicants with one Chinese parent, add nationality papers and four years of entry and exit records up to 30 April 2027.",
            ]),
            ("p", "Final-year high-school students may submit a pre-graduation certificate and bring the diploma original to enrolment. Papers not in Chinese or English need notarised translations, and originals are checked after enrolment."),
            ("p", "**Preparatory year**: applicants below the bachelor's bar may enter the preparatory programme. **Class A** takes one year and, on passing the final exam with good conduct, moves straight into a JNU bachelor's programme. **Class B** sends about **20%** of strong students by recommendation; the rest may sit Class A's direct-entry exam or the joint and national entrance exams. The **international preparatory class** is only for overseas Chinese and foreign students applying through the document-review rounds."),
        ]},
    ],
    "sources": [
        {"url": "https://zsb.jnu.edu.cn/2026/1126/c40322a867665/page.htm", "label_zh": "暨南大学本科招生网 — 2027 年招收华人及其他外籍学生（来华留学生）简章", "label_en": "Jinan University undergraduate admissions — 2027 guide for overseas Chinese and foreign students"},
        {"url": "https://lxlz.jnu.edu.cn", "label_zh": "暨南大学本科招生报名系统", "label_en": "Jinan University online application system"},
        {"url": "https://cafe.daum.net/nihaoabroad/Oul3/1007", "label_zh": "다음 카페 요강 글 (Oul3/1007)", "label_en": "Cafe post (Oul3/1007)", "kind": "cafe"},
    ],
},

# ────────────────────────────────────────────────────────────── 베이징화공대 대학원
{
    "slug": "buct-grad-2027",
    "cat": "grad",
    "order": 76,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul2/858",
    "checked": "2026. 12. 18",
    "title_zh": "北京化工大学 2027 国际学生研究生（硕士·博士）— 6 月 30 日截止，须教授接收函，学费 3 万至 3.5 万元",
    "title_en": "Beijing University of Chemical Technology 2027 postgraduate (master's, PhD) — 30 June deadline, supervisor letter required, 30,000–35,000 RMB",
    "crumb_zh": "北京化工大学 研究生（2027）",
    "crumb_en": "Beijing University of Chemical Technology (graduate, 2027)",
    "eyebrow_zh": "北京 · 1958 年创建 · 教育部直属 211·双一流 / 硕士 3 年·博士 4 年 / HSK 4 级 180 / 导师接收函必交 / 6 月 30 日截止",
    "eyebrow_en": "BEIJING · FOUNDED 1958 · MOE-AFFILIATED 211 AND DOUBLE FIRST-CLASS / THREE-YEAR MASTER'S, FOUR-YEAR PhD / HSK 4 AT 180 / SUPERVISOR ACCEPTANCE LETTER REQUIRED / 30 JUNE DEADLINE",
    "h1_zh": "北京化工大学 2027 年国际学生研究生（硕士·博士）",
    "h1_en": "Beijing University of Chemical Technology: 2027 postgraduate programmes for international students",
    "sub_zh": "北京朝阳·昌平校区 · 硕士 3 年·博士 4 年 · 18 个学院 · 化学·材料科学 ESI 世界前 1‰ · 学费 30,000 / 35,000 元",
    "sub_en": "Chaoyang and Changping campuses, Beijing · three-year master's, four-year PhD · 18 colleges · chemistry and materials in the world's top 1‰ by ESI · tuition 30,000 or 35,000 RMB",
    "desc_zh": "北京化工大学 2027 年国际学生研究生（硕士·博士）：学制硕士 3 年、博士 4 年，2027 年 6 月 30 日截止，9 月入学。硕士 35 周岁以下、博士 40 周岁以下；中文授课 HSK 4 级 180，英文授课硕士 TOEFL 85 或 IELTS 6.0、博士 TOEFL 90 或 IELTS 6.5，法语 B2。必须提交北京化工大学导师接收函，否则不能进入候选人名单。学费硕士中文 30,000 元、硕士英文 35,000 元、博士 35,000 元一年，报名费 500 元，住宿双人间 21,600 元一年。中国政府奖学金 B 类 2027 年 3 月，校长奖学金仅招博士、2027 年 6 月截止。",
    "desc_en": "Beijing University of Chemical Technology takes 2027 international postgraduate applications until 30 June 2027 for September entry, with a three-year master's and a four-year PhD. Master's applicants must be under 35 and PhD applicants under 40; Chinese-taught tracks need HSK 4 at 180, English-taught master's TOEFL 85 or IELTS 6.0 and PhD TOEFL 90 or IELTS 6.5, and French tracks B2. A BUCT supervisor acceptance letter is mandatory or the file is not considered. Tuition is 30,000 RMB for a Chinese-taught master's, 35,000 for an English-taught master's and 35,000 for a PhD, the application fee is 500 RMB and a double room costs 21,600 RMB a year. CSC Type B closes in March 2027 and the presidential scholarship, PhD only, in June 2027.",
    "lead_zh": "**这一所学校最大的门槛不是分数，是导师接收函**：没有北京化工大学教授的《外国留学生研究生导师接收函》，材料再齐也进不了候选人名单。语言门槛反而低——中文授课 **HSK 四级 180**；英文授课硕士 **TOEFL 85·IELTS 6.0**，博士 **TOEFL 90·IELTS 6.5**。自费申请 **6 月 30 日**，CSC B 类 **3 月**，校长奖学金（只招博士）**6 月**。",
    "lead_en": "**The biggest bar here is not a score but a supervisor letter**: without a BUCT professor's acceptance letter for international postgraduates, a complete file is still not considered. The language bar is lower — **HSK 4 at 180** for Chinese-taught tracks, **TOEFL 85 or IELTS 6.0** for an English-taught master's and **TOEFL 90 or IELTS 6.5** for a PhD. Self-funded applications close **30 June**, CSC Type B in **March**, and the PhD-only presidential scholarship in **June**.",
    "tags_zh": ["6 月 30 日截止", "导师接收函必交", "硕士 30,000 / 英文 35,000 元"],
    "tags_en": ["30 June deadline", "Supervisor acceptance letter required", "Master's 30,000, English 35,000 RMB"],
    "facts_zh": [
        ("学校", "**北京化工大学（BUCT）** · 1958 年创建 · 教育部直属 · **211 工程·「985」优势学科创新平台·双一流** · 「化学工程与技术」双一流建设学科 · 化学·材料科学·工程学 **ESI 世界前 1‰** · 18 个院系 · 本科 16,000 余人·研究生 10,400 人（博士 2,000 余人）· 170 余所海外机构合作"),
        ("申请时间", "自费 **2027-06-30** 截止 · **2027 年 9 月入学** · 中国政府奖学金 B 类 **2027-03** · 校长奖学金 **2027-06**"),
        ("学制", "硕士 **3 年** · 博士 **4 年**"),
        ("申请资格", "非中国籍、持有效外国私人护照 · 硕士 **35 周岁以下**（学士学位或同等学力）· 博士 **40 周岁以下**（硕士学位或同等学力）· 学习成绩优秀·研究能力优秀 · 符合教外函〔2020〕12 号"),
        ("语言（中文）", "**HSK 4 级 180 以上**"),
        ("语言（英文）", "硕士 **TOEFL 85 / IELTS 6.0** · 博士 **TOEFL 90 / IELTS 6.5** · 或学校认定的同等证明 · 英语母语者免"),
        ("语言（法语）", "**法语 B2** 或同等证明 · 巴黎居里工程师学院「材料与化学工程」用法语＋英语授课 · 法语母语者免"),
        ("流程", "study.buct.edu.cn 注册并激活 → 在线填写·上传材料 → 初审 → 缴纳报名费 → **综合面试** → 预录取（邮件）→ 录取通知书＋JW201/202"),
        ("关键材料", "**北京化工大学外国留学生研究生导师接收函**（模板见申请系统下载专区）— **没有接收函不能成为候选人** · 导师名单：english.buct.edu.cn → Faculty → 按学院检索"),
        ("材料", "**11 种**：个人简历·个人陈述·研究计划（模板）· 护照（照片页·中国签证页）· 公证最高学历证明·公证成绩单（本科及以上，中文或英文）· 教授或副教授推荐信 **2 封** · **导师接收函** · 外国人体格检查表 · 语言证明 · 无犯罪记录证明 · 学术出版物·专利·其他成果（有则优先）· 其他支撑材料"),
        ("学费", "硕士中文授课 **30,000 元/年** · 硕士英文授课 **35,000 元/年** · 博士 **35,000 元/年**"),
        ("其他费用", "报名费 **500 元**（不退）· 保险费 **800 元/年** · 居留许可 **400 元/年** · 银行转账，只收人民币，外币汇款不受理"),
        ("住宿", "朝阳校区 双人间 **10,800 元/学期（21,600 元/年）** · 昌平校区 双人间 10,800 元/学期（21,600 元/年）· 单人间 **12,600 元/学期（25,200 元/年）**"),
        ("奖学金", "中国政府奖学金（A 类·B 类）：免学费·校内住宿费·生活费·综合医保（硕士 **月 3,000 元**·博士 **月 3,500 元**）· 期限 硕士 3 年·博士 4 年 · 年审通过续发 · **B 类**在 study.buct.edu.cn 与 studyinchina.csc.edu.cn 两边提交，机构代码 **10010** · A 类经所在国派遣部门·使馆（通常 11 月~次年 4 月）"),
        ("校长奖学金", "**仅招博士** · 学费·住宿费·生活费 **月 3,500 元**·综合医保 800 元/年 · 4 年 · **2027 年 6 月**截止 · 在 study.buct.edu.cn 申请 · 年审通过续发"),
        ("英文授课硕士方向", "化学工程与技术·材料科学与工程·化学·计算机科学与技术·工商管理·生物工程（各学院 · 中·英文）· 巴黎居里工程师学院 材料与化学工程（法·英）"),
        ("英文授课博士方向", "化学工程与技术·环境科学与工程·材料科学与工程·化学·动力工程及工程热物理·控制科学与工程·管理科学与工程·生物工程（各学院）· 巴黎居里工程师学院 材料与化学工程（法·英）"),
    ],
    "facts_en": [
        ("University", "**Beijing University of Chemical Technology (BUCT)** · founded 1958 · under the Ministry of Education · **Project 211, the '985' Innovation Platform and Double First-Class** · Chemical Engineering and Technology is a Double First-Class discipline · chemistry, materials and engineering stand in the **world's top 1‰** on ESI · 18 colleges · 16,000 undergraduates, 10,400 postgraduates (2,000 PhD) · partnerships with 170 overseas institutions"),
        ("Dates", "Self-funded applications close **30 June 2027** · **September 2027 entry** · CSC Type B **March 2027** · Presidential Scholarship **June 2027**"),
        ("Length", "Master's **three years** · PhD **four years**"),
        ("Eligibility", "Non-Chinese citizen with a valid private passport · master's applicants **under 35** (bachelor's degree) · PhD applicants **under 40** (master's degree) · strong academic record and, for PhD, research ability · MOE Document 12 (2020)"),
        ("Chinese track", "**HSK 4 at 180 or above**"),
        ("English track", "Master's **TOEFL 85 / IELTS 6.0** · PhD **TOEFL 90 / IELTS 6.5** · or an equivalent recognised by the university · waived for native English speakers"),
        ("French track", "**French B2** or equivalent · Materials Science and Chemical Engineering at the Paris Curie Engineer School is taught in French and English · waived for native French speakers"),
        ("Procedure", "Register and activate at study.buct.edu.cn → fill in and upload documents → preliminary check → pay the application fee → **comprehensive interview** → pre-admission by email → admission letter and JW201/202"),
        ("Key document", "**BUCT supervisor acceptance letter for international postgraduates** (template in the application system's download area) — **without it an applicant is not considered** · supervisor lists: english.buct.edu.cn → Faculty → search by college"),
        ("Documents", "**Eleven items**: CV, personal statement and study plan (templates) · passport (photo page and China visa page) · notarised highest degree certificate and transcripts (undergraduate and above, in Chinese or English) · **two recommendation letters** from professors or associate professors · **supervisor acceptance letter** · foreigner physical examination form · language proof · non-criminal record certificate · publications, patents and other achievements (priority if held) · other supporting papers"),
        ("Tuition", "Chinese-taught master's **30,000 RMB a year** · English-taught master's **35,000 RMB a year** · PhD **35,000 RMB a year**"),
        ("Other fees", "Application fee **500 RMB** (non-refundable) · insurance **800 RMB a year** · residence permit **400 RMB a year** · by bank transfer in RMB only; foreign currency is not accepted"),
        ("Accommodation", "Chaoyang campus double room **10,800 RMB a semester (21,600 a year)** · Changping campus double room 10,800 a semester (21,600 a year) · single room **12,600 a semester (25,200 a year)**"),
        ("Chinese Government Scholarship", "Types A and B: tuition, campus accommodation, stipend and comprehensive insurance (master's **3,000 RMB a month**, PhD **3,500**), for three years (master's) or four (PhD), renewed on annual review · **Type B** is submitted in both study.buct.edu.cn and studyinchina.csc.edu.cn, institution code **10010** · Type A through home-country authorities or the embassy, usually November to April"),
        ("Presidential Scholarship", "**PhD applicants only** · tuition, accommodation, stipend **3,500 RMB a month** and insurance 800 RMB a year · four years · closes **June 2027** · applied for at study.buct.edu.cn · renewed on annual review"),
        ("English-taught master's", "Chemical Engineering and Technology · Materials Science and Engineering · Chemistry · Computer Science and Technology · Business Management · Bioengineering (colleges, Chinese-English) · Materials Science and Chemical Engineering at Paris Curie (French-English)"),
        ("English-taught PhD", "Chemical Engineering and Technology · Environmental Science and Engineering · Materials Science and Engineering · Chemistry · Power Engineering and Engineering Thermophysics · Control Science and Engineering · Management Science and Engineering · Bioengineering · Materials Science and Chemical Engineering at Paris Curie (French-English)"),
    ],
    "secs_zh": [
        {"id": "supervisor", "label": "SUPERVISOR", "h": "导师接收函先拿到，再谈其他", "body": [
            ("p", "简章在「申请材料」和「注」里两次强调同一句话：**申请者需提供北京化工大学导师接收函并上传至申请系统，否则申请者不能成为候选人**。这并不是「录取后补交」的材料，而是递交时就要在手里的一张表。"),
            ("ol", [
                "去 **english.buct.edu.cn** 点 Faculty，按学院名称检索导师名单（化学工程学院、材料科学与工程学院、化学学院、生命科学与技术学院、信息科学与技术学院、经济管理学院等）。",
                "给导师写信说明学历背景、研究兴趣和计划，请对方签署《北京化工大学外国留学生研究生导师接收函》（模板在 study.buct.edu.cn 下载专区）。",
                "把接收函和其余 10 项材料一起在 **study.buct.edu.cn** 上传，等初审。",
            ]),
            ("note", "没有接收函的申请直接不进候选人名单；材料不全的申请同样不被受理。"),
        ]},
        {"id": "calendar", "label": "CALENDAR", "h": "自费 6 月 30 日，CSC B 类 3 月，校长奖学金 6 月", "body": [
            ("table", {"head": ["入口", "截止", "备注"], "rows": [
                ["自费（硕士·博士）", "**2027-06-30**", "2027 年 9 月入学"],
                ["中国政府奖学金 B 类（高水平·丝绸之路等）", "**2027-03**", "study.buct.edu.cn ＋ studyinchina.csc.edu.cn 两边提交 · 机构代码 10010"],
                ["中国政府奖学金 A 类", "通常 11 月~次年 4 月", "经所在国派遣部门·中国使领馆"],
                ["北京化工大学校长奖学金", "**2027-06**", "**仅招博士**"],
            ]}),
            ("p", "流程是 **注册并激活账号 → 在线填写·上传材料 → 初审 → 缴纳报名费 → 综合面试 → 预录取（邮件）→ 正式录取通知书和 JW201/202**。自费申请的 6 月 30 日之前，最好把奖学金入口的时间也一起排好：CSC B 类 3 月就关，比自费早三个月。"),
            ("note", "简章注明奖学金竞争激烈，申请越早越有优势；学校按材料评估校长奖学金。"),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 四级就能报，英文授课分硕博两档", "body": [
            ("table", {"head": ["授课语言", "要求", "备注"], "rows": [
                ["中文", "**HSK 4 级 ≥180**", "—"],
                ["英文 · 硕士", "**TOEFL ≥85 / IELTS ≥6.0**", "英语母语者免；学校认定的同等证明可"],
                ["英文 · 博士", "**TOEFL ≥90 / IELTS ≥6.5**", "同上"],
                ["法语", "**法语 B2** 或同等证明", "巴黎居里工程师学院（法语＋英语）"],
            ]}),
            ("p", "化学工程与技术、材料科学与工程、化学、计算机科学与技术、工商管理、生物工程等学院的硕士方向写着「英文/中文」；博士的英文授课方向更多，从环境科学与工程、动力工程及工程热物理、控制科学与工程、管理科学与工程到生物工程都有英文授课。"),
            ("note", "华裔申请者须符合教育部教外函〔2020〕12 号文件规定。"),
        ]},
        {"id": "money", "label": "MONEY", "h": "学费三档，奖学金覆盖学费·住宿·生活费", "body": [
            ("table", {"head": ["项目", "金额（元）"], "rows": [
                ["学费 · 硕士（中文授课）", "**30,000 / 年**"],
                ["学费 · 硕士（英文授课）", "**35,000 / 年**"],
                ["学费 · 博士", "**35,000 / 年**"],
                ["报名费", "**500**（不退）"],
                ["保险费", "**800 / 年**"],
                ["居留许可", "**400 / 年**"],
                ["住宿 · 朝阳 双人间", "**10,800 / 学期（21,600 / 年）**"],
                ["住宿 · 昌平 双人间 / 单人间", "**21,600 / 年 · 25,200 / 年**"],
            ]}),
            ("p", "**中国政府奖学金** 覆盖学费、校内住宿费、生活费和综合医保（硕士 3,000 元/月，博士 3,500 元/月），期限硕士 3 年、博士 4 年；**校长奖学金**同样全包（博士 3,500 元/月），但只招博士。两者都要通过年度评审才能续发。"),
            ("note", "所有费用通过银行转账缴纳，只收人民币，外币汇款不受理。"),
        ]},
    ],
    "secs_en": [
        {"id": "supervisor", "label": "SUPERVISOR", "h": "Get the supervisor letter first, then the rest", "body": [
            ("p", "The guide repeats the same line twice, under documents and under notes: **applicants must provide a BUCT supervisor acceptance letter and upload it to the application system, otherwise they are not considered a candidate**. It is not a document to add after admission — it is a signed form you hold before you submit."),
            ("ol", [
                "Go to **english.buct.edu.cn**, click Faculty and search the supervisor list by college (Chemical Engineering, Materials Science and Engineering, Chemistry, Life Science and Technology, Information Science and Technology, Economics and Management and so on).",
                "Write to a supervisor with your degree background, research interest and plan, and ask for the signed **BUCT Acceptance Letter for International Postgraduate Students** (template in the download area of study.buct.edu.cn).",
                "Upload the letter with the other ten items at **study.buct.edu.cn** and wait for the preliminary check.",
            ]),
            ("note", "Files without a supervisor letter never reach the candidate list, and incomplete files are not accepted either."),
        ]},
        {"id": "calendar", "label": "CALENDAR", "h": "Self-funded 30 June, CSC Type B March, presidential scholarship June", "body": [
            ("table", {"head": ["Entry", "Deadline", "Note"], "rows": [
                ["Self-funded (master's and PhD)", "**30 June 2027**", "September 2027 entry"],
                ["CSC Type B (High Level, Silk Road and others)", "**March 2027**", "Submit in both study.buct.edu.cn and studyinchina.csc.edu.cn · institution code 10010"],
                ["CSC Type A", "usually November to April", "through home-country authorities or the Chinese embassy"],
                ["BUCT Presidential Scholarship", "**June 2027**", "**PhD applicants only**"],
            ]}),
            ("p", "The steps are **register and activate an account → fill in and upload documents → preliminary check → pay the application fee → comprehensive interview → pre-admission by email → admission letter and JW201/202**. Before the 30 June self-funded deadline, line the scholarship doors up too: CSC Type B closes in March, three months earlier."),
            ("note", "The guide notes that scholarships are highly competitive and early applications have an advantage; the presidential scholarship is assessed on the submitted materials."),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 4 is enough; English-taught has two master's and PhD bars", "body": [
            ("table", {"head": ["Language", "Requirement", "Note"], "rows": [
                ["Chinese", "**HSK 4 at 180 or above**", "—"],
                ["English · master's", "**TOEFL 85 or IELTS 6.0**", "waived for native English speakers; accepted equivalents allowed"],
                ["English · PhD", "**TOEFL 90 or IELTS 6.5**", "likewise"],
                ["French", "**French B2** or equivalent", "Paris Curie Engineer School (French and English)"],
            ]}),
            ("p", "Master's directions in Chemical Engineering and Technology, Materials Science and Engineering, Chemistry, Computer Science and Technology, Business Management and Bioengineering are marked English/Chinese; the PhD list has more English-taught fields, from Environmental Science and Engineering, Power Engineering and Engineering Thermophysics and Control Science and Engineering to Management Science and Engineering and Bioengineering."),
            ("note", "Applicants of Chinese descent must meet MOE Document 12 (2020)."),
        ]},
        {"id": "money", "label": "MONEY", "h": "Three tuition tiers; scholarships cover tuition, lodging and stipend", "body": [
            ("table", {"head": ["Item", "Amount (RMB)"], "rows": [
                ["Tuition · master's (Chinese-taught)", "**30,000 a year**"],
                ["Tuition · master's (English-taught)", "**35,000 a year**"],
                ["Tuition · PhD", "**35,000 a year**"],
                ["Application fee", "**500** (non-refundable)"],
                ["Insurance", "**800 a year**"],
                ["Residence permit", "**400 a year**"],
                ["Accommodation · Chaoyang double room", "**10,800 a semester (21,600 a year)**"],
                ["Accommodation · Changping double / single", "**21,600 a year / 25,200 a year**"],
            ]}),
            ("p", "The **Chinese Government Scholarship** covers tuition, campus accommodation, stipend and comprehensive insurance (3,000 RMB a month for master's students, 3,500 for PhD), for three years (master's) or four (PhD); the **Presidential Scholarship** covers the same (3,500 RMB a month) but takes only PhD applicants. Both continue only on annual review."),
            ("note", "All fees are paid by bank transfer in RMB only; foreign currency is not accepted."),
        ]},
    ],
    "sources": [
        {"url": "https://apply.buct.edu.cn/_upload/article/files/1b/a8/e9a7168341e2ac868396e9d7cf98/e1fc571f-ae05-46bb-83ad-548b7d26ecec.pdf", "label_zh": "北京化工大学 2027 国际学生研究生招生简章（PDF）", "label_en": "BUCT 2027 postgraduate admission book for international students (PDF)"},
        {"url": "https://sie.buct.edu.cn/2547/list.htm", "label_zh": "北京化工大学国际教育学院 — 招生简章目录", "label_en": "BUCT School of International Education — admission guides"},
        {"url": "https://cafe.daum.net/nihaoabroad/Oul2/858", "label_zh": "다음 카페 요강 글 (Oul2/858)", "label_en": "Cafe post (Oul2/858)", "kind": "cafe"},
    ],
},

]
