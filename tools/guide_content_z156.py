# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-30 13:00 동기화분 (석·박사 1편)

- 复旦大学 经济学院 2027 专业硕士（中文授课·5 个专业）— 카페 V6Iw/256 (12-30 11:0x 공개 발행)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


def _l(items):
    return ["list", items]


FUDANECON = {
    "slug": "fudan-econ-2027",
    "cat": "grad",
    "order": 245,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/256",
    "checked": "2026. 12. 30",
    "title_zh": "复旦大学 经济学院 2027 专业硕士（中文授课）5 个专业 — 第二批 3 月 31 日截止，学费 2 年 25.8 万元",
    "title_en": "Fudan University School of Economics 2027 professional master's (Chinese-taught), five programmes — round 2 closes 31 March, tuition 258,000 RMB for two years",
    "crumb_zh": "复旦大学 经济学院 专业硕士（2027）",
    "crumb_en": "Fudan University — School of Economics professional master's (2027)",
    "eyebrow_zh": "上海 · 复旦大学 · 1905 年复旦公学 → 1917 年复旦大学 · 中国人自办的第一所高等院校 · 教育部直属 · 985 · 211 · 「双一流」 · 2021 年第二轮「双一流」建设学科 20 个 · 41 个学院（学部）· 17 家附属医院 · 一级学科博士点 46 个 · 硕士点 49 个 · QS 2027 第 26 位 / 经济学院 · 1917 年起源 · 1985 年复院 / 2027 年专业硕士 5 个专业：金融 · 税务 · 国际商务 · 保险 · 资产评估 / 中文授课 · 2 年 · 第二批 2027-03-31 截止 · 第一批 2026-12-10（已截止） / 学费 2 年 258,000 元 · 申请费 800 元不退 / HSK 5 级 240 分以上或 HSK 6 级 180 分以上",
    "eyebrow_en": "SHANGHAI · FUDAN UNIVERSITY · FUDAN PUBLIC SCHOOL 1905, FUDAN UNIVERSITY 1917 · CHINA'S FIRST HIGHER EDUCATION INSTITUTION FOUNDED BY CHINESE · DIRECTLY UNDER THE MOE · 985 · 211 · DOUBLE FIRST-CLASS · 20 DOUBLE FIRST-CLASS DISCIPLINES IN THE SECOND ROUND (2021) · 41 SCHOOLS · 17 AFFILIATED HOSPITALS · 46 FIRST-LEVEL DOCTORAL PROGRAMMES · 49 MASTER'S PROGRAMMES · QS 2027 RANK 26 / SCHOOL OF ECONOMICS · ORIGINS IN 1917 · RESTORED AS A SCHOOL IN 1985 / 2027 PROFESSIONAL MASTER'S, FIVE PROGRAMMES: FINANCE · TAXATION · INTERNATIONAL BUSINESS · INSURANCE · ASSET VALUATION / TAUGHT IN CHINESE · 2 YEARS · ROUND 2 CLOSES 31 MARCH 2027 · ROUND 1 10 DECEMBER 2026 (CLOSED) / TUITION 258,000 RMB FOR TWO YEARS · APPLICATION FEE 800 RMB NON-REFUNDABLE / HSK LEVEL 5 AT 240 OR HSK LEVEL 6 AT 180",
    "h1_zh": "复旦大学 经济学院 2027 年专业硕士（中文授课）外国留学生招生简章",
    "h1_en": "Fudan University School of Economics: 2027 Professional Master's (Chinese-taught) for International Students",
    "sub_zh": "上海杨浦区国权路 579 号 · 金融 · 税务 · 国际商务 · 保险 · 资产评估 5 个专业 · 中文授课 · 2 年 · 第二批 2027-03-31 截止 · 学费 2 年 258,000 元 · 申请费 800 元",
    "sub_en": "579 Guoquan Road, Yangpu, Shanghai · five programmes: finance · taxation · international business · insurance · asset valuation · taught in Chinese · 2 years · round 2 closes 31 March 2027 · tuition 258,000 RMB for two years · application fee 800 RMB",
    "desc_zh": "复旦大学经济学院 2027 年专业硕士（中文授课）外国留学生招生：金融、税务、国际商务、保险、资产评估 5 个专业，学制 2 年。第二批 2027 年 3 月 31 日截止（第一批 12 月 10 日已截止，奖学金只在第一批）。学费 2 年 258,000 元，申请费 800 元不退。HSK 5 级 240 分或 6 级 180 分以上，本科须经济或管理相关专业。",
    "desc_en": "Fudan University School of Economics 2027 professional master's for international students, Chinese-taught: finance, taxation, international business, insurance and asset valuation, two years. Round 2 closes 31 March 2027 (round 1 closed 10 December; scholarships only in round 1). Tuition 258,000 RMB for two years; application fee 800 RMB. HSK Level 5 at 240 or Level 6 at 180; a bachelor's in economics or management-related field is required.",
    "lead_zh": "**复旦大学（Fudan University）经济学院 2027 年专业硕士（中文授课）外国留学生招生**——复旦大学位于**上海**，是**教育部直属**的「985」「211」「双一流」综合性研究型大学。经济学院 2027 年招收**专业硕士 5 个专业**：**金融 · 税务 · 国际商务 · 保险 · 资产评估**，**学制 2 年**，**全部课程以中文授课**。**第二批申请截止 2027 年 3 月 31 日**；**中国政府奖学金（高水平研究生）与上海市政府外国留学生奖学金只在第一批（2026 年 12 月 10 日已截止）受理**。**学费 2 年全程 258,000 元**（按学年分缴），**申请费 800 元不退**。语言要求 **HSK 5 级 240 分以上或 HSK 6 级 180 分以上**，本科专业须为**经济学或管理学相关**。",
    "lead_en": "**Fudan University School of Economics 2027 professional master's for international students (Chinese-taught)** — Fudan University is in **Shanghai** and is a **Ministry of Education**-affiliated comprehensive research university and a **985 · 211 · Double First-Class** university. In 2027 the School of Economics admits to **five professional master's programmes** — **finance, taxation, international business, insurance and asset valuation** — over **two years**, **taught entirely in Chinese**. **Round 2 closes on 31 March 2027**; the **Chinese Government Scholarship (High-Level Graduate) and the Shanghai Government Scholarship for International Students are accepted only in round 1 (10 December 2026, now closed)**. **Tuition is 258,000 RMB for the two years** (paid by academic year), and the **application fee is 800 RMB, non-refundable**. Language: **HSK Level 5 at 240 or HSK Level 6 at 180 or above**; the bachelor's degree must be in **economics or management-related fields**.",
    "tags_zh": [
        "2027 年招生 · 中文授课 · 2 年 · 专业硕士 5 个：金融 · 税务 · 国际商务 · 保险 · 资产评估 · 第二批 2027-03-31 截止 · 奖学金只在第一批",
        "学士学位以上（应届生入学前取得）· 本科须为经济学或管理学相关专业且相关课程成绩良好",
        "HSK 5 级 240 分以上或 HSK 6 级 180 分以上（中文授课学位可凭学校证明免交）",
        "学费 2 年全程 258,000 元（按学年分缴）· 申请费 800 元不退 · 不缴费申请无效",
        "申请材料 10 项：护照（2028-03-01 后有效）· 学位证与认证报告 · 成绩单 · 推荐信 2 封（教授或副教授）· HSK 成绩 · 国籍证明 · 无犯罪记录证明 · 财力证明或经济担保书 · 奖学金申请者另交《外国人体格检查表》· 其他材料",
        "录取结果：第一批 2027 年 3 月上旬起 · 第二批 2027 年 6 月下旬起 — 在申请系统查询",
        "奖学金：中国政府奖学金高水平研究生 · 上海市政府外国留学生奖学金（均只在第一批申请）· 其他按复旦大学外国留学生工作处规定",
    ],
    "tags_en": [
        "2027 entry · taught in Chinese · 2 years · five professional master's: finance · taxation · international business · insurance · asset valuation · round 2 closes 31 March 2027 · scholarships only in round 1",
        "Bachelor's degree or above (final-year students: by enrolment) · bachelor's major in economics or management-related field with good grades in relevant courses",
        "HSK Level 5 at 240 or HSK Level 6 at 180 or above (a Chinese-taught degree certificate from the university may waive HSK)",
        "Tuition 258,000 RMB for the two years (paid by academic year) · application fee 800 RMB non-refundable · an application without payment is invalid",
        "Ten documents: passport (valid beyond 1 March 2028) · degree certificate and verification report · transcript · two recommendation letters (professor or associate professor) · HSK score · nationality documents · non-criminal record · financial proof or guarantee · Foreigner Physical Examination Record for scholarship applicants · other materials",
        "Results: round 1 from early March 2027 · round 2 from late June 2027 — checked in the application system",
        "Scholarships: CSC High-Level Graduate · Shanghai Government Scholarship for International Students (both in round 1 only) · others per the Office of International Students Affairs",
    ],
    "facts_zh": [
        ["学校", "**复旦大学（Fudan University）** · 上海 · 1905 年复旦公学 → 1917 年复旦大学 · 中国人自办的第一所高等院校 · 2000 年与上海医科大学合并 · **教育部直属** · 211 · 985 · **「双一流」**（2021 年第二轮 20 个建设学科）· 12 个学科门类 · 41 个学院（学部）· 17 家附属医院 · 本科专业 87 个 · 一级学科博士点 46 个 · 硕士点 49 个 · 博士后流动站 39 个 · 本科生 16,101 人 · 研究生 37,975 人 · 学历留学生 2,190 人（2026 年 5 月）· 教学科研人员 3,711 人 · 两院院士 47 人 · QS 世界大学排名 2027 第 26 位"],
        ["学院", "**复旦大学经济学院** · 上海杨浦区国权路 579 号 A 栋 · 1917 年起源 · 1985 年复院 · 中国内地最知名的经济学教育与研究机构之一 · 使命「经韬济略、求实创新」· 理论与应用经济学并重 · 经济系 · 世界经济系 · 国际金融系 · 公共经济系 · 风险管理与保险系 · 世界经济研究所 · 中国社会主义市场经济研究中心 · 金融研究院等 8 个单位 · 「985 工程」创新基地 1 个 · 研究机构 28 个 · 博士学位授予专业 9 个 · 硕士学位授予专业 12 个 · 专业硕士 5 个类别 · 学士 5 个专业 · 出版国家级甲类核心学术期刊《世界经济文汇》· 与世界银行及美·日等海外学术机构交流资料，设欧洲共同体中心"],
        ["项目", "**2027 年专业硕士（中文授课）外国留学生 — 5 个专业**：**025100 金融硕士** · **025300 税务硕士** · **025400 国际商务硕士** · **025500 保险硕士** · **025600 资产评估硕士** · 学制 **2 年** · 全部中文授课 · 中国学生与国际学生同班混合编班 · 实务导向课程 + 最新案例 + AI 辅助教学 · 学术导师与业界导师并行的「双导师制」· 与上海国际金融中心建设相衔接"],
        ["申请时间", "**第一批 2026-11-05 ~ 2026-12-10（已截止）· 第二批 2027-03-31 截止** · 全部为北京时间 · 中国政府奖学金高水平研究生项目与上海市政府外国留学生奖学金**只在第一批**申请"],
        ["申请资格", "**非中国国籍、持外国护照** · 身心健康、无违法记录 · **学士学位以上**（应届生须在入学前取得学士学位）· **本科专业须为经济学或管理学相关**，修过相关专业课程且成绩良好 · **HSK 5 级 240 分以上或 HSK 6 级 180 分以上**（本科或硕士阶段为中文授课者，可提交学校出具的中文授课证明免交 HSK）· 申请费 800 元，在线支付，不退；未缴费申请无效"],
        ["申请材料", "**10 项** — ①护照信息面（有效期至 2028-03-01 之后）②最高学历·学位证明：学士学位证书原件；海外学位须提交教育部留学服务中心（CSCSE）学历学位认证书；应届生交预毕业证明原件，入学前或入学后规定期限内补交认证书 ③最高学历全部科目成绩单（非中英文附公证译文）④推荐信 2 封（教授或副教授撰写的中文或英文原件，推荐人本人签名；可自行上传或发送链接由推荐人在线填写）⑤中文能力证明：HSK 5 级 240 分以上或 HSK 6 级 180 分以上（中文授课学位可凭证明代替）⑥国籍证明：原中国国籍者交《中华人民共和国退籍证书》与户口注销证明；曾持《中华人民共和国旅行证》或《出入境通行证》者也交同样材料 ⑦无犯罪记录证明 ⑧经济能力证明或经济担保证明（他人担保者填写《复旦大学外国留学生经济担保书》）⑨《外国人健康检查表》— 仅奖学金申请者（原件，中文或英文，检查结果 6 个月有效；在华持有效居留许可或永居身份证者可替代）⑩其他材料 — 获奖证书、发表论文等"],
        ["申请流程", "复旦外国留学生申请系统 → 注册 → 选择申请项目 → 填写信息 → 上传材料 → 点击「提交」→ 在线缴纳申请费 800 元 → 经济学院审核材料并考察 → 录取结果查询（第一批 2027 年 3 月上旬起，第二批 2027 年 6 月下旬起，在申请系统查看）→ 录取者下载电子版正式录取通知书 → 邮件确认奖学金结果"],
        ["费用", "**学费 2 年全程 258,000 元** — 按学年分缴；超出学制的学费按有关规定缴纳 · **申请费 800 元**，与学费分开，不退 · 提交材料后不再接受补充材料 · 录取后至完成入学注册前不能更改护照信息，录取后不能更改国籍 · 国籍认定以中国公安机关出入境管理部门的国籍判定结论为准"],
        ["奖学金", "**中国政府奖学金高水平研究生项目**与**上海市政府外国留学生奖学金** — 只在第一批申请期间（2026-11-05 ~ 12-10）受理 · 其他奖学金按复旦大学外国留学生工作处发布的细则"],
    ],
    "facts_en": [
        ["University", "**Fudan University** · Shanghai · Fudan Public School 1905 → Fudan University 1917 · China's first higher education institution founded by Chinese · merged with Shanghai Medical University in 2000 · **directly under the Ministry of Education** · 211 · 985 · **Double First-Class** (20 disciplines in the second round, 2021) · 12 discipline categories · 41 schools · 17 affiliated hospitals · 87 bachelor's majors · 46 first-level doctoral programmes · 49 master's programmes · 39 post-doctoral stations · 16,101 undergraduates · 37,975 graduate students · 2,190 degree-seeking international students (May 2026) · 3,711 teaching and research staff · 47 academicians · QS World University Rankings 2027: 26th"],
        ["School", "**Fudan University School of Economics** · Building A, 579 Guoquan Road, Yangpu District, Shanghai · origins in 1917 · restored as a school in 1985 · one of mainland China's best-known economics education and research institutions · motto '经韬济略、求实创新' · balanced theoretical and applied economics · eight units — Department of Economics, Department of World Economy, Department of International Finance, Department of Public Economics, Department of Risk Management and Insurance, Institute of World Economy, China Centre for Socialist Market Economy Research, Institute of Finance · one '985 Project' innovation base · 28 research institutions · 9 doctoral programmes · 12 master's programmes · 5 professional master's categories · 5 bachelor's majors · publishes the national A-class core journal 《世界经济文汇》 · exchanges materials with the World Bank and academic institutions in the US, Japan and elsewhere · hosts a European Community Centre"],
        ["Programmes", "**2027 professional master's for international students (Chinese-taught) — five programmes**: **025100 Finance** · **025300 Taxation** · **025400 International Business** · **025500 Insurance** · **025600 Asset Valuation** · two years · taught entirely in Chinese · Chinese and international students are taught in mixed classes · practice-oriented courses with recent cases and AI-assisted teaching · a 'dual supervisor' system pairing an academic supervisor with an industry supervisor · linked to building the Shanghai International Financial Centre"],
        ["Timeline", "**Round 1: 5 November to 10 December 2026 (closed) · round 2 closes 31 March 2027** · all times are Beijing time · the Chinese Government Scholarship High-Level Graduate Programme and the Shanghai Government Scholarship for International Students are accepted **only in round 1**"],
        ["Eligibility", "**Non-Chinese nationality with a foreign passport** · physically and mentally healthy, no record of legal violations · **bachelor's degree or above** (final-year students must obtain it before enrolment) · **bachelor's major must be in economics or management-related fields**, with relevant courses and good grades · **HSK Level 5 at 240 or HSK Level 6 at 180 or above** (a Chinese-taught degree at bachelor's or master's level may waive HSK with a university certificate) · application fee 800 RMB, paid online, non-refundable; an application without payment is invalid"],
        ["Documents", "**Ten items** — 1) passport information page (valid beyond 1 March 2028) 2) highest degree and diploma: original bachelor's degree certificate; overseas degrees require CSCSE verification from the Ministry of Education's service centre; final-year students submit a provisional graduation certificate and add the verification before or after enrolment within the stated period 3) transcript of all subjects of the highest degree (notarised translation if not in Chinese or English) 4) two recommendation letters (original in Chinese or English from a professor or associate professor, signed by the referee; uploaded directly or via a link for the referee) 5) Chinese ability: HSK Level 5 at 240 or Level 6 at 180 or above (a Chinese-taught degree certificate may replace it) 6) nationality documents: former Chinese nationals submit the Renunciation of Chinese Nationality certificate and household registration cancellation certificate; holders of the PRC Travel Document or Exit-Entry Permit do the same 7) non-criminal record certificate 8) proof of financial capacity or financial guarantee (fill in Fudan's international student financial guarantee form if a third party guarantees) 9) Foreigner Physical Examination Form — scholarship applicants only (original, Chinese or English, valid 6 months; a valid residence permit or permanent residence ID card may replace it for those in China) 10) other materials — award certificates, published papers and the like"],
        ["Process", "Fudan international student application system → register → choose the programme → fill in the information → upload documents → click 'Submit' → pay the 800 RMB application fee online → School of Economics reviews the documents and considers the applicant → results (round 1 from early March 2027, round 2 from late June 2027, in the application system) → admitted students download the electronic formal admission notice → scholarship result by email"],
        ["Costs", "**Tuition 258,000 RMB for the two years** — paid by academic year; tuition beyond the standard duration follows the relevant rules · **application fee 800 RMB**, separate from tuition, non-refundable · no additional documents are accepted after submission · passport information cannot be changed after admission until enrolment is completed, and nationality cannot be changed after admission · nationality is decided by the exit-entry administration of the Chinese public security authority"],
        ["Scholarships", "**Chinese Government Scholarship High-Level Graduate Programme** and **Shanghai Government Scholarship for International Students** — accepted only during round 1 (5 November to 10 December 2026) · other scholarships follow the rules published by Fudan's Office of International Students Affairs"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMME", "h": "5 个专业：金融 · 税务 · 国际商务 · 保险 · 资产评估 — 2 年 · 中文授课", "body": [
            _p("复旦大学经济学院 2027 年面向外国留学生招收**专业硕士（中文授课）5 个专业**：**金融硕士、税务硕士、国际商务硕士、保险硕士、资产评估硕士**。学制 **2 年**，全部课程以**中文**授课。"),
            _p("外国留学生**申请分两批：第一批 2026 年 12 月 10 日已截止，第二批 2027 年 3 月 31 日截止**。如要连同奖学金一起申请，必须在第一批提交——**中国政府奖学金高水平研究生项目与上海市政府外国留学生奖学金只在第一批受理**。"),
            _p("**申请费 800 元**，在线支付，**不退**；不缴费的申请按无效处理。"),
            _t(["专业代码", "专业", "细分方向"], [
                ["025100", "金融硕士", "基金管理 · 量化投资 · 投资银行 · 资产管理 · 金融科技 · 定量金融"],
                ["025300", "税务硕士", "企业税务合规筹划与风险管理 · 国际税收"],
                ["025400", "国际商务硕士", "国际经营与管理 · 国际金融与投资"],
                ["025500", "保险硕士", "保险学 · 保险技术（保险科技）"],
                ["025600", "资产评估硕士", "资产评估"],
            ]),
            _n("以上专业·方向以复旦大学经济学院 2027 年招生简章为准。"),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "中国学生与国际学生混合编班 · 双导师制 · 实务导向", "body": [
            _p("据指南，该项目采用**中国学生与国际学生同班混合编班**的方式，运用**实务导向课程、最新案例与 AI 辅助教学**，并设学术导师与业界导师并行的「**双导师制**」，帮助学生连接学术与产业。"),
            _p("项目与**上海国际金融中心建设**相衔接，在上海就读、直接了解中国经济的运作。"),
            _p("学制 **2 年**，全部**中文授课**。毕业授予复旦大学专业硕士学位（金融硕士·税务硕士·国际商务硕士·保险硕士·资产评估硕士）。"),
            _t(["项目", "内容"], [
                ["学制", "2 年"],
                ["授课语言", "中文"],
                ["编班", "中国学生与国际学生同班混合编班"],
                ["教学方式", "实务导向课程 · 最新案例 · AI 辅助教学"],
                ["导师", "学术导师 + 业界导师「双导师制」"],
                ["背景", "与上海国际金融中心建设相衔接"],
            ]),
            _n("课程安排以复旦大学经济学院 2027 年招生简章为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "学士学位 · 经济·管理相关专业 · HSK 5 级 240 分", "body": [
            _p("申请人须是**持外国护照的非中国国籍公民**，身心健康、无违法记录。"),
            _p("须有**学士学位以上**。应届毕业生须在入学前取得学士学位。"),
            _p("**专业背景要求**：本科专业须为**经济学或管理学相关**，修过相关专业课程且成绩良好。"),
            _p("中文能力须达到 **HSK 5 级 240 分以上或 HSK 6 级 180 分以上**。本科或硕士阶段为中文授课的，可提交学校出具的中文授课证明，免交 HSK 成绩。"),
            _p("**申请费 800 元**，在线支付，任何情况下都不退还，未缴纳的申请无效。"),
            _t(["项目", "标准"], [
                ["国籍·身体", "持外国护照的非中国国籍申请人，身心健康，无违法记录"],
                ["学历", "学士学位以上；应届生须在入学前取得学士学位"],
                ["专业背景", "本科专业须为经济学或管理学相关，修过相关专业课程且成绩良好"],
                ["语言", "HSK 5 级 240 分以上或 HSK 6 级 180 分以上；本科·硕士阶段中文授课者可凭学校中文授课证明免交"],
                ["申请费", "800 元 — 在线支付，不退；未缴费申请无效"],
            ]),
            _n("专业背景与语言要求以复旦大学经济学院 2027 年招生简章为准。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "护照 · 学位证明 · 成绩单 · 推荐信 2 封等 10 项", "body": [
            _p("复旦大学经济学院要求外国留学生提交 **10 项材料**。非中文或英文的材料须附**公证译文**。"),
            _p("护照须**在 2028 年 3 月 1 日之后仍有效**。最高学历证明为学士学位证书原件；海外大学学位原则上须提交中国教育部留学服务中心（CSCSE）的**学历学位认证书**。应届生提交预毕业证明原件，并在入学前或入学后规定期限内补交认证书。"),
            _p("**推荐信 2 封**：须为**教授或副教授**撰写的中文或英文原件，**推荐人本人签名**。申请人可自行上传，也可把链接发给推荐人由推荐人在线填写。"),
            _p("原中国国籍者须提交《**中华人民共和国退籍证书**》与**中国户口注销证明**。曾持有《中华人民共和国旅行证》或《出入境通行证》的申请人也提交同样材料。"),
            _p("申请奖学金的申请人还须提交《**外国人健康检查表**》原件，须用中文或英文填写，检查结果 **6 个月有效**；已在中国居住并持有有效外国人居留许可或外国人永久居留身份证者，可用该材料代替。"),
            _t(["序号", "提交材料"], [
                ["1", "护照信息面 — 有效期至 2028 年 3 月 1 日之后"],
                ["2", "最高学历·学位证明 — 学士学位证书原件；海外学位原则上提交 CSCSE 学历学位认证书；应届生交预毕业证明原件，入学前或入学后规定期限内补交认证书"],
                ["3", "最高学历全部科目成绩单 — 非中英文附公证译文"],
                ["4", "推荐信 2 封 — 教授或副教授撰写的中文·英文原件，推荐人本人签名；可直接上传或发链接请推荐人在线填写"],
                ["5", "中文能力证明 — HSK 5 级 240 分以上或 HSK 6 级 180 分以上；中文授课学位可凭证明代替"],
                ["6", "国籍证明 — 原中国国籍者交《中华人民共和国退籍证书》与户口注销证明；曾持《中华人民共和国旅行证》或《出入境通行证》者同"],
                ["7", "无犯罪记录证明"],
                ["8", "经济能力证明或经济担保证明 — 他人担保者填写《复旦大学外国留学生经济担保书》"],
                ["9", "《外国人健康检查表》— 仅奖学金申请者；原件，中文或英文，6 个月有效；在华持有效居留许可或永居身份证者可替代"],
                ["10", "其他材料 — 获奖证书、发表论文等学习能力与综合素质证明材料"],
            ]),
            _n("提交材料后不再接受补充材料。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 800 元申请费 → 学院审核·考察 → 3 月上旬 / 6 月下旬结果", "body": [
            _p("申请通过**复旦大学外国留学生申请系统**提交：先注册会员，选择申请类型，填写申请信息并上传材料，最后点击「**提交**」按钮。"),
            _p("提交材料后，在线缴纳**申请费 800 元**。不缴费的申请按无效处理。"),
            _p("经济学院审核申请材料后对申请人进行考察。**录取结果：第一批 2027 年 3 月上旬起，第二批 2027 年 6 月下旬起**，可在申请系统查看。"),
            _p("录取者在申请系统下载电子版正式录取通知书，并通过邮件收到奖学金结果。"),
            _t(["步骤", "内容"], [
                ["① 在线申请", "复旦大学外国留学生申请系统 — 注册、选择申请类型、填写信息、上传材料并点击「提交」"],
                ["② 申请费", "800 元 — 在线支付，不退；未缴费申请无效"],
                ["③ 院系审核·考察", "经济学院审核申请材料并考察申请人"],
                ["④ 结果查询", "第一批 2027 年 3 月上旬起，第二批 2027 年 6 月下旬起 — 在申请系统查看"],
                ["⑤ 录取通知·奖学金", "申请系统下载电子版正式录取通知书，邮件接收奖学金结果"],
            ]),
            _n("录取安排以复旦大学经济学院通知为准。"),
        ]},
        {"id": "fees", "label": "COST", "h": "2 年全程 258,000 元 · 申请费 800 元", "body": [
            _p("**学费为 2 年全程 258,000 元**，按学年分缴；超出学制的学费按有关规定缴纳。"),
            _p("**申请费 800 元**与学费分开，**不退**。"),
            _p("指南还写明：提交材料后不再接受补充材料；录取后至完成入学注册前不能更改护照信息，录取后不能更改国籍；申请人同时具有外国国籍与中国国籍的，以中国公安机关出入境管理部门的国籍判定结论为准。"),
            _t(["项目", "金额·内容"], [
                ["学费", "258,000 元 / 2 年全程 — 按学年分缴；超出学制的学费按有关规定"],
                ["申请费", "800 元 — 不退"],
                ["学制·语言", "2 年 · 中文"],
                ["中国政府奖学金高水平研究生", "只在第一批申请期间（2026-11-05 ~ 12-10）受理"],
                ["上海市政府外国留学生奖学金", "只在第一批申请期间受理"],
                ["其他奖学金", "按复旦大学外国留学生工作处发布的细则"],
            ]),
            _n("费用以复旦大学经济学院 2027 年招生简章为准。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金·上海市政府奖学金只在第一批申请", "body": [
            _p("**中国政府奖学金高水平研究生项目**与**上海市政府外国留学生奖学金**可在**第一批申请期间（2026 年 11 月 5 日 ~ 12 月 10 日）**申请。"),
            _p("其他奖学金按复旦大学外国留学生工作处发布的细则执行。"),
            _n("奖学金项目与金额以学校公布为准。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1917 年起源 · 1985 年复院 · 复旦 985·211·双一流 · QS 2027 第 26 位", "body": [
            _p("复旦大学经济学院 **1917 年** 起源，**1985 年** 复院。指南介绍它已成长为中国内地最知名的经济学教育与研究机构之一，以「**经韬济略，求实创新**」为使命。"),
            _p("学院形成理论经济学与应用经济学并重的学科格局，设经济系、世界经济系、国际金融系、公共经济系、风险管理与保险系、世界经济研究所、中国社会主义市场经济研究中心、金融研究院等 **8 个** 单位，拥有「985 工程」创新基地 1 个、研究机构 28 个。"),
            _p("学院有博士学位授予专业 9 个、硕士学位授予专业 12 个、专业硕士 5 个类别、学士 5 个专业；出版国家级甲类核心学术期刊《**世界经济文汇**》，与世界银行及美国、日本等海外学术机构交流资料，并设欧洲共同体中心。学院位于**上海市杨浦区国权路 579 号 A 栋**。"),
            _p("复旦大学 1905 年从**复旦公学**起步，是**教育部直属**的综合性研究型大学，国家「985」「211」「双一流」建设高校，2021 年第二轮「双一流」建设学科 20 个；现有学院（学部）41 个、附属医院 17 家、本科专业 87 个、一级学科博士点 46 个、硕士点 49 个、博士后流动站 39 个；本科生 16,101 人、研究生 37,975 人、学历留学生 2,190 人（2026 年 5 月），教学科研人员 3,711 人、两院院士 47 人；**QS 世界大学排名 2027 第 26 位**。"),
            _t(["项目", "复旦大学经济学院"], [
                ["位置", "上海市杨浦区国权路 579 号 A 栋"],
                ["沿革", "1917 年起源 · 1985 年复院"],
                ["学科格局", "理论经济学与应用经济学并重"],
                ["构成", "经济系 · 世界经济系 · 国际金融系 · 公共经济系 · 风险管理与保险系 · 世界经济研究所 · 中国社会主义市场经济研究中心 · 金融研究院等 8 个单位"],
                ["研究", "「985 工程」创新基地 1 个 · 研究机构 28 个"],
                ["学位", "博士学位授予专业 9 个 · 硕士学位授予专业 12 个 · 专业硕士 5 个类别 · 学士 5 个专业"],
                ["刊物", "《世界经济文汇》— 国家级甲类核心学术期刊"],
                ["国际交流", "与世界银行及美·日等学术机构交流资料 · 设欧洲共同体中心"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 8 个问题", "body": [
            _p("**Q. 2027 年外国留学生申请什么时候截止？** A. 第二批 2027 年 3 月 31 日截止。第一批 2026 年 12 月 10 日已截止，奖学金只在第一批受理。"),
            _p("**Q. 招哪些专业？** A. 金融硕士、税务硕士、国际商务硕士、保险硕士、资产评估硕士 5 个专业，全部中文授课，学制 2 年。"),
            _p("**Q. 学费多少？** A. 2 年全程 258,000 元，按学年分缴。申请费 800 元另计，不退。"),
            _p("**Q. 语言要求？** A. HSK 5 级 240 分以上或 HSK 6 级 180 分以上。本科或硕士阶段为中文授课的，可凭学校证明免交 HSK。"),
            _p("**Q. 本科专业有要求吗？** A. 本科专业须为经济学或管理学相关，修过相关专业课程且成绩良好。"),
            _p("**Q. 要交哪些材料？** A. 护照复印件、最高学历学位证明、全学历成绩单、推荐信 2 封、HSK 成绩、国籍证明、无犯罪记录证明、经济能力证明（或担保书）；奖学金申请者另交《外国人健康检查表》，还可附其他证明材料。"),
            _p("**Q. 推荐信怎么交？** A. 教授或副教授撰写的中文·英文原件，推荐人本人签名。可自己上传，也可把链接发给推荐人在线填写。"),
            _p("**Q. 有哪些奖学金？** A. 第一批可申请中国政府奖学金高水平研究生项目与上海市政府外国留学生奖学金；其他按复旦大学外国留学生工作处细则。"),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMME", "h": "Five programmes: finance · taxation · international business · insurance · asset valuation — 2 years · Chinese", "body": [
            _p("In 2027 Fudan University's School of Economics admits international students to **five professional master's programmes (Chinese-taught)**: **Finance, Taxation, International Business, Insurance and Asset Valuation**. The duration is **two years** and **all courses are taught in Chinese**."),
            _p("**Applications run in two rounds: round 1 closed on 10 December 2026 and round 2 closes on 31 March 2027.** To apply together with a scholarship, the application must be in round 1 — **the Chinese Government Scholarship High-Level Graduate Programme and the Shanghai Government Scholarship for International Students are accepted only in round 1**."),
            _p("The **800 RMB application fee** is paid online and is **non-refundable**; an application without payment is invalid."),
            _t(["Code", "Programme", "Tracks"], [
                ["025100", "Finance", "Fund management · quantitative investment · investment banking · asset management · fintech · quantitative finance"],
                ["025300", "Taxation", "Corporate tax compliance planning and risk management · international taxation"],
                ["025400", "International Business", "International business and management · international finance and investment"],
                ["025500", "Insurance", "Insurance studies · insurance technology (insurtech)"],
                ["025600", "Asset Valuation", "Asset valuation"],
            ]),
            _n("Programmes and tracks follow the School of Economics 2027 admissions guide."),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "Mixed classes with Chinese students · dual supervisors · practice-oriented", "body": [
            _p("According to the guide, the programme puts **Chinese and international students in the same mixed classes**, uses **practice-oriented courses, recent cases and AI-assisted teaching**, and runs a '**dual supervisor**' system with both an academic supervisor and an industry supervisor to connect study with industry."),
            _p("The programme is linked to **building the Shanghai International Financial Centre**: students study in Shanghai and come to understand the Chinese economy directly."),
            _p("The duration is **two years**, **taught entirely in Chinese**. Graduates receive a Fudan professional master's degree (Master of Finance, Taxation, International Business, Insurance or Asset Valuation)."),
            _t(["Item", "Content"], [
                ["Duration", "2 years"],
                ["Language", "Chinese"],
                ["Classes", "Chinese and international students in mixed classes"],
                ["Teaching", "Practice-oriented courses · recent cases · AI-assisted teaching"],
                ["Supervisors", "Academic supervisor + industry supervisor — the dual-supervisor system"],
                ["Link", "Tied to building the Shanghai International Financial Centre"],
            ]),
            _n("Course arrangements follow the School of Economics 2027 admissions guide."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Bachelor's degree · economics or management-related major · HSK Level 5 at 240", "body": [
            _p("Applicants must be **non-Chinese nationals holding a foreign passport**, physically and mentally healthy and with no record of legal violations."),
            _p("A **bachelor's degree or above** is required. Final-year students must obtain the bachelor's degree before enrolment."),
            _p("**Subject requirement**: the bachelor's major must be in **economics or management-related fields**, with relevant courses passed and good grades."),
            _p("Chinese ability must reach **HSK Level 5 at 240 or HSK Level 6 at 180 or above**. Those whose bachelor's or master's programme was taught in Chinese may submit the university's certificate of Chinese-medium instruction and waive the HSK score."),
            _p("The **800 RMB application fee** is paid online, is non-refundable in any case, and an application without payment is invalid."),
            _t(["Item", "Standard"], [
                ["Nationality and health", "Non-Chinese national with a foreign passport, physically and mentally healthy, no record of legal violations"],
                ["Education", "Bachelor's degree or above; final-year students must obtain it before enrolment"],
                ["Subject background", "Bachelor's major in economics or management-related fields, relevant courses passed with good grades"],
                ["Language", "HSK Level 5 at 240 or Level 6 at 180 or above; a Chinese-taught bachelor's or master's degree may waive HSK with a university certificate"],
                ["Application fee", "800 RMB — paid online, non-refundable; an application without payment is invalid"],
            ]),
            _n("Subject background and language requirements follow the School of Economics 2027 admissions guide."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Passport · degree · transcript · two recommendation letters — ten items", "body": [
            _p("The School of Economics asks international applicants for **ten documents**. Documents not in Chinese or English need **notarised translations**."),
            _p("The passport must be **valid beyond 1 March 2028**. The highest degree is the original bachelor's degree certificate; degrees from overseas universities in principle require the **CSCSE verification report** from the Chinese Ministry of Education's service centre for study abroad. Final-year students submit an original provisional graduation certificate and add the verification before or after enrolment within the stated period."),
            _p("**Two recommendation letters**: original in Chinese or English from a **professor or associate professor**, **signed by the referee**. Applicants may upload them or send a link for the referee to complete online."),
            _p("Former Chinese nationals submit the **Renunciation of Chinese Nationality certificate** and the **Chinese household registration cancellation certificate**. Holders of the PRC Travel Document or Exit-Entry Permit do the same."),
            _p("Scholarship applicants also submit the original **Foreigner Physical Examination Form**, filled in Chinese or English, valid for **6 months**; those living in China with a valid foreigner residence permit or permanent residence ID card may submit that instead."),
            _t(["No.", "Document"], [
                ["1", "Passport information page — valid beyond 1 March 2028"],
                ["2", "Highest degree and diploma — original bachelor's degree certificate; CSCSE verification for overseas degrees; final-year students submit an original provisional graduation certificate and add the verification before or after enrolment"],
                ["3", "Transcript of all subjects of the highest degree — notarised translation if not in Chinese or English"],
                ["4", "Two recommendation letters — original in Chinese or English from a professor or associate professor, signed by the referee; upload directly or send a link"],
                ["5", "Proof of Chinese ability — HSK Level 5 at 240 or Level 6 at 180 or above; a Chinese-taught degree certificate may replace it"],
                ["6", "Nationality documents — former Chinese nationals submit the Renunciation of Chinese Nationality certificate and household registration cancellation certificate; holders of the PRC Travel Document or Exit-Entry Permit likewise"],
                ["7", "Non-criminal record certificate"],
                ["8", "Proof of financial capacity or financial guarantee — fill in Fudan's international student financial guarantee form if a third party guarantees"],
                ["9", "Foreigner Physical Examination Form — scholarship applicants only; original, Chinese or English, valid 6 months; a valid residence permit or permanent residence ID card may replace it for those in China"],
                ["10", "Other materials — award certificates, published papers and other proof of ability and qualities"],
            ]),
            _n("No additional documents are accepted after submission."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online → 800 RMB fee → school review → results early March / late June", "body": [
            _p("Apply through the **Fudan University international student application system**: register, choose the application type, fill in the information and upload the documents, then click the '**Submit**' button."),
            _p("After submitting, pay the **800 RMB application fee** online. An application without payment is invalid."),
            _p("The School of Economics reviews the documents and considers the applicant. **Results: round 1 from early March 2027 and round 2 from late June 2027**, viewable in the application system."),
            _p("Admitted students download the electronic formal admission notice from the application system and receive the scholarship result by email."),
            _t(["Step", "Content"], [
                ["1 Online application", "Fudan international student application system — register, choose the type, fill in the information, upload documents and click 'Submit'"],
                ["2 Application fee", "800 RMB — paid online, non-refundable; an application without payment is invalid"],
                ["3 School review", "The School of Economics reviews the documents and considers the applicant"],
                ["4 Results", "Round 1 from early March 2027, round 2 from late June 2027 — in the application system"],
                ["5 Offer and scholarship", "Download the electronic formal admission notice from the system; scholarship result by email"],
            ]),
            _n("Admission arrangements follow notices from the School of Economics."),
        ]},
        {"id": "fees", "label": "COST", "h": "258,000 RMB for two years · application fee 800 RMB", "body": [
            _p("**Tuition is 258,000 RMB for the two years**, paid by academic year; tuition beyond the standard duration follows the relevant rules."),
            _p("The **800 RMB application fee** is separate from tuition and is **non-refundable**."),
            _p("The guide also states: no additional documents are accepted after submission; passport information cannot be changed after admission until enrolment is completed, and nationality cannot be changed after admission; where an applicant holds both foreign and Chinese nationality, the nationality decision of the exit-entry administration of the Chinese public security authority applies."),
            _t(["Item", "Amount or content"], [
                ["Tuition", "258,000 RMB for the two years — paid by academic year; beyond the standard duration per the rules"],
                ["Application fee", "800 RMB — non-refundable"],
                ["Duration and language", "2 years · Chinese"],
                ["CSC High-Level Graduate", "Accepted only in round 1 (5 November to 10 December 2026)"],
                ["Shanghai Government Scholarship", "Accepted only in round 1"],
                ["Other scholarships", "Per the rules of Fudan's Office of International Students Affairs"],
            ]),
            _n("Fees follow the School of Economics 2027 admissions guide."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "CSC and Shanghai Government scholarships only in round 1", "body": [
            _p("The **Chinese Government Scholarship High-Level Graduate Programme** and the **Shanghai Government Scholarship for International Students** may be applied for during **round 1 (5 November to 10 December 2026)**."),
            _p("Other scholarships follow the rules published by Fudan's Office of International Students Affairs."),
            _n("Scholarship programmes and amounts follow university notices."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Origins 1917 · restored 1985 · Fudan 985 · 211 · Double First-Class · QS 2027 rank 26", "body": [
            _p("Fudan's School of Economics has its origins in **1917** and was restored as a school in **1985**. The guide describes it as one of mainland China's best-known economics education and research institutions, with the mission '**经韬济略，求实创新**'."),
            _p("The school balances theoretical and applied economics and has **eight units** — the Department of Economics, Department of World Economy, Department of International Finance, Department of Public Economics, Department of Risk Management and Insurance, Institute of World Economy, China Centre for Socialist Market Economy Research and Institute of Finance — with one '985 Project' innovation base and 28 research institutions."),
            _p("It has 9 doctoral programmes, 12 master's programmes, 5 professional master's categories and 5 bachelor's majors; it publishes the national A-class core journal 《**世界经济文汇**》, exchanges materials with the World Bank and academic institutions in the US and Japan, and hosts a European Community Centre. The school is at **Building A, 579 Guoquan Road, Yangpu District, Shanghai**."),
            _p("Fudan University began as **Fudan Public School** in 1905 and is a comprehensive research university **directly under the Ministry of Education**, a national **985 · 211 · Double First-Class** university with 20 Double First-Class disciplines in the second round (2021). It has 41 schools, 17 affiliated hospitals, 87 bachelor's majors, 46 first-level doctoral programmes, 49 master's programmes and 39 post-doctoral stations; 16,101 undergraduates, 37,975 graduate students and 2,190 degree-seeking international students (May 2026); 3,711 teaching and research staff and 47 academicians. It ranks **26th in the QS World University Rankings 2027**."),
            _t(["Item", "Fudan School of Economics"], [
                ["Location", "Building A, 579 Guoquan Road, Yangpu District, Shanghai"],
                ["History", "Origins 1917 · restored as a school 1985"],
                ["Structure", "Balanced theoretical and applied economics"],
                ["Units", "Department of Economics · World Economy · International Finance · Public Economics · Risk Management and Insurance · Institute of World Economy · China Centre for Socialist Market Economy Research · Institute of Finance — 8"],
                ["Research", "One '985 Project' innovation base · 28 research institutions"],
                ["Degrees", "9 doctoral programmes · 12 master's programmes · 5 professional master's categories · 5 bachelor's majors"],
                ["Journal", "《世界经济文汇》— national A-class core academic journal"],
                ["International", "Material exchanges with the World Bank and institutions in the US and Japan · European Community Centre"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The eight questions asked most", "body": [
            _p("**Q. When is the 2027 deadline for international students?** A. Round 2 closes on 31 March 2027. Round 1 closed on 10 December 2026; scholarships are considered only in round 1."),
            _p("**Q. Which programmes are offered?** A. Finance, Taxation, International Business, Insurance and Asset Valuation — all taught in Chinese, two years."),
            _p("**Q. How much is tuition?** A. 258,000 RMB for the two years, paid by academic year. The 800 RMB application fee is separate and non-refundable."),
            _p("**Q. What are the language requirements?** A. HSK Level 5 at 240 or HSK Level 6 at 180 or above. A Chinese-taught bachelor's or master's degree may waive HSK with a university certificate."),
            _p("**Q. Is there a bachelor's subject requirement?** A. Yes: the bachelor's major must be economics or management-related, with relevant courses and good grades."),
            _p("**Q. Which documents do I submit?** A. Passport copy, highest degree and diploma, transcript, two recommendation letters, HSK score, nationality documents, non-criminal record, financial proof or guarantee; scholarship applicants add the Foreigner Physical Examination Form and may add other supporting materials."),
            _p("**Q. How are recommendation letters submitted?** A. Original in Chinese or English from a professor or associate professor, signed by the referee; upload directly or send a link for the referee to complete online."),
            _p("**Q. Which scholarships are available?** A. In round 1, the Chinese Government Scholarship High-Level Graduate Programme and the Shanghai Government Scholarship for International Students; others per Fudan's Office of International Students Affairs."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/256", "label_zh": "다음 카페 요강 글 (V6Iw/256)", "label_en": "Cafe post (V6Iw/256)", "kind": "cafe"},
    ],
}


PAGES = [FUDANECON]
