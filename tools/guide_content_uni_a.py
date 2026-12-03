# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 대학 1/4 (복단대·상해교통대·베이징대)"""

PAGES = [

# ────────────────────────────────────────────────────────────── 复旦大学
{
    "slug": "fudan",
    "cat": "grad",
    "order": 1,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul2/816",
    "checked": "2026. 11. 27 / 12. 03",
    "title_zh": "复旦大学 2027 硕士·博士招生简章（中文授课）",
    "title_en": "Fudan University 2027 Master's and Doctoral Admissions",
    "crumb_zh": "复旦大学",
    "crumb_en": "Fudan University",
    "eyebrow_zh": "2027 硕士 · 博士 / 中文授课",
    "eyebrow_en": "2027 MASTER'S & DOCTORAL / CHINESE-TAUGHT",
    "h1_zh": "复旦大学",
    "h1_en": "Fudan University",
    "sub_zh": "Fudan University · 2027 年 9 月入学",
    "sub_en": "2027 intake · Shanghai",
    "desc_zh": "复旦大学 2027 年外国留学生硕士、博士（中文授课）招生日程、申请资格、材料、学费与奖学金。第一批 12 月 10 日截止。",
    "desc_en": "Fudan University's 2027 master's and doctoral admissions for international students: dates, eligibility, documents, tuition and scholarships. First round closes 10 December.",
    "lead_zh": "2027 年秋季入学的硕士、博士课程分两批申请。第一批 2026 年 12 月 10 日截止，同时是中国政府奖学金与上海市政府奖学金的申请截止日；自费申请可到 2027 年 3 月 31 日。中文水平按专业门类分别要求，人文社科的门槛比理工医更高。",
    "lead_en": "Fudan admits international master's and doctoral students in two rounds. The first closes on 10 December 2026 and is also the deadline for the Chinese Government Scholarship and the Shanghai Municipal Scholarship; self-funded applicants can apply until 31 March 2027. Chinese-language requirements differ by field, and humanities and social sciences sit higher than science and engineering.",
    "tags_zh": ["第一批 2026.12.10 截止", "中文授课", "硕士学费 2.6 万～4.8 万元/年"],
    "tags_en": ["First round closes 10 Dec 2026", "Chinese-taught", "Tuition ¥26,000–48,000 a year"],
    "facts_zh": [
        ("申请批次", "第一批 2026. 12. 10 · 第二批 2027. 03. 31"),
        ("入学时间", "2027 年 8 月底至 9 月初"),
        ("授课语言", "中文"),
        ("中文要求", "人文社科 HSK 5 级 240 分 / 理工医 HSK 5 级 210 分（或 HSK 6 级 180 分）"),
        ("奖学金申请", "2026. 11. 05 ~ 12. 10"),
        ("学费（学术学位）", "硕士 26,000～48,000 元/年 · 博士 30,000～54,000 元/年"),
        ("申请方式", "学校留学生在线申请系统，材料彩色扫描上传"),
    ],
    "facts_en": [
        ("Rounds", "Round 1 by 10 Dec 2026 · Round 2 by 31 Mar 2027"),
        ("Start of study", "Late August to early September 2027"),
        ("Language of instruction", "Chinese"),
        ("Chinese requirement", "HSK 5 with 240 (humanities, social sciences) or HSK 5 with 210 (science, engineering, medicine); HSK 6 with 180 also accepted"),
        ("Scholarship window", "5 November – 10 December 2026"),
        ("Tuition (academic degrees)", "Master's ¥26,000–48,000 a year · Doctoral ¥30,000–54,000 a year"),
        ("How to apply", "Fudan's online application system for international students; colour scans uploaded"),
    ],
    "secs_zh": [
        {"id": "schedule", "label": "SCHEDULE", "h": "申请日程", "body": [
            ("table", {"head": ["批次", "截止时间", "说明"], "rows": [
                ["第一批", "**2026. 12. 10**", "中国政府奖学金（高水平研究生项目）、上海市政府奖学金只在此批受理"],
                ["第二批", "**2027. 03. 31**", "自费申请；部分专业只在第一批开放"],
                ["奖学金申请", "2026. 11. 05 ~ 12. 10", "与入学申请分开受理，需另行提交奖学金申请表"],
                ["入学", "2027 年 8 月底 ~ 9 月初", "以录取通知书上的报到日期为准"],
            ]}),
            ("note", "以上时间均为北京时间。截止后不再接收补充材料，材料不全的申请不予受理。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请资格", "body": [
            ("list", [
                "持外国普通护照的非中国籍公民，身心健康、无犯罪记录。",
                "硕士：已取得学士学位或同等学历；博士：已取得硕士学位或同等学历。",
                "中文水平按门类区分：**人文社科 HSK 5 级 240 分以上或 HSK 6 级 180 分以上；理工、医 HSK 5 级 210 分以上或 HSK 6 级 180 分以上。**",
                "前置学历以中文授课的申请人，可提交授课语言证明申请免交 HSK 成绩，是否免交由学校审核。",
                "申请博士须在网申前联系拟任导师并取得接收同意。",
                "申请中国政府奖学金、上海市政府奖学金者：硕士不超过 35 周岁，博士不超过 40 周岁，且不得同时享受其他中国政府奖学金。",
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "申请材料", "body": [
            ("ol", [
                "护照资料页彩色扫描件，有效期须到 2028 年 3 月 1 日以后。",
                "学位证书：硕士申请人交学士学位证书，博士申请人交硕士学位证书。非中英文材料须附公证译本；境外学位需提交教育部留学服务中心的学历认证报告，应届毕业生先交预毕业证明。",
                "完整成绩单（最高学历阶段全部课程）。",
                "推荐信 2 封，由教授或副教授撰写，中文或英文，需推荐人本人签名。",
                "HSK 成绩单（按专业门类要求）。",
                "国籍证明材料：曾为中国国籍者交退籍证明与户口注销证明。",
                "无犯罪记录证明。",
                "经济能力证明，或按复旦指定格式填写的《外国留学生经济担保书》。",
                "《外国人体格检查表》——奖学金申请者必须提交，检查结果 6 个月内有效。",
                "获奖证书、发表论文、研究成果等补充材料（可选）。",
            ]),
            ("note", "上传文件用 PDF 或 JPG，同一项目的多页材料按时间顺序合并成一个文件。个人陈述用中文撰写，1,500 字以内（含标点）。"),
        ]},
        {"id": "tuition", "label": "TUITION", "h": "学费", "body": [
            ("table", {"head": ["阶段", "人文", "理工", "医学"], "rows": [
                ["硕士", "26,000 元/年", "30,000 元/年", "48,000 元/年"],
                ["博士", "30,000 元/年", "37,000 元/年", "54,000 元/年"],
            ]}),
            ("p", "以上为学术学位标准。专业学位（MBA、金融等）按学院单独公布的标准收费，报名费、住宿费、保险费另计。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "奖学金", "body": [
            ("list", [
                "**中国政府奖学金 · 高水平研究生项目（Type B）**：学费全免，提供校内宿舍或住宿补贴，综合医疗保险；硕士生活费 3,000 元/月、博士 3,500 元/月。CSC 机构代码 10246，Type B 只能选择一所学校。",
                "**上海市政府外国留学生奖学金**：与上述政府奖学金可同时申请。",
                "**复旦国际学生新生奖学金**：无需单独申请，按综合评估结果发放。",
                "**国际中文教师奖学金**：预计 2027 年 5 月 15 日截止，以受理机构公告为准。",
                "**国别双边项目（Type A）**：通过本国的派遣机构申请，各国时间不同。",
            ]),
            ("note", "中国政府奖学金只支持一个申请方案，选了复旦就不能再选其他学校的 Type B。"),
        ]},
        {"id": "process", "label": "PROCESS", "h": "录取流程", "body": [
            ("ol", [
                "在复旦留学生申请系统注册，填写个人信息、学历与志愿专业。",
                "上传全部申请材料，提交后不再接收补充材料。",
                "学校与院系审核学历、成绩、语言能力与研究背景。",
                "院系按专业要求组织考核或面试。",
                "录取后按通知书办理入学手续，报到时核验护照、学位证书原件与学历认证报告。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "schedule", "label": "SCHEDULE", "h": "Dates", "body": [
            ("table", {"head": ["Round", "Deadline", "Notes"], "rows": [
                ["Round 1", "**10 Dec 2026**", "The only round for the Chinese Government Scholarship (High Level Graduate Program) and the Shanghai Municipal Scholarship"],
                ["Round 2", "**31 Mar 2027**", "Self-funded applications; some programs open in round 1 only"],
                ["Scholarship filing", "5 Nov – 10 Dec 2026", "Handled separately from admission; a scholarship form is required"],
                ["Start of study", "Late Aug – early Sep 2027", "Registration date confirmed on the admission notice"],
            ]}),
            ("note", "All times are Beijing time. No documents are accepted after the deadline."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Who can apply", "body": [
            ("list", [
                "Non-Chinese nationals with an ordinary foreign passport, in good physical and mental health, with no criminal record.",
                "Master's: a bachelor's degree or equivalent. Doctoral: a master's degree or equivalent.",
                "Chinese proficiency depends on the field: **HSK 5 with 240 or HSK 6 with 180 for humanities and social sciences; HSK 5 with 210 or HSK 6 with 180 for science, engineering and medicine.**",
                "Applicants whose previous degree was taught in Chinese may request a waiver by submitting proof of the language of instruction; the university decides.",
                "Doctoral applicants must contact a prospective supervisor and obtain consent before applying online.",
                "Government scholarship applicants must be under 35 (master's) or 40 (doctoral) and cannot hold another Chinese government scholarship.",
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Documents", "body": [
            ("ol", [
                "Colour scan of the passport data page, valid until at least 1 March 2028.",
                "Degree certificate (bachelor's for master's applicants, master's for doctoral). Documents not in Chinese or English need a notarised translation; degrees earned abroad need a CSCSE verification report, and final-year students submit a pre-graduation certificate first.",
                "Complete academic transcript for the highest degree.",
                "Two recommendation letters from professors or associate professors, in Chinese or English, signed by the referee.",
                "HSK score report matching the field requirement.",
                "Nationality documents: applicants who formerly held Chinese nationality submit renunciation and household-registration cancellation certificates.",
                "Certificate of no criminal record.",
                "Proof of financial capacity, or Fudan's own financial guarantee form.",
                "Foreigner Physical Examination Form — required for scholarship applicants, valid for six months.",
                "Awards, published papers and research output (optional).",
            ]),
            ("note", "Uploads must be PDF or JPG; combine multi-page documents for one item into a single file in date order. The personal statement is written in Chinese, up to 1,500 characters including punctuation."),
        ]},
        {"id": "tuition", "label": "TUITION", "h": "Tuition", "body": [
            ("table", {"head": ["Level", "Humanities", "Science & engineering", "Medicine"], "rows": [
                ["Master's", "¥26,000 / year", "¥30,000 / year", "¥48,000 / year"],
                ["Doctoral", "¥30,000 / year", "¥37,000 / year", "¥54,000 / year"],
            ]}),
            ("p", "These are academic-degree rates. Professional degrees such as the MBA are priced separately by the school; application fees, housing and insurance are extra."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Scholarships", "body": [
            ("list", [
                "**Chinese Government Scholarship — High Level Graduate Program (Type B):** tuition waived, campus housing or a housing allowance, comprehensive medical insurance, plus a monthly stipend of ¥3,000 (master's) or ¥3,500 (doctoral). CSC agency code 10246; Type B allows one university only.",
                "**Shanghai Municipal Government Scholarship for international students:** can be applied for alongside the government scholarship above.",
                "**Fudan International Student Freshman Scholarship:** no separate application; awarded on the overall assessment.",
                "**International Chinese Language Teachers Scholarship:** expected to close on 15 May 2027; the receiving body's notice governs.",
                "**Bilateral programmes (Type A):** applied for through the sending agency in your own country.",
            ]),
        ]},
        {"id": "process", "label": "PROCESS", "h": "How selection works", "body": [
            ("ol", [
                "Register in Fudan's international student system and enter personal details, academic history and programme choices.",
                "Upload all documents; nothing further is accepted once submitted.",
                "The university and the school review degrees, grades, language ability and research background.",
                "The school runs its own assessment or interview for the chosen programme.",
                "After admission, complete registration on the dates in the notice; passports, degree certificates and verification reports are checked on arrival.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "复旦大学 2027 硕士·博士（中文授课）简章全文", "label_en": "Full 2027 guide for Fudan (Chinese-taught master's and doctoral)", "url": "https://cafe.daum.net/nihaoabroad/Oul2/816"},
        {"kind": "official", "label_zh": "复旦大学留学生办公室 iso.fudan.edu.cn", "label_en": "Fudan International Students Office — iso.fudan.edu.cn", "url": "https://iso.fudan.edu.cn"},
    ],
},

# ────────────────────────────────────────────────────────────── 上海交通大学
{
    "slug": "sjtu",
    "cat": "grad",
    "order": 2,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul2",
    "checked": "2026. 11. 27 / 12. 03",
    "title_zh": "上海交通大学 2027 国际研究生招生要点（硕士·博士）",
    "title_en": "Shanghai Jiao Tong University 2027 International Graduate Admissions",
    "crumb_zh": "上海交通大学",
    "crumb_en": "Shanghai Jiao Tong University",
    "eyebrow_zh": "2027 硕士 · 博士",
    "eyebrow_en": "2027 MASTER'S & DOCTORAL",
    "h1_zh": "上海交通大学",
    "h1_en": "Shanghai Jiao Tong University",
    "sub_zh": "Shanghai Jiao Tong University · 2027 年 9 月入学",
    "sub_en": "2027 intake · Shanghai",
    "desc_zh": "上海交通大学 2027 年国际研究生招生的已核实日程：CSC 第一批 12 月 15 日、自费 5 月 31 日截止，申请费 800 元，机构代码 10248。",
    "desc_en": "Verified 2027 international graduate dates for Shanghai Jiao Tong University: CSC round one on 15 December, self-funded deadline 31 May, ¥800 application fee, agency code 10248.",
    "lead_zh": "2027 年国际研究生招生自 2026 年 11 月 5 日开放。中国政府奖学金分两批评审（12 月 15 日、2027 年 2 月 15 日），上海市政府奖学金与校奖学金 3 月 31 日截止，自费申请到 5 月 31 日。下面只列出已核对的项目；完整的中文授课专业目录、材料清单与学费明细正在整理，可按专业单独确认。",
    "lead_en": "Shanghai Jiao Tong opened its 2027 international graduate applications on 5 November 2026. The Chinese Government Scholarship is reviewed in two rounds (15 December and 15 February 2027), the Shanghai Municipal and university scholarships close on 31 March, and self-funded applications run to 31 May. Only verified items are listed below; the full programme catalogue, document list and tuition schedule are being prepared and can be confirmed programme by programme.",
    "tags_zh": ["CSC 第一批 2026.12.15 截止", "申请费 800 元", "CSC 机构代码 10248"],
    "tags_en": ["CSC round one closes 15 Dec 2026", "¥800 application fee", "CSC agency code 10248"],
    "facts_zh": [
        ("申请开放", "2026. 11. 05"),
        ("中国政府奖学金", "第一批 2026. 12. 15 · 最终 2027. 02. 15"),
        ("上海市政府·校奖学金", "2027. 03. 31"),
        ("自费申请截止", "2027. 05. 31"),
        ("入学时间", "2027 年 9 月"),
        ("申请费", "800 元"),
        ("CSC 机构代码", "10248（Type B）"),
        ("奖学金年龄", "硕士 35 周岁以下 · 博士 40 周岁以下"),
    ],
    "facts_en": [
        ("Applications opened", "5 November 2026"),
        ("Chinese Government Scholarship", "Round 1 on 15 December 2026 · final on 15 February 2027"),
        ("Shanghai Municipal & university scholarships", "31 March 2027"),
        ("Self-funded deadline", "31 May 2027"),
        ("Start of study", "September 2027"),
        ("Application fee", "¥800"),
        ("CSC agency code", "10248 (Type B)"),
        ("Scholarship age limits", "Under 35 for master's · under 40 for doctoral"),
    ],
    "secs_zh": [
        {"id": "schedule", "label": "SCHEDULE", "h": "申请日程", "body": [
            ("table", {"head": ["项目", "时间", "说明"], "rows": [
                ["在线申请开放", "2026. 11. 05", "学校国际研究生申请系统"],
                ["中国政府奖学金 第一批", "**2026. 12. 15**", "CSC 高水平（Type B）"],
                ["中国政府奖学金 最终", "2027. 02. 15", "第一批未入选者的补充评审"],
                ["上海市政府·校奖学金", "2027. 03. 31", "按各奖学金公告执行"],
                ["自费申请", "**2027. 05. 31**", "部分院系另设更早的截止日"],
                ["入学", "2027 年 9 月", "以录取通知书为准"],
            ]}),
            ("note", "奖学金的评审分两批进行，越早提交，进入第一批评审的机会越大。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请资格", "body": [
            ("list", [
                "非中国籍，持有效普通护照，身心健康。",
                "硕士：学士学位或同等学历；博士：硕士学位或同等学历。",
                "语言能力按学校《国际研究生语言能力要求》分中文授课、英文授课分别审核，各专业要求不同。",
                "多数博士专业与部分硕士专业要求先取得导师接收意向书，再提交申请。",
                "申请中国政府奖学金者：硕士不超过 35 周岁，博士不超过 40 周岁。",
            ]),
        ]},
        {"id": "funding", "label": "FUNDING", "h": "奖学金与资助", "body": [
            ("list", [
                "**中国政府奖学金（Type B，高水平研究生项目）**：由学校向 CSC 推荐，学费、住宿、生活费与医疗保险全额资助。",
                "**上海市政府外国留学生奖学金**：按市政府当年公告的名额与标准执行。",
                "**上海交通大学奖学金**：面向优秀国际研究生，额度与名额以学校公告为准。",
            ]),
            ("p", "奖学金与入学申请可以同时进行，但两边的截止日不同。先确认自己想走哪一类资助，再安排材料顺序，可以省下一整个月。"),
        ]},
        {"id": "pending", "label": "FULL GUIDE", "h": "完整简章的整理进度", "body": [
            ("p", "**2027 年国际研究生招生简章的全文中译与细目（专业目录、材料清单、学费明细）正在整理。** 已核实的日程与条件列在本页；需要按专业确认时，可以在咨询中对照学校公告逐项核对。"),
        ]},
    ],
    "secs_en": [
        {"id": "schedule", "label": "SCHEDULE", "h": "Dates", "body": [
            ("table", {"head": ["Item", "When", "Notes"], "rows": [
                ["Online applications open", "5 November 2026", "University graduate application system"],
                ["CSC scholarship, round 1", "**15 December 2026**", "Chinese Government Scholarship, Type B"],
                ["CSC scholarship, final", "15 February 2027", "Second review for those not selected in round 1"],
                ["Shanghai Municipal & university scholarships", "31 March 2027", "Follows each scholarship notice"],
                ["Self-funded applications", "**31 May 2027**", "Some schools set earlier deadlines"],
                ["Start of study", "September 2027", "As stated on the admission notice"],
            ]}),
            ("note", "Scholarships are reviewed in two rounds, so an earlier file has a better chance of reaching the first review."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Who can apply", "body": [
            ("list", [
                "Non-Chinese nationals with a valid ordinary passport, in good health.",
                "Master's: a bachelor's degree or equivalent. Doctoral: a master's degree or equivalent.",
                "Language ability is assessed separately for Chinese-taught and English-taught tracks under the university's language requirements; each programme sets its own level.",
                "Most doctoral programmes and some master's programmes require a supervisor's acceptance before you apply.",
                "Government scholarship applicants must be under 35 (master's) or 40 (doctoral).",
            ]),
        ]},
        {"id": "funding", "label": "FUNDING", "h": "Scholarships", "body": [
            ("list", [
                "**Chinese Government Scholarship (Type B, High Level Graduate Program):** the university nominates candidates to CSC; tuition, housing, stipend and medical insurance are covered.",
                "**Shanghai Municipal Government Scholarship:** places and rates follow the municipality's annual notice.",
                "**Shanghai Jiao Tong University Scholarship:** for outstanding international graduate students; amounts follow the university's notice.",
            ]),
            ("p", "Scholarships and admission run in parallel on different deadlines. Deciding which funding route you are aiming for first lets you sequence the paperwork about a month faster."),
        ]},
        {"id": "pending", "label": "FULL GUIDE", "h": "Status of the full guide", "body": [
            ("p", "**The complete 2027 graduate prospectus — programme catalogue, document checklist and tuition detail — is being prepared.** The dates and conditions confirmed so far are on this page; for a specific programme, we can check each item against the university's announcement during a consultation."),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "社区硕博简章版块（韩语）", "label_en": "Graduate guides board on our community (Korean)", "url": "https://cafe.daum.net/nihaoabroad/Oul2"},
        {"kind": "official", "label_zh": "2027 年国际研究生招生简章（学校官方 PDF）", "label_en": "2027 international graduate prospectus (official PDF)", "url": "https://global.sjtu.edu.cn/en/storage/global/web/en/page/2026/11/c7778f5fc50c37b38a21e6fd3e6a7cf5.pdf"},
    ],
},

# ────────────────────────────────────────────────────────────── 北京大学
{
    "slug": "pku",
    "cat": "grad",
    "order": 3,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul2/814",
    "checked": "2026. 11. 27 / 12. 03",
    "title_zh": "北京大学 2027 国际学生硕士·博士招生（校本部）",
    "title_en": "Peking University 2027 International Master's and Doctoral Admissions",
    "crumb_zh": "北京大学",
    "crumb_en": "Peking University",
    "eyebrow_zh": "2027 硕士 · 博士 / 校本部",
    "eyebrow_en": "2027 MASTER'S & DOCTORAL / MAIN CAMPUS",
    "h1_zh": "北京大学",
    "h1_en": "Peking University",
    "sub_zh": "Peking University · 2027 年 9 月入学",
    "sub_en": "2027 intake · Beijing",
    "desc_zh": "北京大学 2027 年国际学生硕士、博士招生：网申 12 月 25 日截止，申请费 800 元最多两个志愿，中文项目 HSK 6 级含写作分数要求。",
    "desc_en": "Peking University's 2027 international master's and doctoral admissions: online filing closes 25 December, ¥800 per choice for up to two programmes, HSK 6 with a writing score for Chinese-taught tracks.",
    "lead_zh": "北京大学 2027 年国际学生硕士、博士招生（校本部）网申自 2026 年 10 月 26 日开始，2026 年 12 月 25 日截止。英文授课项目不设统一截止日，按项目另行公布。录取采用“申请—考核”制：材料初审后由院系在 2027 年 1 至 3 月组织考核，5 月底公布预录取名单。",
    "lead_en": "Peking University's 2027 master's and doctoral admissions for international students on the main campus opened on 26 October 2026 and close on 25 December 2026. English-taught programmes set their own deadlines. Selection works as an application-and-assessment process: after a document review, departments assess candidates between January and March 2027, and preliminary results appear at the end of May.",
    "tags_zh": ["网申 2026.12.25 截止", "申请费 800 元 · 最多 2 个志愿", "中文项目需写作分数"],
    "tags_en": ["Online filing closes 25 Dec 2026", "¥800 per choice, up to two", "Writing score required in Chinese"],
    "facts_zh": [
        ("网申时间", "2026. 10. 26 ~ 2026. 12. 25"),
        ("英文授课项目", "各项目单独截止（2027 年 1~3 月）"),
        ("申请费", "800 元/志愿，最多 2 个志愿"),
        ("中文水平", "理工 HSK 6 级 200 分以上 + 写作 65；人文社科 HSK 6 级 210 分以上 + 写作 65"),
        ("英文水平", "GRE 315 分以上，或 TOEFL 等学校认可的成绩"),
        ("预录取名单", "2027 年 5 月底"),
        ("入学时间", "2027 年 9 月初"),
    ],
    "facts_en": [
        ("Online filing", "26 October – 25 December 2026"),
        ("English-taught programmes", "Individual deadlines (January–March 2027)"),
        ("Application fee", "¥800 per choice, up to two choices"),
        ("Chinese requirement", "Science and engineering: HSK 6 with 200 plus 65 in writing; humanities and social sciences: HSK 6 with 210 plus 65 in writing"),
        ("English requirement", "GRE above 315, or an accepted TOEFL score"),
        ("Preliminary results", "End of May 2027"),
        ("Start of study", "Early September 2027"),
    ],
    "secs_zh": [
        {"id": "schedule", "label": "SCHEDULE", "h": "申请日程", "body": [
            ("table", {"head": ["阶段", "时间", "说明"], "rows": [
                ["在线申请", "**2026. 10. 26 ~ 12. 25**", "中文授课项目统一截止"],
                ["申请费缴纳", "截止前完成", "未缴费的申请不予受理"],
                ["材料初审", "提交后", "留学生办公室核对资格与材料"],
                ["院系考核", "2027 年 1 ~ 3 月", "以面试、笔试或材料评审为主，各院系安排"],
                ["预录取名单", "2027 年 5 月底", "在院系网站公布"],
                ["原件提交", "2027. 05. 31 前", "预录取者寄送纸质原件（学位证与推荐信除外）"],
                ["入学通知书", "2027 年 6 月下旬起", "同时发放 JW201/JW202 表"],
                ["报到", "2027 年 9 月初", ""],
            ]}),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请资格", "body": [
            ("list", [
                "非中国籍，持有效外国护照。",
                "硕士：经教育部认可的大学学士学位；博士：硕士学位。**理工科博士允许优秀的学士学位持有者直接申请。**",
                "部分专业学位（公共管理、工商管理、高级工商管理、法律等）另有申请条件。",
                "身心健康、品行良好、无犯罪记录，符合所报专业的学业与语言要求。",
            ]),
            ("note", "原为中国公民、后取得外国国籍者，须提交 2021 年 4 月 30 日以前签发的有效外国护照或国籍证明，以及中国国籍注销证明。"),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "语言要求", "body": [
            ("table", {"head": ["项目", "要求"], "rows": [
                ["中文授课 · 理工", "HSK 6 级 200 分以上，写作 65 分以上"],
                ["中文授课 · 人文社科", "HSK 6 级 210 分以上，写作 65 分以上"],
                ["英文授课", "GRE 315 分以上，或项目认可的 TOEFL 等成绩；各项目标准不同"],
            ]}),
            ("p", "英文授课项目并不适用统一的雅思标准，报名前须查阅所报项目当季的招生说明。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "申请材料", "body": [
            ("ol", [
                "学位证书与学历认证：境外学位提交教育部留学服务中心（CSCSE）认证报告，中国内地学位提交学信网认证报告；应届毕业生先交预毕业证明。",
                "毕业院校出具的正式成绩单原件或公证件，中文或英文。",
                "个人陈述与研究计划：硕士约 1,500 词，博士约 3,000 词，用项目授课语言撰写。",
                "个人简历与申请承诺书（按学校模板）。",
                "推荐信 2 封，由所报领域的教授、副教授或同等专业职称专家撰写。",
                "语言成绩单：HSK、TOEFL、GRE 或项目认可的证明。",
                "护照资料页，须自 2021 年 4 月 30 日起连续使用的普通护照；现持护照在入学后仍须有效 3 个月以上。",
                "已发表论文目录与摘要、其他研究成果（可选）。",
                "院系要求的其他材料。",
            ]),
            ("note", "材料必须用扫描仪彩色扫描，手机拍摄件不被接受。"),
        ]},
        {"id": "tuition", "label": "TUITION", "h": "学费与奖学金", "body": [
            ("p", "研究生学费按专业分别规定，同一学部内也有差异，学校每年公布学费表；报名费 800 元/志愿，不予退还。"),
            ("list", [
                "奖学金按中国政府和学校的相关规定评审，资格与流程见各奖学金公告。",
                "住宿：获得含住宿资助的奖学金者按奖学金规定安排；自费生自行安排校内或校外住宿，校外居住须在抵达后 24 小时内到公安机关办理住宿登记。",
                "医疗保险：注册当日须参加来华留学生综合保险，未参保者不能注册。",
            ]),
        ]},
        {"id": "visa", "label": "VISA", "h": "签证与报到", "body": [
            ("list", [
                "凭录取通知书与 JW201/JW202 表申请 X1 签证。",
                "入境后 30 日内到留学生办公室办理学习类居留许可。",
                "报到时核验护照、学位证书原件与学历认证报告；材料与审核标准不符者，录取资格可被取消。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "schedule", "label": "SCHEDULE", "h": "Dates", "body": [
            ("table", {"head": ["Stage", "When", "Notes"], "rows": [
                ["Online application", "**26 Oct – 25 Dec 2026**", "Single deadline for Chinese-taught programmes"],
                ["Application fee", "Before the deadline", "Unpaid applications are not processed"],
                ["Document review", "After submission", "The International Students Division checks eligibility and documents"],
                ["Department assessment", "January–March 2027", "Interview, written test or portfolio review, set by each department"],
                ["Preliminary results", "End of May 2027", "Posted on department websites"],
                ["Original documents", "By 31 May 2027", "Shortlisted applicants post paper originals (degree certificates and references excluded)"],
                ["Admission notice", "From late June 2027", "Issued with the JW201/JW202 form"],
                ["Registration", "Early September 2027", ""],
            ]}),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Who can apply", "body": [
            ("list", [
                "Non-Chinese nationals holding a valid foreign passport.",
                "Master's: a bachelor's degree from a recognised university. Doctoral: a master's degree. **Outstanding bachelor's holders may apply directly to doctoral programmes in science and engineering.**",
                "Some professional degrees (public administration, business administration, executive MBA, law) have additional conditions.",
                "Good health, good conduct, no criminal record, and the academic and language level the programme requires.",
            ]),
            ("note", "Applicants who formerly held Chinese nationality must submit a valid foreign passport or nationality certificate issued before 30 April 2021, plus proof of renunciation of Chinese nationality."),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "Language requirements", "body": [
            ("table", {"head": ["Track", "Requirement"], "rows": [
                ["Chinese-taught · science and engineering", "HSK 6 with 200 or above, writing 65 or above"],
                ["Chinese-taught · humanities and social sciences", "HSK 6 with 210 or above, writing 65 or above"],
                ["English-taught", "GRE above 315, or an accepted TOEFL score; each programme sets its own level"],
            ]}),
            ("p", "English-taught programmes do not share one IELTS threshold; check the current prospectus for the programme you want."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Documents", "body": [
            ("ol", [
                "Degree certificate and verification: CSCSE verification for degrees earned abroad, CHSI verification for mainland Chinese degrees; final-year students submit a pre-graduation certificate.",
                "Official transcript or notarised copy, in Chinese or English.",
                "Personal statement and research plan: about 1,500 words for master's, 3,000 for doctoral, in the language of instruction.",
                "CV and application commitment form, on the university's templates.",
                "Two recommendation letters from professors, associate professors or specialists of equivalent rank in the field.",
                "Language score report: HSK, TOEFL, GRE or another accepted proof.",
                "Passport data page of the ordinary passport used continuously since 30 April 2021; the current passport must remain valid for at least three months after enrolment.",
                "List and abstracts of published papers and other research output (optional).",
                "Any additional material the department requires.",
            ]),
            ("note", "Documents must be scanner-produced colour scans; photographs taken with a phone are not accepted."),
        ]},
        {"id": "tuition", "label": "TUITION", "h": "Tuition, funding and housing", "body": [
            ("p", "Graduate tuition is set programme by programme and can differ within one faculty; the university publishes its tuition table annually. The application fee is ¥800 per choice and is not refundable."),
            ("list", [
                "Scholarships follow Chinese government and university regulations; eligibility and procedure are in each scholarship notice.",
                "Housing: scholarship holders whose award includes accommodation are housed under the scholarship rules; self-funded students arrange campus or off-campus housing, and off-campus residents must register with the local police within 24 hours of moving in.",
                "Medical insurance: comprehensive insurance for international students is required on registration day, and students without it cannot register.",
            ]),
        ]},
        {"id": "visa", "label": "VISA", "h": "Visa and registration", "body": [
            ("list", [
                "Apply for an X1 visa with the admission notice and the JW201/JW202 form.",
                "Apply for a study residence permit at the International Students Division within 30 days of arrival.",
                "Passports, degree certificates and verification reports are checked at registration; if they do not meet the review standards, admission can be withdrawn.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "北京大学 2027 国际学生硕士·博士简章全文", "label_en": "Full 2027 guide for Peking University (master's and doctoral)", "url": "https://cafe.daum.net/nihaoabroad/Oul2/814"},
        {"kind": "official", "label_zh": "北京大学留学生办公室 isd.pku.edu.cn", "label_en": "Peking University International Students Division — isd.pku.edu.cn", "url": "https://www.isd.pku.edu.cn/en/"},
        {"kind": "official", "label_zh": "在线申请系统 studyatpku.com", "label_en": "Online application system — studyatpku.com", "url": "https://www.studyatpku.com/"},
    ],
},
]
