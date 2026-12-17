# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-17 17시 동기화분 4편 (장학금·대학원·조기유학)

- 2027 上海市政府奖学金(외국유학생) — 카페 V6Iw/18 (12-17 13:43)
- 吉林大学 2027/2028 中国政府奖学金 高水平研究生 — 카페 V6Iw/19 (12-17 16:53)
- 中国人民大学 哲学院 2027 中国哲学与文化(CPC) 英文硕士 — 카페 Oul2/853 (12-17 16:55)
- 华东师大二附中 国际部 2027年9月 6年级 入学 — 카페 Oul4/250 (12-17 11:54, 13시 보류분)

근거(직접 확인)
华东师范大学 上海市政府奖学金(本科·研究生) https://lxs.ecnu.edu.cn/cn_scholarship_undergraduate_shanghai_government_scholarship/list.htm
  https://lxs.ecnu.edu.cn/cn_scholarship_graduate_shanghai_government_scholarship/list.htm
上海体育大学 2027 上海市外国留学生政府奖学金项目招生简章
  http://admission.sus.edu.cn/html/article_content/202612/2CC06CC76CCC40B9A213CB8C8BCDC8DC.shtml
吉林大学国际教育学院 https://cie.jlu.edu.cn/info/1060/3833.htm (2026-11-03)
中国人民大学哲学院 https://phi.ruc.edu.cn/gjjl/qywss/qywssxmzs/88229e50c763452b8d288b4185ae5244.htm (2026-12-15)
华东师大二附中 http://www.hsefz.cn/2026/12/id-enrollment-zj20261207/ (2026-12-07) · http://www.hseid.com/recruit.htm

원문에 있는 값만 실었고, 원문의 유학원 배제 문구는 넣지 않았다.
"""

PAGES = [

# ────────────────────────────────────────────────────────────── 상하이시 정부장학금
{
    "slug": "shanghai-sgs-2027",
    "cat": "scholarship",
    "order": 12,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/18",
    "checked": "2026. 12. 17",
    "title_zh": "上海市政府奖学金 2027 — 本科月 2,500 元、硕士 3,000 元、博士 3,500 元，各校分别受理",
    "title_en": "Shanghai Municipal Government Scholarship 2027 — 2,500 RMB a month for bachelor's, 3,000 for master's, 3,500 for doctoral, filed school by school",
    "crumb_zh": "上海市政府奖学金（2027）",
    "crumb_en": "Shanghai Municipal Government Scholarship (2027)",
    "eyebrow_zh": "A 类全额（学费·住宿·生活费·保险）/ B 类部分（学费·保险）/ 31 所大学 / 各校截止不同",
    "eyebrow_en": "TYPE A FULL (TUITION, HOUSING, STIPEND, INSURANCE) / TYPE B PARTIAL (TUITION, INSURANCE) / 31 UNIVERSITIES / DEADLINES DIFFER BY SCHOOL",
    "h1_zh": "上海市政府奖学金 2027 年（外国留学生）",
    "h1_en": "Shanghai Municipal Government Scholarship for international students, 2027",
    "sub_zh": "上海市教育委员会设立 · 31 所在沪高校参与 · 由各校自行受理与评审",
    "sub_en": "Established by the Shanghai Municipal Education Commission · 31 Shanghai universities take part · each school files and reviews its own applicants",
    "desc_zh": "2027 年上海市政府奖学金（SGS）：A 类全额含学费、校内住宿、生活费（本科 2,500 元/月、硕士 3,000 元、博士 3,500 元）与综合医疗保险 800 元/年；B 类只免学费与保险。31 所上海高校分别受理，截止日各校不同，华东师范大学与上海体育大学均为 2026 年 12 月 1 日至 2027 年 4 月 30 日。",
    "desc_en": "Shanghai's 2027 municipal scholarship: Type A covers tuition, campus housing, a monthly stipend (2,500 RMB for bachelor's, 3,000 for master's, 3,500 for doctoral) and 800 RMB a year of medical insurance, while Type B covers tuition and insurance only. Thirty-one Shanghai universities each take and review their own applications with different deadlines; East China Normal University and Shanghai University of Sport both run 1 December 2026 to 30 April 2027.",
    "lead_zh": "上海读书最实用的一笔钱。**A 类全额**：学费 + 校内住宿 + 生活费 **本科月 2,500 / 硕士 3,000 / 博士 3,500 元** + 综合医疗保险 800 元/年；**B 类部分**：只免学费和保险。**不是市里统一收件**，而是 **31 所大学各自受理、各自截止**——同一年里最早关的（复旦 2026-12-10）和最晚的差了半年，选校就等于选截止日。",
    "lead_en": "The most useful money in Shanghai. **Type A is full**: tuition, campus housing, a monthly stipend of **2,500 RMB for bachelor's, 3,000 for master's and 3,500 for doctoral**, plus 800 RMB a year of medical insurance. **Type B is partial**, covering tuition and insurance only. It is **not filed with the city** but with **each of 31 universities on its own deadline**, and within one year the earliest (Fudan, 10 December 2026) and the latest differ by half a year — so choosing the school chooses the deadline.",
    "tags_zh": ["A 类全额 · B 类部分", "本科 2,500 / 硕士 3,000 / 博士 3,500", "各校截止不同"],
    "tags_en": ["Type A full, Type B partial", "2,500 / 3,000 / 3,500 RMB a month", "Deadlines differ by school"],
    "facts_zh": [
        ("资助内容 · A 类", "**全额**：学制内**学费** · **校内住宿**（经批准校外居住者按月发住宿补贴：本科·硕士 **700 元**、博士 **1,000 元**）· **生活费 本科 2,500 / 硕士 3,000 / 博士 3,500 元/月** · **综合医疗保险 800 元/人/年**"),
        ("资助内容 · B 类", "**部分**：学制内**学费** · **综合医疗保险 800 元/人/年** · B 类须按学校要求缴住宿费"),
        ("适用阶段", "**本科·硕士·博士·本科预科**（A、B 两类均适用）· 资助期限为录取通知书上确定的学习年限"),
        ("年龄", "本科 **25 周岁以下** · 硕士 **35 周岁以下** · 博士 **40 周岁以下** · 本科预科 **23 周岁以下**"),
        ("学历", "本科：高中毕业 · 硕士：学士学位 · 博士：硕士学位 · 预科：高中毕业 + 预科录取"),
        ("国籍", "持外国普通护照的非中国籍公民 · **本科申请者**适用教外函〔2020〕12 号：父母一方为中国公民或曾为大陆·港澳台居民者，须 **2023-04-30 前**取得外国国籍，且 **2023-04-30 ~ 2027-04-30** 在外国实际居住 **2 年以上**（一年满 9 个月按一年）"),
        ("语言", "按各校招生简章与授课语言要求 · 中文授课一般 **HSK 4 级以上**（华东师大文科·经济类 **HSK 5 级 210 或 6 级 180**，理工·艺体 **HSK 5 级 180**）· 英文授课一般 **IELTS 6.0 · TOEFL 80** 以上"),
        ("重叠限制", "**不得同时享受中国各级政府或录取院校设立的其他奖学金**（一次性奖励金除外）· 同一年被多校奖学金同时录取，只能选一处"),
        ("申请方式", "在**各校自己的国际学生申请系统**提交，另交本校的 SGS 申请表 · 有的学校（如华东师大）**择优推荐、不需学生另行申请**，有的需勾选或上传专用表 · 部分学校申请费：华东师大 **800 元**、上海体育大学 **500 元/80 美元**（均不退）"),
        ("2027 秋入学日程（已公开部分）", "**复旦** 2026-11-05 ~ **12-10（已截止，仅第一批）** · **华东政法** 2026-11-01 ~ 2027-04-30 · **华东师大** 2026-12-01 ~ **2027-04-30** · **同济** 2026-12 ~ 2027-03 · **上海中医药** 2027-01-01 ~ 06-30 · **上海体育大学** 2026-12-01 ~ **2027-04-30**"),
        ("专业限制（例）", "**华东师大本科**：联合培养项目·英文授课专业·国际汉语文化学院专业不可申请 · **华东师大研究生**：亚欧商学院国际商务（中法双学位）、经管学院 MBA·会计·图书情报·国际商务·金融·数字经济、国际教师教育中心教育管理（英文）不可申请 · **同济**：双学位联合项目与英文授课本科不可申请"),
        ("评审与发放", "学校初审 → 院系审核（必要时面试）→ 择优录取并上报 · 获奖者按学年**年度评审**决定下一年是否续发 · 学费直接抵扣、生活费按月发放、住宿由学校统一安排"),
        ("注意", "**不得变更专业、学习期限**；逾期不报到取消资格 · 入境后 **30 天内**把 X1 签证换成学习类居留许可"),
    ],
    "facts_en": [
        ("What Type A covers", "**Full**: tuition within the programme's length; **campus housing**, or a monthly subsidy of **700 RMB** for bachelor's and master's and **1,000** for doctoral students approved to live off campus; a **monthly stipend of 2,500 for bachelor's, 3,000 for master's and 3,500 for doctoral**; and **800 RMB a year** of comprehensive medical insurance"),
        ("What Type B covers", "**Partial**: tuition for the programme's length and the **800 RMB** insurance, with housing paid by the student as the school requires"),
        ("Levels", "**Bachelor's, master's, doctoral and undergraduate preparatory** study, both types, funded for the length stated in the admission letter"),
        ("Age", "**Under 25** for bachelor's, **under 35** for master's, **under 40** for doctoral and **under 23** for the preparatory year"),
        ("Education", "High-school graduation for bachelor's, a bachelor's for master's, a master's for doctoral and high-school plus pre-admission for the preparatory year"),
        ("Nationality", "A non-Chinese citizen with an ordinary foreign passport; bachelor's applicants follow Document 12 (2020), so those with a Chinese parent or a former mainland, Hong Kong, Macao or Taiwan background need foreign nationality **before 30 April 2023** and **two years of residence abroad between 30 April 2023 and 30 April 2027**, counting nine months as a year"),
        ("Language", "Set by each school and teaching language: Chinese-taught routes generally need **HSK 4 or above** (ECNU asks **HSK 5 at 210 or HSK 6 at 180** for humanities and economics and **HSK 5 at 180** for science, arts and sport), and English-taught routes generally **IELTS 6.0 or TOEFL 80**"),
        ("No stacking", "**No other Chinese government or university scholarship may be held at the same time**, one-off prizes aside, and an applicant admitted with awards at several schools may take only one"),
        ("How to apply", "Through **each university's own international student system** plus that school's SGS form. Some schools, ECNU among them, **nominate the strongest applicants without a separate application**, while others require the form to be ticked or uploaded. Application fees where charged: **ECNU 800 RMB**, **SUS 500 RMB or 80 USD**, both non-refundable"),
        ("2027 autumn schedule, published so far", "**Fudan** 5 November to **10 December 2026, first round only and now closed**; **ECUPL** 1 November 2026 to 30 April 2027; **ECNU** 1 December 2026 to **30 April 2027**; **Tongji** December 2026 to March 2027; **SHUTCM** 1 January to 30 June 2027; **SUS** 1 December 2026 to **30 April 2027**"),
        ("Excluded programmes, examples", "**ECNU bachelor's**: joint programmes, English-taught programmes and the School of International Chinese Language and Culture are excluded; **ECNU graduate**: the Sino-French international business double degree, the business school's MBA, accounting, library science, international business, finance and digital economy, and the English education-management programme are excluded; **Tongji**: double-degree and English-taught bachelor's programmes are excluded"),
        ("Review and payment", "A school review, then a faculty review with interviews where needed, then selection and reporting upward; awardees face an **annual review** deciding continuation. Tuition is offset directly, the stipend is paid monthly and housing is arranged by the school"),
        ("Note", "**The major and the length of study cannot be changed**, and a missed registration cancels the award; the X1 visa must be converted to a study residence permit **within 30 days** of arrival"),
    ],
    "secs_zh": [
        {"id": "types", "label": "A OR B", "h": "A 类与 B 类差多少", "body": [
            ("table", {"head": ["项目", "A 类（全额）", "B 类（部分）"], "rows": [
                ["学费", "免", "免"],
                ["住宿", "**校内免费**（校外月补 700/1,000 元）", "自付"],
                ["生活费", "**本科 2,500 · 硕士 3,000 · 博士 3,500 元/月**", "—"],
                ["综合医疗保险", "800 元/年", "800 元/年"],
            ]}),
            ("p", "A 类和 B 类的差别就是**住宿加生活费**。以上海的生活成本算，本科 A 类一年比 B 类多拿约 **3 万元**（生活费 2,500×12）再加上住宿减免。A 类名额少、竞争激烈，学校普遍建议**先按 B 类入学，成绩好再由学校推荐**。"),
            ("note", "同一所学校 A 类和 B 类**不能同时申请**；不同学校的窗口期不同，一所没拿到可以另投还有窗口的学校。"),
        ]},
        {"id": "calendar", "label": "CALENDAR", "h": "各校窗口差半年", "body": [
            ("table", {"head": ["学校", "2027 秋入学窗口", "状态（12-17 基准）"], "rows": [
                ["复旦大学", "2026-11-05 ~ 12-10（仅第一批）", "**已截止**"],
                ["华东政法大学", "2026-11-01 ~ 2027-04-30", "开放"],
                ["华东师范大学", "2026-12-01 ~ 2027-04-30", "开放"],
                ["同济大学", "2026-12 ~ 2027-03", "开放"],
                ["上海中医药大学", "2027-01-01 ~ 2027-06-30", "未开始"],
                ["上海体育大学", "2026-12-01 ~ 2027-04-30", "开放"],
            ]}),
            ("p", "规划顺序建议：**先定专业与学校**（因为奖学金随学校走），再按该校窗口倒推材料。复旦已经关了，想进复旦只能等下一学年或走自费；想赶 4 月 30 日这两所（华东师大、上海体育大学）的，现在正是递材料的时候。"),
            ("note", "参与院校共 31 所，含复旦·上海交大·同济·华东师大·华东理工·上海财经·东华·上海外国语·上海大学·华东政法·上海海事·上海师范·上海海洋·上海体育·上海戏剧·上海音乐·上海中医药·上海电力·上海理工·立信会计金融等。"),
        ]},
    ],
    "secs_en": [
        {"id": "types", "label": "A OR B", "h": "What separates A from B", "body": [
            ("table", {"head": ["Item", "Type A (full)", "Type B (partial)"], "rows": [
                ["Tuition", "Free", "Free"],
                ["Housing", "**Campus free** (700 or 1,000 RMB a month off campus)", "Paid by the student"],
                ["Stipend", "**2,500 bachelor's, 3,000 master's, 3,500 doctoral a month**", "—"],
                ["Medical insurance", "800 RMB a year", "800 RMB a year"],
            ]}),
            ("p", "The gap between A and B is **housing plus the stipend**. At Shanghai living costs, a bachelor's student on Type A receives about **30,000 RMB a year** more than on Type B (2,500 a month) before the housing waiver. Type A places are few and competitive, so schools commonly suggest **entering on Type B and being nominated later on performance**."),
            ("note", "A and B cannot be applied for at the same school at once, and windows differ between schools, so a rejection at one leaves the others open."),
        ]},
        {"id": "calendar", "label": "CALENDAR", "h": "Windows half a year apart", "body": [
            ("table", {"head": ["School", "2027 autumn window", "Status as of 17 December"], "rows": [
                ["Fudan", "5 November to 10 December 2026, first round only", "**Closed**"],
                ["ECUPL", "1 November 2026 to 30 April 2027", "Open"],
                ["ECNU", "1 December 2026 to 30 April 2027", "Open"],
                ["Tongji", "December 2026 to March 2027", "Open"],
                ["SHUTCM", "1 January to 30 June 2027", "Not yet open"],
                ["SUS", "1 December 2026 to 30 April 2027", "Open"],
            ]}),
            ("p", "The order to plan in: **settle the major and the school first**, since the award follows the school, then work the documents back from that window. Fudan has closed, leaving next year or self-funding, while the two April deadlines, ECNU and SUS, are open to filing now."),
            ("note", "Thirty-one universities take part, including Fudan, SJTU, Tongji, ECNU, ECUST, SUFE, Donghua, SISU, Shanghai University, ECUPL, SMU, SHNU, SHOU, SUS, STA, SHCM, SHUTCM, Shanghai University of Electric Power, USST and Lixin."),
        ]},
    ],
    "sources": [
        {"url": "https://lxs.ecnu.edu.cn/cn_scholarship_undergraduate_shanghai_government_scholarship/list.htm", "label_zh": "华东师范大学 上海市政府奖学金（本科）", "label_en": "ECNU Shanghai Municipal Government Scholarship (bachelor's)"},
        {"url": "https://lxs.ecnu.edu.cn/cn_scholarship_graduate_shanghai_government_scholarship/list.htm", "label_zh": "华东师范大学 上海市政府奖学金（研究生）", "label_en": "ECNU Shanghai Municipal Government Scholarship (graduate)"},
        {"url": "http://admission.sus.edu.cn/html/article_content/202612/2CC06CC76CCC40B9A213CB8C8BCDC8DC.shtml", "label_zh": "上海体育大学 2027 上海市外国留学生政府奖学金项目招生简章", "label_en": "SUS 2027 Shanghai Municipal Government Scholarship guide"},
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/18", "label_zh": "다음 카페 요강 글 (V6Iw/18)", "label_en": "Cafe post (V6Iw/18)", "kind": "cafe"},
    ],
},

# ────────────────────────────────────────────────────────────── 지린대 CSC 고수평
{
    "slug": "jlu-csc-2027",
    "cat": "scholarship",
    "order": 13,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/19",
    "checked": "2026. 12. 17",
    "title_zh": "吉林大学 2027/2028 中国政府奖学金 高水平研究生 — 硕士·博士全额，3 月 1 日截止",
    "title_en": "Jilin University, 2027/2028 CSC High Level Graduate — fully funded master's and doctoral, closing 1 March",
    "crumb_zh": "吉林大学 CSC 高水平（2027）",
    "crumb_en": "Jilin University (CSC High Level, 2027)",
    "eyebrow_zh": "硕士·博士全额 / 学费·保险·生活费·住宿补助 700·1,000 元 / 2027-03-01 / 1 月 1 日前优先审核",
    "eyebrow_en": "FULLY FUNDED MASTER'S AND DOCTORAL / TUITION, INSURANCE, STIPEND, HOUSING 700 OR 1,000 RMB / 1 MARCH 2027 / APPLY BEFORE 1 JANUARY FOR THE FIRST BATCH",
    "h1_zh": "吉林大学 2027/2028 学年 CSC 高水平研究生",
    "h1_en": "Jilin University: 2027/2028 CSC High Level Graduate programme",
    "sub_zh": "长春 · 1946 年建校 · 985·211·双一流 A 类 · 在校生 7 万余人 · 国际教育学院",
    "sub_en": "Changchun · founded 1946 · Project 985 and 211, Double First-Class A · more than 70,000 students · International Education College",
    "desc_zh": "吉林大学 2027/2028 学年中国政府奖学金高水平研究生项目：全日制硕士与博士，全额资助学费、综合医疗保险、生活费与住宿费补助（硕士 700 元/月、博士 1,000 元/月）。2027 年 3 月 1 日截止，2027 年 1 月 1 日前申请者优先进入第一批审核，报名费 600 元，2027 年 9 月入学。",
    "desc_en": "Jilin University's 2027/2028 CSC High Level Graduate programme funds full-time master's and doctoral students in full: tuition, comprehensive medical insurance, a living allowance and a housing subsidy of 700 RMB a month for master's and 1,000 for doctoral students. Applications close on 1 March 2027, those filed before 1 January 2027 go into the first review batch, the fee is 600 RMB and entry is in September 2027.",
    "lead_zh": "**全额**：学费 + 综合医疗保险 + 生活费 + 住宿补助（**硕士 700 元/月 · 博士 1,000 元/月**）。**2027 年 3 月 1 日截止**，但真正的差别在批次：**2027 年 1 月 1 日前提交的申请先进第一批集中审核**。流程是学校先审、再由国家留学基金委评审，中间有一步容易被忽略——**3 月 10 日前必须自己在 CSC 系统里再提交一次**。",
    "lead_en": "**Fully funded**: tuition, comprehensive medical insurance, a living allowance and a housing subsidy of **700 RMB a month for master's and 1,000 for doctoral** students. The deadline is **1 March 2027**, though the real difference is the batch: **anything filed before 1 January 2027 goes into the first review**. The university reviews first and the CSC decides afterwards, with one step easily missed — **the applicant must file again in the CSC system by 10 March**.",
    "tags_zh": ["截至 2027. 03. 01", "硕士·博士全额", "1 月 1 日前优先审核"],
    "tags_en": ["Closes 1 March 2027", "Master's and doctoral, fully funded", "Before 1 January for priority"],
    "facts_zh": [
        ("招生类别", "**全日制在校研究生（硕士·博士）** · 中英文授课专业目录见简章附件"),
        ("学制", "硕士 **2 年或 3 年**，最长 **3 年或 4 年** · 博士 **4 年**，最长 **6 年**"),
        ("资格", "非中国籍、身心健康 · 硕士：**学士学位·成绩优秀·35 周岁以下** · 博士：**硕士学位·成绩优秀·40 周岁以下** · 须同时符合所申请专业的学术与语言要求"),
        ("语言", "**中文为专业教学语言者须 HSK 四级**（简章未列分数）· 英文授课按专业要求"),
        ("资助内容", "**学费** · **综合医疗保险** · **生活费** · **住宿费补助：硕士 700 元/人/月 · 博士 1,000 元/人/月**"),
        ("截止", "**2027 年 3 月 1 日** · **2027 年 1 月 1 日前提交者优先进入第一批集中审核**"),
        ("报名费", "**600 元** · 入学 **2027 年 9 月**"),
        ("申请材料", "护照首页 · **公证的最高学历证明** · 学习成绩单 · 语言能力证明 · **来华学习计划** · **推荐信** · **外国人体格检查表** · **无犯罪记录证明** · 研究成果"),
        ("流程", "① **apply.jlu.edu.cn** 提交 → ② **2027-03-02** 国际教育学院初审（学历·语言·身份·健康）→ ③ **03-07 前** 教学培养单位复审，择优远程面试或笔试 → ④ **03-10 前** 通知预录取并**在 CSC 系统提交申请** → ⑤ **03-15** 学校向国家留学基金委报送推荐名单 → ⑥ 基金委专家评审 → ⑦ 通知结果"),
        ("未获录取", "奖学金未录取但愿意自费者，**优先录取**"),
        ("宿舍参考", "友谊会馆 **30~60 元/日·床** · 大学城留学生公寓 **25~50 元/日·床** · 和谐家园 **1,200 元/月·套**"),
        ("限制", "**不得同时享受中国各级政府与录取院校设立的其他奖学金**（一次性奖励金除外），违反者取消资格并退还 · **已向其他高校申报 CSC 者请勿重复申请吉林大学** · 录取后**不得变更专业·学习期限·授课语言** · 入学后须参加**年度评审**"),
        ("注意", "未按期报到者奖学金资格不保留 · 未按时取得毕业/结业证书或体检不合格者取消资格"),
    ],
    "facts_en": [
        ("Level", "**Full-time master's and doctoral students**, with the Chinese and English programme catalogues in the guide's appendix"),
        ("Length", "Master's **two or three years**, up to **three or four**; doctoral **four years**, up to **six**"),
        ("Eligibility", "A non-Chinese national in good health: a **bachelor's with strong grades and under 35** for master's, a **master's with strong grades and under 40** for doctoral, meeting the programme's academic and language requirements"),
        ("Language", "**HSK level 4 for Chinese-taught programmes**, with no score stated, and the programme's own requirement for English-taught routes"),
        ("Funding", "**Tuition**, **comprehensive medical insurance**, a **living allowance** and a **housing subsidy of 700 RMB a month for master's and 1,000 for doctoral** students"),
        ("Deadline", "**1 March 2027**, with applications filed **before 1 January 2027** reviewed in the first batch"),
        ("Fee and entry", "**600 RMB**, entering in **September 2027**"),
        ("Documents", "Passport page; a **notarised highest diploma**; transcripts; language proof; a **study plan for China**; **recommendation letters**; the **foreigner physical examination form**; a **non-criminal record**; and research output"),
        ("Process", "File at apply.jlu.edu.cn; the International Education College screens qualifications on **2 March**, the teaching schools review and interview or test the strongest by **7 March**, pre-admission is notified with the **CSC system filing by 10 March**, the university reports its nominations on **15 March**, and the CSC's expert panel decides"),
        ("If not awarded", "Applicants who miss the scholarship but still want to study **self-funded are given priority**"),
        ("Housing reference", "Youyi Hall **30 to 60 RMB a day a bed**, the University City international apartments **25 to 50**, and Hexie Jiayuan **1,200 RMB a month a unit**"),
        ("Restrictions", "**No other Chinese government or university scholarship may be held** (one-off prizes aside), with the award withdrawn and repaid if broken; **anyone who has filed a CSC application at another university must not duplicate it at Jilin**; **the major, length and teaching language cannot be changed** after admission, and an **annual review** applies"),
        ("Note", "A missed registration forfeits the award, as does failing to graduate on time or failing the medical check"),
    ],
    "secs_zh": [
        {"id": "timeline", "label": "TIMELINE", "h": "三月上旬决定成败", "body": [
            ("table", {"head": ["时间", "事项"], "rows": [
                ["**2027. 01. 01 前**", "提交者进入**第一批集中审核**"],
                ["**2027. 03. 01**", "学校报名系统**截止**"],
                ["2027. 03. 02", "国际教育学院初审（学历·语言·身份·健康）"],
                ["2027. 03. 07 前", "院系复审、远程面试或笔试"],
                ["**2027. 03. 10 前**", "通知预录取 · **本人到 CSC 系统提交申请**"],
                ["2027. 03. 15", "学校向留基委报送推荐名单"],
                ["之后", "留基委专家评审 → 通知结果"],
            ]}),
            ("p", "**3 月 10 日这一步最容易漏**：学校预录取不是结束，学生还要自己在 CSC 系统里交一次申请。前面都过了、这一步没做，等于放弃。"),
            ("note", "奖学金的评审主体是学校 + 国家留学基金委，学校只能推荐，不能保证结果；没拿到奖学金仍想读的，学校给自费优先录取。"),
        ]},
        {"id": "money", "label": "MONEY", "h": "全额里有什么、没有什么", "body": [
            ("list", [
                "**有**：学费、综合医疗保险、生活费、住宿补助（硕士 700、博士 1,000 元/月）。",
                "**没有明确金额**：简章只写「生活费」，具体月度数额按 CSC 当年标准执行——做预算时按 CSC 硕士 3,000、博士 3,500 元/月估算，并向学校确认。",
                "**要自己出**：600 元报名费、签证与体检、机票、教材与日常开销。",
            ]),
            ("p", "宿舍按日计价：友谊会馆 30~60 元/日、大学城 25~50 元/日；住和谐家园是 1,200 元/月一套。住宿补助 700/1,000 元/月与校内房价大致相当，住便宜房型还能剩一点。"),
            ("note", "同时申请了其他高校的 CSC 项目会失去资格；奖学金生入学后每年 3~5 月做年度评审，不合格会中止或取消。"),
        ]},
    ],
    "secs_en": [
        {"id": "timeline", "label": "TIMELINE", "h": "Early March decides it", "body": [
            ("table", {"head": ["When", "What"], "rows": [
                ["**Before 1 January 2027**", "Filings enter the **first review batch**"],
                ["**1 March 2027**", "The university system **closes**"],
                ["2 March", "College screening of qualifications, language, identity and health"],
                ["By 7 March", "School review with a remote interview or test"],
                ["**By 10 March**", "Pre-admission notified and the **applicant files in the CSC system**"],
                ["15 March", "The university reports its nominations to the CSC"],
                ["After", "CSC expert review and the final result"],
            ]}),
            ("p", "**The 10 March step is the one missed**: a university pre-admission is not the end, and the applicant must file again in the CSC system. Everything else done and this left out counts as withdrawal."),
            ("note", "The CSC and the university decide together, and the university can only nominate; anyone who misses the award but still wants to study gets priority as a self-funded student."),
        ]},
        {"id": "money", "label": "MONEY", "h": "What the full award includes, and what it does not", "body": [
            ("list", [
                "**Included**: tuition, comprehensive medical insurance, a living allowance and the housing subsidy of 700 RMB a month for master's and 1,000 for doctoral students.",
                "**Not stated**: the guide names the living allowance without an amount, which follows the CSC standard for the year; budget on the CSC's 3,000 for master's and 3,500 for doctoral and confirm with the school.",
                "**On the student**: the 600 RMB fee, visa and medical check, flights, books and daily costs.",
            ]),
            ("p", "Rooms are priced by the day, 30 to 60 RMB at Youyi Hall and 25 to 50 at University City, or 1,200 a month for a unit at Hexie Jiayuan. The 700 or 1,000 subsidy roughly matches campus prices, leaving a little over on cheaper rooms."),
            ("note", "A CSC application filed at another university disqualifies the candidate, and awardees face an annual review each March to May that can suspend or end the scholarship."),
        ]},
    ],
    "sources": [
        {"url": "https://cie.jlu.edu.cn/info/1060/3833.htm", "label_zh": "2027/2028 学年吉林大学中国政府奖学金「高水平研究生」项目招生简章", "label_en": "Jilin University 2027/2028 CSC High Level Graduate guide"},
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/19", "label_zh": "다음 카페 요강 글 (V6Iw/19)", "label_en": "Cafe post (V6Iw/19)", "kind": "cafe"},
    ],
},

# ────────────────────────────────────────────────────────────── 인민대 CPC 영어석사
{
    "slug": "ruc-cpc-2027",
    "cat": "grad",
    "order": 54,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul2/853",
    "checked": "2026. 12. 17",
    "title_zh": "中国人民大学 2027 中国哲学与文化（CPC）英文硕士 — 2 年、年 4 万元、1 月 15 日与 4 月 30 日两批",
    "title_en": "Renmin University of China, 2027 MA in Chinese Philosophy and Culture (CPC) — two years, 40,000 RMB a year, rounds on 15 January and 30 April",
    "crumb_zh": "中国人民大学 CPC 英文硕士（2027）",
    "crumb_en": "Renmin University (CPC English MA, 2027)",
    "eyebrow_zh": "全英文授课 / 2 年 / 年 40,000 元 / 不要 HSK / 1 轮 2027-01-15 · 2 轮 04-30",
    "eyebrow_en": "ENTIRELY IN ENGLISH / TWO YEARS / 40,000 RMB A YEAR / NO HSK / ROUND ONE 15 JANUARY, ROUND TWO 30 APRIL",
    "h1_zh": "中国人民大学 2027 中国哲学与文化（CPC）英文硕士",
    "h1_en": "Renmin University of China: 2027 MA in Chinese Philosophy and Culture (CPC)",
    "sub_zh": "北京中关村大街 59 号 · 哲学院 · 985·211·双一流 · 全英文授课，只有中文课用中文",
    "sub_en": "59 Zhongguancun Street, Beijing · School of Philosophy · Project 985 and 211, Double First-Class · taught entirely in English except the Chinese language class",
    "desc_zh": "中国人民大学哲学院 2027 年中国哲学与文化（CPC）英文硕士：2 年 4 学期，全英文授课，学费 40,000 元/年，授哲学硕士学位。第一批 2026 年 11 月 5 日至 2027 年 1 月 15 日 17 时，第二批 2 月 15 日至 4 月 30 日 17 时，报名费 800 元。不要求 HSK，英语需 IELTS 6.0 或 TOEFL 90。CSC 高水平只能在第一批申请。",
    "desc_en": "Renmin's School of Philosophy offers a two-year, four-semester MA in Chinese Philosophy and Culture taught entirely in English at 40,000 RMB a year, awarding a Master of Philosophy. Round one runs from 5 November 2026 to 17:00 on 15 January 2027 and round two from 15 February to 17:00 on 30 April, with an 800 RMB fee. No HSK is required, English needs IELTS 6.0 or TOEFL 90, and CSC High Level applicants may use round one only.",
    "lead_zh": "中国哲学、宗教、文化读**全英文**，**不要 HSK**——这是它最大的卖点。**2 年 4 学期**，学费 **40,000 元/年**，比同校其他英文项目（60,000~89,000 元）低。**两批**：第一批 **2027-01-15 17:00**、第二批 **04-30 17:00**；**CSC 高水平只能在第一批**。第一批资格审核 1 月 31 日、第二批 5 月 15 日，结果 3~7 月出。",
    "lead_en": "Chinese philosophy, religion and culture read **entirely in English**, with **no HSK** — the programme's main draw. It runs **two years over four semesters** at **40,000 RMB a year**, cheaper than Renmin's other English programmes at 60,000 to 89,000. There are **two rounds**, closing at **17:00 on 15 January** and **17:00 on 30 April 2027**, with **CSC High Level confined to the first**. Qualification reviews fall on 31 January and 15 May, with results from March to July.",
    "tags_zh": ["1 轮 2027. 01. 15 · 2 轮 04. 30", "年 40,000 元 · 不要 HSK", "CSC 高水平限第 1 批"],
    "tags_en": ["Round one 15 Jan, round two 30 Apr", "40,000 RMB a year, no HSK", "CSC High Level, round one only"],
    "facts_zh": [
        ("学制与学位", "**2 年（4 学期）** · 修满学分并通过论文答辩授**哲学硕士**（中国教育部认可）"),
        ("授课语言", "**全英文**（仅中文课用中文）· 提供**6 个月~1 年基础汉语培训**"),
        ("学费", "**40,000 元/年** · 报名费 **800 元（不退）**"),
        ("申请批次", "**第一批 2026-11-05 00:00 ~ 2027-01-15 17:00**（资格审核 01-31 17:00）· **第二批 2027-02-15 00:00 ~ 04-30 17:00**（资格审核 05-15 17:00）· 均为北京时间"),
        ("结果", "材料审核与面试后，**2027 年 3 月 ~ 7 月**出结果"),
        ("资格", "非中国籍、持外国普通护照 · 身心健康、无犯罪记录 · 中国教育部认可的大学**学士学位以上** · 对华友好"),
        ("英语", "**下列之一**：IELTS Academic **6.0 以上** / TOEFL iBT **90 以上**（2026-01-21 前考）或 **4.5 以上**（之后考） / 剑桥 C1 Advanced **180 以上** · **英语母语或学位课程以英语完成者免交**"),
        ("中文", "**不要求 HSK**"),
        ("CSCA", "**不需要**"),
        ("申请材料", "护照（**2028-03-31 以后有效**）· 最高学位证明（**CSCSE 认证或海牙认证**；中国内地本科毕业交学信网认证报告；应届生交 2027-09-01 前的预毕业证明）· 完整成绩单（非百分制须附评分说明）· 英语成绩 · **英文个人陈述**（学习/工作经历·研究成果·研究计划·职业规划）· **推荐信 2 封**（教授·副教授或同级，须签名·职务·单位·邮箱）· **担保书**（本校模板，担保人须 18 岁以上·有稳定收入·不能是本人）· 担保人**在职收入证明或 3 万元人民币以上存款证明** · **无犯罪记录证明** · **外国人体格检查表**（6 个月内，缺项·无照片·无医师签章无效）· 国籍证明材料 · 论文·获奖等其他成果（如有）"),
        ("课程", "公共课：当代中国政治·中国哲学导论·习近平谈治国理政·经济·生态文明·外交·法治思想专题·中国式现代化·传统文化与现代化 · 专业课：中国国情理解实践·学术规范与论文写作·中国哲学与世界·中国宗教概论·中国学导览·宗教社会学·海外汉学·比较哲学·儒学研究·中国传统与全球化·道学研究 · 选修：道家·儒家·佛家经典·中国美学与艺术·中国典籍翻译·中国政治哲学·宗教与社会·宗教与政治·中国伦理学·现当代中国马克思主义哲学"),
        ("培养流程", "1·2 学期修课 → 2 学期末提交导师志愿 → 3 学期确定论文选题并提交**论文计划书**（通过才能进入写作）→ 4 学期完成论文与答辩（未通过可申请延期）"),
        ("奖学金", "**CSC 国别（A 类）**经本国使领馆 · **CSC 高水平（B 类）与丝绸之路**经学校与留基委，**B 类仅第一批**（人大机构代码 **10002**）· 国际儒学联合会奖学金 · 北京市政府奖学金"),
        ("其他", "在校须买医疗保险 · 宿舍有限、在线预约 · 校外居住须 24 小时内到派出所登记 · X1 签证入境 30 天内换居留许可"),
        ("学院", "哲学院有**专任教师 80 人**、研究生约 **400 人**、本科生 **300 人**"),
    ],
    "facts_en": [
        ("Length and degree", "**Two years, four semesters**, awarding a **Master of Philosophy** recognised by China's Ministry of Education on completion of credits and the thesis defence"),
        ("Teaching language", "**Entirely in English** except the Chinese class, with **six months to a year of basic Chinese training** provided"),
        ("Fees", "**40,000 RMB a year** and an **800 RMB non-refundable** application fee"),
        ("Rounds", "**Round one 5 November 2026 at 00:00 to 15 January 2027 at 17:00**, with a qualification review on 31 January, and **round two 15 February to 30 April at 17:00**, reviewed on 15 May, all Beijing time"),
        ("Results", "After the document review and interview, **between March and July 2027**"),
        ("Eligibility", "A non-Chinese citizen with an ordinary foreign passport, in good health with no criminal record, holding a **bachelor's degree or higher** from a recognised university and friendly to China"),
        ("English", "Any one of **IELTS Academic 6.0 or above**, **TOEFL iBT 90 or above** before 21 January 2026 or **4.5 or above** after, or **Cambridge C1 Advanced at 180**; native speakers and graduates of English-medium degrees are exempt"),
        ("Chinese", "**No HSK required**"),
        ("CSCA", "**Not required**"),
        ("Documents", "A passport **valid beyond 31 March 2028**; the highest degree with **CSCSE or Apostille certification**, a CHSI report for mainland bachelor's degrees, or a pre-graduation certificate dated before 1 September 2027; complete transcripts with a grading explanation if not out of 100; an English score; an **English personal statement** covering study or work, research, plans and career; **two signed recommendation letters** from professors or associate professors with position, department and email; a **statement of guarantee** on the university's form from a guarantor over 18 with stable income who is not the applicant; the guarantor's **employment and income proof or a deposit certificate of 30,000 RMB or more**; a **non-criminal record**; the **foreigner physical examination form** within six months, void if incomplete, unsigned or without a photograph; nationality documents; and papers or awards if any"),
        ("Courses", "Public courses in contemporary Chinese politics, introduction to Chinese philosophy, Xi Jinping's governance writings, special studies on the economy, ecological civilisation, diplomacy and the rule of law, the Chinese path to modernisation and traditional culture; specialist courses in understanding China's conditions, academic standards, Chinese philosophy and the world, Chinese religions, Chinese studies, sociology of religion, overseas sinology, comparative philosophy, Confucianism, globalisation and Daoism; and electives across the Daoist, Confucian and Buddhist classics, aesthetics, translation, political philosophy, religion and society, ethics and contemporary Marxist philosophy"),
        ("Progression", "Coursework in semesters one and two, a supervisor preference at the end of the second, a thesis proposal in the third that must pass before writing, and the thesis and defence in the fourth, with an extension possible if the defence fails"),
        ("Scholarships", "The **CSC country programme (Type A)** through the local embassy; **CSC High Level (Type B) and the Silk Road programme** through the university and the CSC, with **Type B in round one only** and RUC's agency code **10002**; the International Confucian Association award; and the Beijing Municipal Scholarship"),
        ("Other", "Medical insurance is compulsory, dormitory rooms are limited and booked online, off-campus residents register with the police within 24 hours, and the X1 visa becomes a residence permit within 30 days"),
        ("The school", "The School of Philosophy has **80 full-time faculty**, about **400 graduate** and **300 undergraduate** students"),
    ],
    "secs_zh": [
        {"id": "rounds", "label": "ROUNDS", "h": "两批与奖学金的关系", "body": [
            ("table", {"head": ["批次", "在线申请", "资格审核", "CSC 高水平"], "rows": [
                ["**第一批**", "2026-11-05 ~ **2027-01-15 17:00**", "2027-01-31 17:00", "**可以**"],
                ["**第二批**", "2027-02-15 ~ **04-30 17:00**", "2027-05-15 17:00", "**不可以**"],
            ]}),
            ("p", "想拿 CSC 高水平奖学金的人只有第一批，等于**一月中旬就要交齐材料**。只想自费读、或等别的奖学金的，可以走第二批，多三个月准备英语成绩和认证。"),
            ("note", "两批是同一个项目，不是两个班；第一批没录取不会自动进第二批，要重新提交。"),
        ]},
        {"id": "fit", "label": "FIT", "h": "适合谁、要先解决什么", "body": [
            ("list", [
                "**适合**：英语好、中文弱，但想学中国哲学·宗教·文化的本科毕业生；想读博或做与中国相关工作的。",
                "**要先解决**：学位认证（CSCSE 或海牙）——这一项最花时间，海外学位要提前办。",
                "**容易卡住**：担保书不能自己担保自己，且要附担保人收入证明或 3 万元存款；体检查表缺项或没签章直接无效。",
            ]),
            ("p", "学费 40,000 元是人大英文硕士里最低的一档，比同校其他英文项目便宜 2 万到 4.9 万，这也是它申请人数多的原因之一。"),
            ("note", "课程表里有一半是中国国情与政治类必修课，报之前要清楚这是哲学与汉学训练，不是纯西方哲学项目。"),
        ]},
    ],
    "secs_en": [
        {"id": "rounds", "label": "ROUNDS", "h": "Two rounds and the scholarship", "body": [
            ("table", {"head": ["Round", "Online application", "Qualification review", "CSC High Level"], "rows": [
                ["**One**", "5 Nov 2026 to **15 Jan 2027, 17:00**", "31 January 2027", "**Allowed**"],
                ["**Two**", "15 Feb to **30 April 2027, 17:00**", "15 May 2027", "**Not allowed**"],
            ]}),
            ("p", "Anyone wanting the CSC High Level award has only round one, which means a **complete file by mid-January**. Self-funded applicants, or those waiting on another award, can use round two and take three more months for the English score and certifications."),
            ("note", "The two rounds are one programme rather than two classes, and a rejection in round one does not carry into round two: the file is submitted again."),
        ]},
        {"id": "fit", "label": "FIT", "h": "Who it suits, and what to settle first", "body": [
            ("list", [
                "**It suits** graduates with strong English and weak Chinese who want Chinese philosophy, religion and culture, whether for a doctorate or for China-related work.",
                "**Settle first**: degree certification through CSCSE or an Apostille, the slowest item, especially for an overseas degree.",
                "**Where files fail**: the guarantor cannot be the applicant and must attach income proof or a 30,000 RMB deposit, and a physical examination form missing an item or a signature is void.",
            ]),
            ("p", "At 40,000 RMB a year this is the cheapest of Renmin's English master's, 20,000 to 49,000 below the others, which explains part of the volume of applicants."),
            ("note", "Half the curriculum is compulsory Chinese politics and national-conditions coursework, so read this as philosophy with sinology rather than a Western philosophy programme."),
        ]},
    ],
    "sources": [
        {"url": "https://phi.ruc.edu.cn/gjjl/qywss/qywssxmzs/88229e50c763452b8d288b4185ae5244.htm", "label_zh": "Application for 2027 MA in Chinese Philosophy and Culture (CPC)", "label_en": "Application for 2027 MA in Chinese Philosophy and Culture (CPC)"},
        {"url": "https://cafe.daum.net/nihaoabroad/Oul2/853", "label_zh": "다음 카페 요강 글 (Oul2/853)", "label_en": "Cafe post (Oul2/853)", "kind": "cafe"},
    ],
},

# ────────────────────────────────────────────────────────────── 화동사대 2부속중 국제부 (6학년)
{
    "slug": "ecnu2-intl-2027",
    "cat": "course",
    "order": 31,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul4/250",
    "checked": "2026. 12. 17",
    "title_zh": "华东师大二附中国际部 2027 年 9 月六年级入学 — 12 月 18 日截止，12 月 26 日考试",
    "title_en": "The International Division of No. 2 High School of ECNU, Grade 6 entry in September 2027 — closes 18 December, tests on 26 December",
    "crumb_zh": "华东师大二附中国际部（2027 六年级）",
    "crumb_en": "ECNU No. 2 High School International Division (Grade 6, 2027)",
    "eyebrow_zh": "上海浦东张江 / 1999 年设立的公立国际部 / 2027. 09 六年级 / **原书 2026-12-18 截止** / 12-26 笔试",
    "eyebrow_en": "ZHANGJIANG, PUDONG / A PUBLIC INTERNATIONAL DIVISION SINCE 1999 / GRADE 6 FOR SEPTEMBER 2027 / **CLOSES 18 DECEMBER 2026** / TESTS ON 26 DECEMBER",
    "h1_zh": "华东师大二附中国际部 2027 年 9 月六年级入学",
    "h1_en": "ECNU No. 2 High School International Division: Grade 6 entry, September 2027",
    "sub_zh": "上海浦东晨晖路 555 号 · 6~8 年级在云台路 312 号 · 1999 年经上海市教委批准设立",
    "sub_en": "555 Chenhui Road, Pudong, Shanghai · grades 6 to 8 at 312 Yuntai Road · approved by the Shanghai Education Commission in 1999",
    "desc_zh": "华东师范大学第二附属中学国际部 2027 年 9 月六年级新生入学：外籍、港澳台居民与持海外永居证明者，提交申请表、监护人保证书、护照与近两年成绩单至 guojibu@hsefz.cn，2026 年 12 月 18 日截止，12 月 26 日举行说明会与语文、数学、英语笔试。7~11 年级不是新生入口，而是 2 月与 9 月的插班。",
    "desc_en": "The International Division of No. 2 High School of ECNU takes Grade 6 entrants for September 2027 from foreign passport holders, Hong Kong, Macao and Taiwan residents and overseas permanent residents, filing an application form, guardian guarantee, passport and two years of transcripts to guojibu@hsefz.cn by 18 December 2026, with a briefing and written tests in Chinese, mathematics and English on 26 December. Grades 7 to 11 are not entry points but transfer intakes in February and September.",
    "lead_zh": "**2027 年 9 月的入口只有六年级（和十年级）**。六年级这一轮：**2026 年 12 月 18 日报名截止**、**12 月 26 日说明会 + 语文·数学·英语笔试**，地点在浦东**云台路 312 号**。材料只要四样先发邮件：申请表、监护人保证书、护照扫描件、近两年成绩单（成长记录册的语数英与班主任评语）。**7~11 年级不是新生入口**，是每年 **2 月与 9 月**的插班。",
    "lead_en": "**The only September 2027 entry points are Grade 6 and Grade 10.** This Grade 6 round closes on **18 December 2026** and holds its briefing and **written tests in Chinese, mathematics and English on 26 December** at **312 Yuntai Road** in Pudong. Four things go by email first: the application form, the guardian guarantee, the passport scan and two years of transcripts, meaning the growth record's marks in the three subjects plus the homeroom teacher's comments. **Grades 7 to 11 are not entry points** but transfer intakes each **February and September**.",
    "tags_zh": ["**报名 2026. 12. 18 截止**", "12. 26 笔试（语·数·英）", "7~11 年级为插班"],
    "tags_en": ["**Closes 18 December 2026**", "Tests on 26 December", "Grades 7-11 by transfer only"],
    "facts_zh": [
        ("招生对象（2027-09）", "**六年级新生** · 另设**十年级**入口 · **7~11 年级为插班**（2027 年 2 月与 9 月）"),
        ("身份", "**外国护照持有者** · **香港·澳门·台湾居民**（持港澳居民来往内地通行证或台湾居民来往大陆通行证）· **持海外永久居留证明者**须与招生老师逐案确认"),
        ("报名截止", "**2026 年 12 月 18 日**"),
        ("考试日", "**2026 年 12 月 26 日** · 学生参加综合测试（**语文·数学·英语**笔试）· 家长参加说明会（时间以邮件邀请为准）"),
        ("地点", "上海市浦东新区**云台路 312 号**（6~8 年级校区）· 9~12 年级在晨晖路 555 号"),
        ("申请材料（先发邮件）", "**入学申请表** · **监护人保证书**（学校网站 hseid.com 下载）· **学生护照扫描件** · **近两年成绩单**（成长记录册的语文·数学·英语成绩与班主任评语）→ 发至 **guojibu@hsefz.cn** · 收到回复邮件后按指引补交其余材料"),
        ("费用（学校未在 2027 公告中列明）", "校外公开资料与카페 안내 기준：**学费 76,000 元/年（38,000 元/学期）** · 住宿或校车（择一）5,000 元/学期 · 教材杂费 1,000 元/学期 · 校服 1,500 元（入学一次）· **以学校当年收费通知为准**"),
        ("学校", "1999 年经上海市教委批准设立的**公立国际部**，与二附中本部同校区 · 6~12 年级 · 联合国教科文组织（UNESCO）成员单位 · HSK 考试基地·AP 学校·ACT 考场"),
        ("课程方向", "初中 6~9 年级中西融合双语 · 高中分**出国方向**（学校特色课程 + AP）与**港澳台侨方向**（2004 年开设，对接联考）"),
    ],
    "facts_en": [
        ("Entry points for September 2027", "**Grade 6 newcomers**, with **Grade 10** as the other entry; **grades 7 to 11 are transfers** in February and September 2027"),
        ("Who may apply", "**Foreign passport holders**, **Hong Kong, Macao and Taiwan residents** with the relevant travel permits, and **overseas permanent residents**, the last to be confirmed case by case with the admissions teacher"),
        ("Deadline", "**18 December 2026**"),
        ("Test day", "**26 December 2026**, with students sitting a comprehensive test in **Chinese, mathematics and English** and parents attending the briefing at a time given by email invitation"),
        ("Venue", "**312 Yuntai Road**, Pudong, the campus for grades 6 to 8; grades 9 to 12 sit at 555 Chenhui Road"),
        ("Documents, by email first", "The **application form**, the **guardian guarantee** downloaded from hseid.com, the **student's passport scan** and **two years of transcripts** showing Chinese, mathematics and English marks plus the homeroom teacher's comments, sent to **guojibu@hsefz.cn**, with the rest filed as instructed after the reply"),
        ("Fees, not listed in the 2027 notice", "Per external and community sources: **76,000 RMB a year, or 38,000 a semester**, boarding or the school bus at 5,000 a semester for one of them, 1,000 a semester for books and incidentals and 1,500 once for uniforms; **the school's own fee notice for the year governs**"),
        ("The school", "A **public international division** approved by the Shanghai Education Commission in 1999 on the same campus as the main school, running grades 6 to 12, a UNESCO member unit and an HSK centre, AP school and ACT test centre"),
        ("Curricula", "A bilingual Chinese-Western programme in grades 6 to 9, and at senior level an **overseas direction** combining the school's own courses with AP and a **Hong Kong, Macao, Taiwan and overseas Chinese direction** opened in 2004 for the joint entrance exam"),
    ],
    "secs_zh": [
        {"id": "why", "label": "CHECK", "h": "社区文章与学校公告不一致之处", "body": [
            ("p", "社区文章写的是 **6~11 年级** 招生、6 年级考试在 **2027 年 3 月**、7~11 年级在 **2027 年 6 月**，报名在考试前一周截止。但学校 2026 年 12 月 7 日发布的 2027 年 9 月入学公告只面向 **六年级新生**，**12 月 18 日截止报名、12 月 26 日考试**。"),
            ("p", "外部学校资料把 2027 年 9 月新生写作 **6 年级与 10 年级**，7~11 年级则是 **2 月与 9 月插班**。也就是说，社区文章里的 3 月、6 月考试时间没有学校公告可以印证。"),
            ("note", "因此本页只写学校公布的 **2027 年 9 月六年级入学**。7~11 年级入学需直接向学校确认（guojibu@hsefz.cn，021-50804157）。"),
        ]},
        {"id": "docs", "label": "DOCUMENTS", "h": "네 가지로 시작하는 지원", "body": [
            ("ol", [
                "hseid.com 에서 **입학신청서**와 **후견인 보증서**를 내려받아 작성합니다.",
                "학생 **여권 스캔본**과 **최근 2년 성적표**(성장기록부 어·수·영 + 담임평가)를 준비합니다.",
                "네 가지를 **guojibu@hsefz.cn** 로 보냅니다.",
                "회신 메일을 받으면 안내에 따라 나머지 서류를 제출하고, 심사가 끝나면 **12 月 26 日** 초청 메일을 받습니다.",
            ]),
            ("p", "카페 글에는 상하이 재직·거주 증명, 사업자등록증, 출생증명, 입국 스탬프 등 **11 가지**가 적혀 있으나, 학교가 공개한 2027 공고에는 그 목록이 없습니다. **추가 서류는 회신 후 안내**되므로, 부모의 상하이 근무·거주 요건은 지원 전에 학교에 직접 확인하는 편이 안전합니다."),
            ("note", "6 年级 캠퍼스는 云台路 312 号, 9~12 年级은 晨晖路 555 号입니다. 시험 장소를 헷갈리지 마세요."),
        ]},
    ],
    "secs_en": [
        {"id": "why", "label": "CHECK", "h": "Where the community post and the school differ", "body": [
            ("p", "The community post describes **grades 6 to 11** recruitment with a Grade 6 test in **March 2027** and grades 7 to 11 in **June 2027**, filing one week before the test. The school's notice of 7 December 2026 for September 2027 covers **Grade 6 newcomers only**, closing on **18 December** and testing on **26 December**."),
            ("p", "External school directories in turn describe September 2027 entry as **Grades 6 and 10**, with grades 7 to 11 admitted as **transfers in February and September**. The **March and June dates in the community post are not confirmed by any school notice**."),
            ("note", "This page therefore states only what the school published for **Grade 6 entry in 2027**. Entry to grades 7 to 11 must be checked with the school at guojibu@hsefz.cn or 021-50804157."),
        ]},
        {"id": "docs", "label": "DOCUMENTS", "h": "Four items to open an application", "body": [
            ("ol", [
                "Download the **application form** and **guardian guarantee** from hseid.com and complete them.",
                "Prepare the **passport scan** and **two years of transcripts**, meaning the growth record's marks in Chinese, mathematics and English with the homeroom teacher's comments.",
                "Email all four to **guojibu@hsefz.cn**.",
                "Follow the reply for the remaining documents; once the review closes, the invitation to **26 December** arrives by email.",
            ]),
            ("p", "The community post lists eleven items including a parent's Shanghai employment and residence proof, a business licence, a birth certificate and the entry stamp, but the school's 2027 notice carries no such list. **Further documents are requested after the reply**, so the parent employment and residence requirement is best confirmed with the school before applying."),
            ("note", "The Grade 6 campus is at 312 Yuntai Road while grades 9 to 12 sit at 555 Chenhui Road, so check the test venue."),
        ]},
    ],
    "sources": [
        {"url": "http://www.hsefz.cn/2026/12/id-enrollment-zj20261207/", "label_zh": "Junior High School Admissions Information Session on Dec.26（2027 年 9 月六年级）", "label_en": "Grade 6 admissions session on 26 December (September 2027 entry)"},
        {"url": "http://www.hseid.com/recruit.htm", "label_zh": "华东师大二附中国际部 招生", "label_en": "ECNU No. 2 High School International Division, admissions"},
        {"url": "https://cafe.daum.net/nihaoabroad/Oul4/250", "label_zh": "다음 카페 요강 글 (Oul4/250)", "label_en": "Cafe post (Oul4/250)", "kind": "cafe"},
    ],
},

]
