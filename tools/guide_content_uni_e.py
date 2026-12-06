# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 대학 5 (본과) : 베이징사범대 2027 본과

출처: 학교 공식 「北京师范大学2027年外国留学生本科生招生简章」(2026-11-18 게시,
https://admission-is.bnu.edu.cn/zsxm/bkxm/jz2/index.html) 전문과
「2027年外国留学生本科生招生专业目录」. 다음 카페 발행 글(Oul3/916, 2026-12-05)도 함께 대조.
"""

PAGES = [

# ────────────────────────────────────────────────────────────── 北京师范大学 本科
{
    "slug": "bnu-undergrad",
    "cat": "undergrad",
    "order": 1,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul3/916",
    "checked": "2026. 12. 06",
    "title_zh": "北京师范大学 2027 外国留学生本科招生简章（中文授课 · 43 专业）",
    "title_en": "Beijing Normal University 2027 undergraduate admissions for international students",
    "crumb_zh": "北京师范大学 本科",
    "crumb_en": "Beijing Normal University (bachelor's)",
    "eyebrow_zh": "2027 本科 / 中文授课 / 43 个专业",
    "eyebrow_en": "2027 BACHELOR'S / CHINESE-TAUGHT / 43 MAJORS",
    "h1_zh": "北京师范大学 本科",
    "h1_en": "Beijing Normal University, bachelor's",
    "sub_zh": "Beijing Normal University · 2027 年 9 月入学 · 中文授课",
    "sub_en": "2027 intake · Chinese-taught · Beijing and Zhuhai",
    "desc_zh": "北京师范大学 2027 年外国留学生本科招生：网上申请 2027 年 3 月 15 日截止，纸质材料 3 月 31 日前寄出，报名费 500 元，学费文史类 24,000 元、理工艺术类 27,700 元。",
    "desc_en": "BNU's 2027 bachelor's admissions for international students: online filing to 15 March 2027, paper documents posted by 31 March, ¥500 fee, tuition ¥24,000 for humanities and ¥27,700 for science, engineering and arts.",
    "lead_zh": "北京师范大学 2027 年有 43 个本科专业招收外国留学生，全部中文授课、学制四年。网上申请自 2026 年 11 月 15 日开放至 2027 年 3 月 15 日，纸质材料须在 3 月 31 日前寄出——迟于这个日期寄出的申请，学校会中止审核和录取流程。今年每个专业都要求提交 CSCA 成绩报告，CSCA 中文科目 75 分以上可以免交 HSK。",
    "lead_en": "Forty-three bachelor's majors at Beijing Normal University are open to international students in 2027, all taught in Chinese over four years. Online filing runs from 15 November 2026 to 15 March 2027, and paper documents must be posted by 31 March — later than that, the university stops the review and admission process. Every major now requires a CSCA score report, and a CSCA Chinese score of 75 or above replaces the HSK report.",
    "tags_zh": ["网上申请 2027.03.15 截止", "纸质材料 2027.03.31 寄出", "CSCA 成绩为必交材料"],
    "tags_en": ["Online filing to 15 Mar 2027", "Paper documents posted by 31 Mar", "CSCA report required"],
    "facts_zh": [
        ("网上申请", "2026. 11. 15 ~ 2027. 03. 15"),
        ("纸质材料", "2027. 03. 31 之前寄出（境内 EMS·顺丰 / 境外 EMS·DHL·FedEx·UPS）"),
        ("报名费", "500 元（不退，未缴不予受理）"),
        ("招生专业", "43 个本科专业 · 中文授课 · 学制 4 年全日制"),
        ("语言要求", "汉语言·汉语国际教育 HSK 4 级 180 · 其他专业 HSK 5 级 180（2024. 11. 1 以后考试）"),
        ("CSCA", "各专业指定科目成绩报告必交 · 中文 75 分以上免交 HSK"),
        ("学费", "文史类 24,000 元/年（12,400 元/学期）· 理工·艺术类 27,700 元/年（14,250 元/学期）"),
        ("年龄", "18~40 周岁（1987. 8. 31 以后出生）"),
        ("录取", "2027 年 6 月起分批通知"),
        ("入学", "2027 年 9 月"),
    ],
    "facts_en": [
        ("Online application", "15 November 2026 – 15 March 2027"),
        ("Paper documents", "Posted by 31 March 2027 (EMS or SF-Express in China; EMS, DHL, FedEx or UPS abroad)"),
        ("Application fee", "¥500, non-refundable; an unpaid file is not processed"),
        ("Majors", "43 bachelor's majors · Chinese-taught · four years, full-time"),
        ("Language", "HSK 4 with 180 for Chinese language and Teaching Chinese; HSK 5 with 180 for other majors (test after 1 November 2024)"),
        ("CSCA", "Subject report required for each major · 75 or above in CSCA Chinese exempts the HSK report"),
        ("Tuition", "Humanities ¥24,000 a year (¥12,400 a semester) · science, engineering, arts ¥27,700 a year (¥14,250 a semester)"),
        ("Age", "18–40 (born after 31 August 1987)"),
        ("Results", "From June 2027, in batches"),
        ("Start of study", "September 2027"),
    ],
    "secs_zh": [
        {"id": "schedule", "label": "SCHEDULE", "h": "申请日程", "body": [
            ("table", {"head": ["阶段", "时间", "说明"], "rows": [
                ["网上申请", "**2026. 11. 15 ~ 2027. 03. 15**", "学校国际学生在线申请系统，可填报两个专业志愿"],
                ["缴纳报名费", "提交网上报名后在线支付", "500 元，不退；未缴视为未受理"],
                ["邮寄纸质材料", "**2027. 03. 31 之前寄出**", "未按时寄送视为放弃，学校中止审核与录取"],
                ["入学考核", "邮件另行通知", "线上面试；报两个专业者须分别参加两场"],
                ["录取通知", "**2027 年 6 月起分批**", "申请系统与报名邮箱，不另行电话告知"],
            ]}),
            ("note", "简章所列时间均为北京时间。纸质材料晚于 3 月 31 日寄出，即使网上申请和报名费都已办好，学校也会终止审核。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请条件", "body": [
            ("list", [
                "遵守中国法律法规与学校规章制度，尊重中国人民风俗习惯；品德良好，以往无违法犯罪记录，身体健康，能保证在华期间正常学习和生活。",
                "**18 至 40 周岁**（1987 年 8 月 31 日以后出生）、持外国普通护照的非中国籍公民。至 2027 年 9 月 1 日仍未满 18 周岁者，须有在华监护人。",
                "父母双方或一方为中国公民并定居外国、本人出生时即具有外国国籍者：须持有效外国护照或国籍证明 4 年（含）以上，且最近 4 年（2023 年 4 月 30 日至 2027 年 4 月 30 日）在外国实际居住 2 年以上，一年中居住满 9 个月可按一年计算，以出入境签章为准。中国大陆（内地）、香港、澳门、台湾居民移民后取得外国国籍者同此要求。",
                "具有相当于中国高中毕业或以上学历。",
                "汉语能力须达到所报专业要求（见专业目录）；协议院校申请人按协议规定的要求申请。",
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "申请材料", "body": [
            ("ol", [
                "《北京师范大学本科留学生入学申请表》原件（在线系统填报后下载打印）。",
                "全日制高中学历证明的公证件（认证件）原件；应届生可先交预期毕业证明，入学报到时补交毕业证书原件或公证件，无法提供者取消入学资格。",
                "高中阶段每一年成绩单原件或公证件（认证件）原件。",
                "来华留学本科入学学业水平测试（CSCA）成绩报告——各专业须参加的科目见学校专业目录。",
                "HSK 成绩报告复印件，考试时间须在 2024 年 11 月 1 日以后；汉语言、汉语国际教育专业 HSK 4 级 180 分以上，其他专业 HSK 5 级 180 分以上；CSCA 中文科目 75 分以上可免交。",
                "推荐信 1 封，由所在高中任课教师、班主任或校领导出具，无固定格式，须推荐人亲笔签名。",
                "个人自述表——下载模板后用中文手写，不接受打印版。",
                "护照个人信息页复印件，护照有效期须晚于 2028 年 3 月 31 日（含）；有来华签证者附签证页复印件，当前在华者附近期居留许可复印件。",
                "无犯罪记录证明或承诺书。",
                "符合国籍条款（第二部分第 3 条）者：最近 4 年出入境签章页复印件（按时间排序，合成一个 PDF 或 Word 上传），原件备查；原为中国公民后加入外国国籍者，另交注销原户籍证明与退出中国国籍证明。",
                "未成年监护人公证书原件——至 2027 年 9 月 1 日未满 18 周岁者提交；报北京校区专业须提交在京监护人公证书，报珠海校区专业须提交在粤监护人公证书。",
                "其他辅助材料复印件（获奖证书、统一考试或标准化测试成绩等），合成一个 PDF 或 Word 上传。",
                "中国政府奖学金申请者另交《中国政府奖学金申请表》与《外国人体格检查表》复印件（体检结果有效期 6 个月，项目不全、无照片骑缝章、无医师与医院签章的表格无效）。",
            ]),
            ("note", "所有材料须为中文或英文，非中英文材料另附翻译公证件原件。材料不全、未缴报名费或不按时寄送纸质材料者不予受理，已交纸质材料一律不退。"),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "招生专业与语言要求", "body": [
            ("p", "2027 年共 43 个本科专业招收外国留学生，全部中文授课。汉语言与汉语国际教育两个专业按 HSK 4 级 180 分受理，其余专业要求 HSK 5 级 180 分；CSCA 各专业指定科目见学校《2027 年外国留学生本科生招生专业目录》。"),
            ("table", {"head": ["专业（院系）", "语言与其他要求", "学费·年"], "rows": [
                ["汉语言（国际中文教育学院）", "HSK 4 级 180 分", "24,000 元"],
                ["汉语国际教育（珠海校区培养）", "HSK 4 级 180 分", "24,000 元"],
                ["汉语言文学（文学院）", "HSK 5 级 180 分", "24,000 元"],
                ["传播学（网络新媒体）· 哲学 · 历史学 · 教育学类", "HSK 5 级 180 分", "24,000 元"],
                ["法学 · 社会学 · 工商管理 · 人力资源管理 · 公共事业管理 · 信息管理与信息系统", "HSK 5 级 180 分", "24,000 元"],
                ["国际经济与贸易", "HSK 5 级 180 分；高中数学成绩 80 分以上（百分制，成绩单须明确含数学）", "24,000 元"],
                ["英语 · 日语 · 俄语", "HSK 5 级 180 分；不接收该语言为母语的学生", "24,000 元"],
                ["体育教育", "HSK 5 级 180 分", "24,000 元"],
                ["心理学", "HSK 5 级 180 分；高中数学、物理成绩 80 分以上（百分制）", "27,700 元"],
                ["计算机科学与技术 · 人工智能 · 数学与应用数学 · 统计学 · 物理学 · 天文学 · 化学 · 地理科学类 · 环境科学与工程类 · 碳中和科学与工程", "HSK 5 级 180 分", "27,700 元"],
                ["戏剧影视文学 · 数字媒体艺术 · 书法学 · 美术学 · 艺术设计学 · 音乐学 · 舞蹈学", "HSK 5 级 180 分；须具备一定专业水平并提供辅助证明材料", "27,700 元"],
            ]}),
            ("note", "上表按学校专业目录整理，专业名称、CSCA 科目与个别专业要求以学校《2027 年外国留学生本科生招生专业目录》为准。由珠海校区培养的专业，住宿与签证手续按珠海校区办理。"),
        ]},
        {"id": "tuition", "label": "TUITION", "h": "学费与学制", "body": [
            ("table", {"head": ["类别", "一学期", "一学年"], "rows": [
                ["文史类专业", "12,400 元", "24,000 元"],
                ["理工、艺术类专业", "14,250 元", "27,700 元"],
            ]}),
            ("p", "本科学制四年，全日制学习，采用中文教学。住宿费、保险费与生活费另计：珠海校区凤凰书院校内住宿为每人 7,500 元/学年，北京校区留学生公寓的房型与费用见学校留学生办公室网站。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "奖学金", "body": [
            ("list", [
                "北京师范大学新生奖学金",
                "北京师范大学丝路木铎学历生奖学金",
                "北京来华留学生政府奖学金",
                "中国政府奖学金（CSC）",
                "国际中文教师奖学金",
            ]),
            ("note", "前三类由学校评审，结果以学校邮件通知为准；中国政府奖学金与国际中文教师奖学金由资助机构评审，结果以机构邮件通知为准。"),
        ]},
        {"id": "housing", "label": "HOUSING & VISA", "h": "住宿与签证", "body": [
            ("list", [
                "北京校区校内住宿：留学生公寓提供单人间、双人间等房型；已被录取为免交住宿费的奖学金生不需要预订，由学校统一安排。",
                "北京校区校外住宿：须在入住 24 小时内到当地公安机关办理住宿登记，并在开学报到时向留学生办公室提交校外住宿申请、签署承诺书。",
                "珠海校区住宿：凤凰书院统一安排校内住宿，住宿费每人 7,500 元/学年。",
                "签证：被录取者持自行打印的电子版《录取通知书》与《外国留学人员来华签证申请表》（JW201/202），向所在国中国使（领）馆申请 X1 签证。",
            ]),
        ]},
        {"id": "notes", "label": "NOTES", "h": "需要留意的地方", "body": [
            ("list", [
                "**没有笔试。** 入学考核是线上面试，报两个专业志愿要分别参加两场面试，具体安排通过邮件通知。",
                "**纸质材料才是关键。** 网上申请 3 月 15 日截止，但纸质材料须在 3 月 31 日前寄出；两者都要按时完成，缺一即中止审核。",
                "**CSCA 是必交材料。** 今年每个专业都要求对应科目的 CSCA 成绩报告；中文科目 75 分以上可免交 HSK，但 CSCA 本身不能免。",
                "个人自述表必须用中文手写，打印版不被接受；推荐信只要求 1 封，但须推荐人亲笔签名。",
                "录取结果 2027 年 6 月起分批通过申请系统与报名邮箱通知，请一并检查垃圾邮件箱。",
                "被录取的学生不得同时具有两个及以上学校的学籍。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "schedule", "label": "SCHEDULE", "h": "Dates", "body": [
            ("table", {"head": ["Stage", "When", "Notes"], "rows": [
                ["Online application", "**15 Nov 2026 – 15 Mar 2027**", "University system for international students; two majors may be chosen"],
                ["Application fee", "Paid online after filing", "¥500, non-refundable; an unpaid file is not processed"],
                ["Paper documents by post", "**Posted by 31 March 2027**", "Late postings are treated as withdrawn and the review stops"],
                ["Entrance assessment", "Notified by email", "Online interview; two majors means two separate interviews"],
                ["Results", "**From June 2027, in batches**", "Through the application system and the email on the form; no phone calls"],
            ]}),
            ("note", "All times in the brochure are Beijing time. If paper documents go out after 31 March, the university stops the review even when the online file and fee are complete."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Who can apply", "body": [
            ("list", [
                "Observance of Chinese law and university rules, respect for Chinese customs, good conduct, no criminal record, and health sufficient to study and live in China independently.",
                "**Aged 18 to 40** (born after 31 August 1987) and a non-Chinese national with an ordinary foreign passport. Applicants under 18 on 1 September 2027 need a guardian in China.",
                "Where one or both parents are Chinese citizens living abroad and the applicant held foreign nationality at birth: a valid foreign passport or nationality certificate for at least four years, plus at least two years of actual residence abroad in the last four years (30 April 2023 – 30 April 2027); nine months in a year counts as one year, judged by entry and exit stamps. Residents of mainland China, Hong Kong, Macao and Taiwan who took foreign nationality follow the same rule.",
                "A certificate equivalent to Chinese high school graduation or above.",
                "Chinese proficiency that meets the requirement of the chosen major, as set out in the major catalog; applicants from partner institutions follow the terms of their agreement.",
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Documents", "body": [
            ("ol", [
                "Original BNU international undergraduate application form, printed from the online system.",
                "Notarised or authenticated original of the full-time high school certificate; final-year students may submit a pre-graduation certificate and complete the original at registration, or admission is withdrawn.",
                "Original or notarised transcripts for every year of high school.",
                "CSCA (China Scholastic Competency Assessment) report — the subjects required differ by major, as listed in the major catalog.",
                "Copy of the HSK report, taken after 1 November 2024: HSK 4 with 180 for Chinese language and Teaching Chinese to Speakers of Other Languages, HSK 5 with 180 for all other majors. A CSCA Chinese score of 75 or above waives the HSK report.",
                "One recommendation letter from a high school teacher, head teacher or school leader, in any format but signed by hand.",
                "Personal statement written by hand in Chinese on the university template; printed versions are refused.",
                "Copy of the passport data page, valid beyond 31 March 2028 inclusive; visa page if held, or residence permit if already in China.",
                "Certificate of no criminal record, or a signed undertaking.",
                "Applicants covered by the nationality clause: copies of entry and exit stamps for the last four years (30 April 2023 – 30 April 2027), in date order and merged into one PDF or Word file; former Chinese nationals also submit proof of household registration cancellation and renunciation of Chinese nationality.",
                "Notarised guardianship certificate for applicants under 18 on 1 September 2027 — in Beijing for Beijing-campus majors, in Guangdong for Zhuhai-campus majors.",
                "Optional supporting documents (awards, standardised test scores, certificates) merged into one PDF or Word file.",
                "Chinese Government Scholarship applicants add the CSC application form and a copy of the Foreigner Physical Examination Form, valid six months, complete in every item, with photo and hospital signatures and stamps.",
            ]),
            ("note", "All documents must be in Chinese or English; anything else needs a notarised translation. Incomplete files, an unpaid fee or late paper documents are not processed, and paper documents are not returned."),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "Majors and language requirements", "body": [
            ("p", "Forty-three bachelor's majors take international students in 2027, all taught in Chinese. Chinese language and Teaching Chinese accept HSK 4 with 180; every other major asks for HSK 5 with 180. The CSCA subjects for each major are listed in the university's major catalog."),
            ("table", {"head": ["Major (school)", "Language and other requirements", "Tuition a year"], "rows": [
                ["Chinese language (International Chinese Education College)", "HSK 4 with 180", "¥24,000"],
                ["Teaching Chinese to Speakers of Other Languages (taught at Zhuhai)", "HSK 4 with 180", "¥24,000"],
                ["Chinese language and literature (School of Chinese)", "HSK 5 with 180", "¥24,000"],
                ["Communication (online and new media), philosophy, history, education studies", "HSK 5 with 180", "¥24,000"],
                ["Law, sociology, business administration, human resources, public administration, information systems", "HSK 5 with 180", "¥24,000"],
                ["International economics and trade", "HSK 5 with 180; high school mathematics 80 or above on a 100 scale, shown on the transcript", "¥24,000"],
                ["English, Japanese, Russian", "HSK 5 with 180; native speakers of that language are not accepted", "¥24,000"],
                ["Physical education", "HSK 5 with 180", "¥24,000"],
                ["Psychology", "HSK 5 with 180; high school mathematics and physics 80 or above on a 100 scale", "¥27,700"],
                ["Computer science, artificial intelligence, mathematics, statistics, physics, astronomy, chemistry, geography, environmental science and engineering, carbon neutrality", "HSK 5 with 180", "¥27,700"],
                ["Dramatic literature, digital media art, calligraphy, fine arts, art design, musicology, dance", "HSK 5 with 180; demonstrated professional level with supporting material", "¥27,700"],
            ]}),
            ("note", "The table follows the university's major catalog; names, CSCA subjects and individual requirements are governed by that catalog. Majors taught at Zhuhai follow Zhuhai campus arrangements for housing and visa."),
        ]},
        {"id": "tuition", "label": "TUITION", "h": "Tuition and duration", "body": [
            ("table", {"head": ["Category", "Per semester", "Per year"], "rows": [
                ["Humanities and social sciences", "¥12,400", "¥24,000"],
                ["Science, engineering and arts", "¥14,250", "¥27,700"],
            ]}),
            ("p", "The bachelor's degree runs four years, full-time, in Chinese. Housing, insurance and living costs are separate: on-campus housing at Zhuhai's Fenghuang Shuyuan is ¥7,500 a person a year, and room types and prices at the Beijing campus apartments are listed by the international students office."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Scholarships", "body": [
            ("list", [
                "BNU Freshman Scholarship",
                "BNU Silk Road Muduo Degree Scholarship",
                "Beijing Municipal Government Scholarship for international students",
                "Chinese Government Scholarship (CSC)",
                "International Chinese Language Teachers Scholarship",
            ]),
            ("note", "The first three are assessed by the university and announced by its email; the CSC and the International Chinese Language Teachers Scholarship are assessed by the funding bodies and announced by theirs."),
        ]},
        {"id": "housing", "label": "HOUSING & VISA", "h": "Housing and visa", "body": [
            ("list", [
                "Beijing campus housing: the international students apartments offer single and double rooms; scholarship holders whose award includes housing are assigned a room and do not book.",
                "Off-campus housing in Beijing: register with the local police within 24 hours of moving in, and at enrolment submit the off-campus application and sign the undertaking.",
                "Zhuhai campus: Fenghuang Shuyuan provides on-campus housing at ¥7,500 a person a year.",
                "Visa: admitted students apply for an X1 visa at a Chinese embassy or consulate with the printed electronic Admission Notice and the Visa Application Form for Study in China (JW201/202).",
            ]),
        ]},
        {"id": "notes", "label": "NOTES", "h": "What to watch", "body": [
            ("list", [
                "**There is no written exam.** The assessment is an online interview, and two major choices mean two interviews, scheduled by email.",
                "**The paper documents decide the file.** Online filing closes on 15 March, but paper documents must be posted by 31 March; both steps are required, and missing either ends the review.",
                "**CSCA is compulsory.** Every major now asks for a CSCA subject report, and while a Chinese score of 75 or above waives HSK, CSCA itself cannot be waived.",
                "The personal statement must be handwritten in Chinese; printed versions are refused. Only one recommendation letter is needed, but it must be signed by hand.",
                "Results come in batches from June 2027 through the application system and the email on the form; check the spam folder too.",
                "An admitted student may not hold registration at two or more universities at once.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "2027 北师大本科简章全文（韩语版）", "label_en": "Full 2027 BNU undergraduate guide (Korean)", "url": "https://cafe.daum.net/nihaoabroad/Oul3/916"},
        {"kind": "official", "label_zh": "北师大留学生招生简章 admission-is.bnu.edu.cn", "label_en": "BNU international admissions brochure — admission-is.bnu.edu.cn", "url": "https://admission-is.bnu.edu.cn/zsxm/bkxm/jz2/index.html"},
        {"kind": "official", "label_zh": "2027 外国留学生本科生招生专业目录", "label_en": "2027 major catalog for international undergraduates", "url": "https://admission-is.bnu.edu.cn/zsxm/bkxm/zyml2/4a017efb86e04f968d71b50196d4aab0.html"},
    ],
},

]
