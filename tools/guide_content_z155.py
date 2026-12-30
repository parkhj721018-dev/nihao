# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-30 13:00 동기화분 (석·박사 1편)

- 清华大学 五道口金融学院 2027 国际学生金融MBA（清华-康奈尔双学位）— 카페 V6Iw/255 (12-30 10:5x 공개 발행)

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


THUPBCSF = {
    "slug": "tsinghua-pbcsf-mba-2027",
    "cat": "grad",
    "order": 244,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/255",
    "checked": "2026. 12. 30",
    "title_zh": "清华大学 五道口金融学院 2027 国际学生金融 MBA — 2 月 28 日 13:00 截止，清华-康奈尔双学位",
    "title_en": "Tsinghua University PBC School of Finance 2027 Finance MBA for international students — closes 28 February 13:00, Tsinghua–Cornell double degree",
    "crumb_zh": "清华大学 五道口金融学院 金融 MBA（2027）",
    "crumb_en": "Tsinghua University — PBC School of Finance Finance MBA (2027)",
    "eyebrow_zh": "北京海淀 · 清华大学 · 1911 年清华学堂 · 教育部直属 · 211 · 985 · 「双一流」 / 五道口金融学院 · 2012 年 3 月 29 日中国人民银行与清华大学共建 · 前身 1981 年中国人民银行总行金融研究所研究生部 · 第 17 个学院 · 「金融黄埔」 / 2027 国际学生 · 清华-康奈尔双学位金融 MBA · 2 年非全日制 · 中英双语 · 2 月 28 日 13:00 截止 / 学士后 3 年·硕士博士后 2 年全职工作经历 · GMAT·GRE 3 月 1 日前 · I-20 英语成绩 6 月 1 日前 / 学费 清华 351,000 元 + 康奈尔 56,870 美元",
    "eyebrow_en": "HAIDIAN, BEIJING · TSINGHUA UNIVERSITY · TSINGHUA COLLEGE 1911 · DIRECTLY UNDER THE MOE · 211 · 985 · DOUBLE FIRST-CLASS / PBC SCHOOL OF FINANCE · ESTABLISHED 29 MARCH 2012 BY THE PEOPLE'S BANK OF CHINA AND TSINGHUA · PREDECESSOR THE 1981 GRADUATE SCHOOL OF FINANCE OF THE PBC · THE UNIVERSITY'S 17TH SCHOOL · THE 'WHAMPOA OF FINANCE' / 2027 INTERNATIONAL STUDENTS · TSINGHUA–CORNELL DOUBLE-DEGREE FINANCE MBA · TWO YEARS PART-TIME · CHINESE AND ENGLISH · CLOSES 28 FEBRUARY 13:00 / 3 YEARS' FULL-TIME WORK AFTER A BACHELOR'S, 2 AFTER A MASTER'S OR PHD · GMAT OR GRE BY 1 MARCH · ENGLISH FOR I-20 BY 1 JUNE / TUITION TSINGHUA 351,000 RMB + CORNELL 56,870 USD",
    "h1_zh": "清华大学五道口金融学院 2027 年国际学生金融 MBA（清华-康奈尔双学位）招生简章",
    "h1_en": "Tsinghua University PBC School of Finance: 2027 Finance MBA (Tsinghua–Cornell Double Degree) for International Students",
    "sub_zh": "北京海淀 · 五道口金融学院 · 2 年非全日制 · 中英双语 · 2027-02-28 13:00 截止 · 2027 年 9 月开学 · 学士后 3 年 / 硕士博士后 2 年全职经历 · 学费 清华 351,000 元 + 康奈尔 56,870 美元",
    "sub_en": "Haidian, Beijing · PBC School of Finance · two years part-time · Chinese and English · closes 28 February 2027, 13:00 · opens September 2027 · 3 years' full-time experience after a bachelor's, 2 after a master's or PhD · tuition Tsinghua 351,000 RMB + Cornell 56,870 USD",
    "desc_zh": "清华大学五道口金融学院 2027 年国际学生金融 MBA（清华-康奈尔双学位）：2 年非全日制，中英双语，周末或短期集中授课，在学期间两次赴美国康奈尔大学各约 2 周。2027 年 2 月 28 日 13:00 截止。学士后 3 年、硕士或博士后 2 年全职工作经历。学费清华 351,000 元 + 康奈尔 56,870 美元。",
    "desc_en": "Tsinghua University PBC School of Finance 2027 Finance MBA for international students (Tsinghua–Cornell double degree): two years part-time, Chinese and English, weekend or short intensive classes, with two stays of about two weeks at Cornell. Closes 28 February 2027 at 13:00. Three years' full-time work after a bachelor's degree, two after a master's or PhD. Tuition Tsinghua 351,000 RMB plus Cornell 56,870 USD.",
    "lead_zh": "**清华大学五道口金融学院（PBC School of Finance, Tsinghua University）2027 年国际学生金融 MBA（清华-康奈尔双学位）**——学院位于**北京海淀区五道口**，是**清华大学**与**中国人民银行**于 2012 年共建的学院，在金融界被称为「**金融黄埔**」。项目是清华大学五道口金融学院与美国**康奈尔大学约翰逊商学院**合办的**非全日制 2 年**课程，**中英双语**授课，周末或短期集中授课，在学期间有**两次赴美康奈尔大学学习**（每次约 2 周）。**申请截止 2027 年 2 月 28 日 13:00（北京时间）**，**2027 年 9 月**开学。申请资格：**学士学位后全职工作 3 年以上，或硕士·博士学位后全职工作 2 年以上**。**学费为清华大学 351,000 元 + 康奈尔大学 56,870 美元**。",
    "lead_en": "**Tsinghua University PBC School of Finance 2027 Finance MBA for international students (Tsinghua–Cornell double degree)** — the school is in **Wudaokou, Haidian, Beijing**, founded in 2012 by **Tsinghua University** and the **People's Bank of China**, and is known in finance as the '**Whampoa of finance**'. The programme is a **two-year part-time** degree run with **Cornell University's Johnson Graduate School of Management**, taught in **Chinese and English** at weekends or in short intensive blocks, with **two stays at Cornell in the US** (about two weeks each). **Applications close on 28 February 2027 at 13:00 (Beijing time)** and **classes start in September 2027**. Eligibility: **3+ years' full-time work after a bachelor's degree, or 2+ years after a master's or PhD**. **Tuition is 351,000 RMB to Tsinghua plus 56,870 USD to Cornell.**",
    "tags_zh": [
        "2027 国际学生 · 清华-康奈尔双学位金融 MBA · 2 年非全日制 · 中英双语 · 周末或短期集中授课 · 2 月 28 日 13:00 截止",
        "学士学位后全职工作 3 年以上 · 硕士或博士学位后 2 年以上 · 2027 年清华研究生新生注册日（含）前满足即可",
        "两次赴美国康奈尔大学学习，每次约 2 周 · 住宿·交通·往返机票自理 · 学位：清华 MBA 学位证 + 清华硕士研究生毕业证 + 康奈尔 MBA 学位",
        "学费 清华 351,000 元（分 2 次）+ 康奈尔 56,870 美元（分 4 次）· 美国学习期间住宿·交通自理",
        "GMAT 或 GRE 2027-03-01 前有效 · I-20 英语：TOEFL 80 · IELTS 7.0 · Duolingo 105 · English3 3.5（2027-06-01 前，符合条件可免）",
        "选拔：材料审核 → 综合评估（通常为面试，清华·康奈尔联合面试，中文个人面试 + 英文小组讨论）· 必要时要求 HSK 6 级",
        "方向：金融 + 科学技术（AI）· 金融 + 创业创新 · 清华五道口 + 康奈尔约翰逊商学院教师各承担 50% 课程",
    ],
    "tags_en": [
        "2027 international students · Tsinghua–Cornell double-degree Finance MBA · two years part-time · Chinese and English · weekends or short intensive blocks · closes 28 February 13:00",
        "3+ years' full-time work after a bachelor's degree · 2+ after a master's or PhD · met by the 2027 Tsinghua graduate registration date (inclusive)",
        "Two stays of about two weeks at Cornell in the US · accommodation, transport and round-trip airfare self-paid · degrees: Tsinghua MBA diploma + Tsinghua master's graduation certificate + Cornell MBA",
        "Tuition Tsinghua 351,000 RMB (two instalments) + Cornell 56,870 USD (four instalments) · accommodation and transport in the US self-paid",
        "GMAT or GRE valid by 1 March 2027 · English for I-20: TOEFL 80 · IELTS 7.0 · Duolingo 105 · English3 3.5 (by 1 June 2027; exemptions apply)",
        "Selection: document review → comprehensive assessment (usually an interview, joint Tsinghua–Cornell, Chinese individual interview + English group discussion) · HSK 6 may be required",
        "Focus: finance + technology (AI) · finance + entrepreneurship and innovation · faculty from Tsinghua PBCSF and Cornell Johnson share teaching 50/50",
    ],
    "facts_zh": [
        ["学校", "**清华大学（Tsinghua University）** · 北京海淀 · 1911 年清华学堂起步 · **教育部直属** · 211 · 985 · 「双一流」· 1911 年建校 · 位于北京市海淀区"],
        ["学院", "**五道口金融学院（PBC School of Finance, Tsinghua University）** · 2012 年 3 月 29 日中国人民银行与清华大学合作、在中国人民银行研究生部基础上组建的清华大学第 17 个学院 · 前身为 1981 年中国人民银行总行金融研究所研究生部，1994 年改称中国人民银行研究生部 — 中国金融界培养金融高级管理人才的第一所高等教育机构 · 因位于北京海淀区五道口而称「五道口」，别称「金融黄埔」 · 开设金融学博士、金融专业硕士、技术转移硕士、清华-康奈尔双学位金融 MBA、金融 EMBA、高层管理教育 · 下设清华大学国家金融研究院（2014 年）、清华大学金融科技研究院（2017 年）、清华大学国有资产管理研究院 · 校级研究院 2 个、院级研究中心 32 个"],
        ["项目", "**2027 年度国际学生金融 MBA — 清华大学五道口金融学院与美国康奈尔大学约翰逊商学院合办的非全日制 2 年项目** · 中英双语（两校教师各承担 50%）· 周末或短期集中授课 · 在学期间两次赴美国康奈尔大学学习，每次约 2 周 · 学位：清华大学工商管理硕士（MBA）学位证 + 清华大学硕士研究生毕业证 + 康奈尔大学 MBA 学位证（与康奈尔本部学位相同）· 2027 年 9 月开学"],
        ["申请时间", "**2027-02-28 13:00（北京时间）截止** · 在清华大学研究生申请服务系统在线申请 · 截止后不再接受国籍资料等任何补充材料 · 文件审核通过者参加综合评估"],
        ["申请资格", "非中国国籍、持有效外国护照或国籍证明 · 原中国国籍者须在入学年度 4 月 30 日之前取得外国国籍满 **6 年**，且已不具有中国国籍 · 父母一方或双方为中国公民并定居外国、本人出生时即具有外国国籍且从未具有中国国籍者：中国籍父母在本人出生时须已取得外国永久居留权 · 学历·经历（至 2027 年清华研究生新生注册日，含当日）：**学士学位后全职工作 3 年以上，或硕士·博士学位后全职工作 2 年以上** · 海外学位须提交教育部留学服务中心（CSCSE）《国（境）外学历学位认证书》· 品行端正、身心健康 · 国籍资料须按清华 2027 年国际研究生国籍身份资料提交说明在期限内提交"],
        ["选拔方式", "「申请-审核」制：学院专家组审核申请材料 → 确定综合评估人选 → 综合评估（通常为面试）· 面试为**清华大学与康奈尔大学联合面试**：中文面试为个人面试，英文面试为小组讨论 · **GMAT 或 GRE 成绩**须在 **2027-03-01** 前有效 · 项目必要时可要求申请人通过 **HSK 6 级**"],
        ["I-20 英语要求", "为美国 I-20 签发与毕业，须在 **2027-06-01** 前提交 **TOEFL 80 以上（2026 年 1 月以后考试·成绩平均 4.0 以上）· IELTS 7.0 以上 · Duolingo 105 以上 · English3 3.5 以上** 之一 · 符合以下之一可免：① 英语为母语且为官方语言的国家·地区（美国、英国、爱尔兰、澳大利亚、新西兰、南非、加纳、香港、印度、尼日利亚、巴基斯坦等）国民或永久居民 ② 在英语为官方语言和授课语言的国家的大学取得相当于美国学士水平的学位（成绩单或学校官网可确认授课语言，且大部分学习时间在该地）③ 最近 10 年内在英语为官方语言且广泛使用的国家·地区连续 2 年以上全日制学习或工作（可合计，须主要在当地实际居留）"],
        ["费用", "**清华大学学费 351,000 元** — 人民币分 2 次缴纳，每学年开学前缴纳 · **康奈尔大学学费 56,870 美元** — 美元分 4 次缴纳，每学期开学前缴纳（两校分别直接缴纳）· 美国学习期间的住宿、交通（含往返机票）自理 · 申请费在清华大学研究生申请服务系统在线缴纳 · 学费仅供参考，最终以录取通知书通知的金额为准"],
        ["申请材料", "海外学位：教育部留学服务中心（CSCSE）《国（境）外学历学位认证书》· 国籍身份资料（按清华 2027 年国际研究生国籍身份资料提交说明）· 其他材料以清华大学 2027 年国际研究生招生指南与招生专业目录为准 · 截止后不再接受材料补充"],
    ],
    "facts_en": [
        ["University", "**Tsinghua University** · Haidian, Beijing · roots in Tsinghua College, 1911 · **directly under the Ministry of Education** · 211 · 985 · Double First-Class · founded 1911 · located in Haidian District, Beijing"],
        ["School", "**PBC School of Finance, Tsinghua University** · established on 29 March 2012 by the People's Bank of China and Tsinghua University on the basis of the PBC Graduate School, the university's 17th school · predecessor the 1981 Graduate School of Finance of the PBC head office, renamed the PBC Graduate School in 1994 — the first higher education institution in Chinese finance to train senior financial managers · called 'Wudaokou' after its location in Haidian and nicknamed the 'Whampoa of finance' · offers a finance PhD, finance professional master's, technology transfer master's, the Tsinghua–Cornell double-degree Finance MBA, finance EMBA and executive education · attached: Tsinghua National Institute of Financial Research (2014), Tsinghua Institute of Financial Technology (2017), Tsinghua Institute of State-owned Assets Management · 2 university-level institutes and 32 school-level research centres"],
        ["Programme", "**2027 Finance MBA for international students — a two-year part-time programme run by Tsinghua PBCSF with Cornell University's Johnson Graduate School of Management** · Chinese and English (faculty of both schools teach 50% each) · weekends or short intensive blocks · two stays at Cornell in the US, about two weeks each · degrees: Tsinghua Master of Business Administration (MBA) diploma + Tsinghua master's graduation certificate + Cornell MBA (the same as the degree awarded at Cornell) · classes start September 2027"],
        ["Timeline", "**Closes on 28 February 2027 at 13:00 (Beijing time)** · apply online in the Tsinghua graduate application service system · no supplementary materials, including nationality documents, are accepted after the deadline · those who pass document review attend the comprehensive assessment"],
        ["Eligibility", "Non-Chinese nationality with a valid foreign passport or nationality certificate · former Chinese nationals must have held foreign nationality for **6 years** by 30 April of the entry year and no longer hold Chinese nationality · where one or both parents are Chinese citizens settled abroad and the applicant was born with foreign nationality and has never held Chinese nationality: the Chinese parent must already have held a foreign permanent residence at the applicant's birth · education and experience (by the 2027 Tsinghua graduate registration date, inclusive): **3+ years' full-time work after a bachelor's degree, or 2+ years after a master's or PhD** · overseas degrees require the CSCSE verification certificate · good conduct, physically and mentally healthy · nationality documents must be submitted within the period under Tsinghua's 2027 instructions"],
        ["Selection", "'Application–review' system: a school expert panel reviews the application → applicants for the comprehensive assessment are chosen → comprehensive assessment (usually an interview) · the interview is a **joint Tsinghua–Cornell interview**: the Chinese interview is individual and the English interview is a group discussion · a valid **GMAT or GRE** score is required by **1 March 2027** · the programme may require **HSK Level 6** where necessary"],
        ["English for I-20", "For the US I-20 and graduation, submit by **1 June 2027** one of **TOEFL 80 or above (taken after January 2026, mean 4.0 or above), IELTS 7.0 or above, Duolingo 105 or above, English3 3.5 or above** · exempt if: 1) a national or permanent resident of a country or region where English is the native and official language (the US, UK, Ireland, Australia, New Zealand, South Africa, Ghana, Hong Kong, India, Nigeria, Pakistan and others); 2) holder of a degree equivalent to a US bachelor's from a university in a country where English is official and the language of instruction (shown on the transcript or the university website, with most study there); 3) within the last 10 years, 2+ consecutive years of full-time study or work in a country or region where English is official and widely used (periods may be combined, with the applicant mainly physically there)"],
        ["Costs", "**Tsinghua tuition 351,000 RMB** — paid in RMB in 2 instalments before the start of each academic year · **Cornell tuition 56,870 USD** — paid in USD in 4 instalments before the start of each semester (paid directly to each university) · accommodation and transport (including round-trip airfare) during the US stays are self-paid · the application fee is paid online in the Tsinghua graduate application service system · tuition is for reference; the amount stated in the admission letter is final"],
        ["Documents", "Overseas degrees: CSCSE verification certificate · nationality documents under Tsinghua's 2027 international graduate instructions · other documents follow Tsinghua's 2027 international graduate admissions guide and programme list · no materials may be added after the deadline"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMME", "h": "清华-康奈尔双学位 · 2 年非全日制 · 2 月 28 日 13:00 截止", "body": [
            _p("**清华大学五道口金融学院**与**美国康奈尔大学约翰逊商学院**合办**非全日制 2 年金融 MBA**，面向国际学生招生。这是**美国常春藤大学首次在中国授予以本校相同 MBA 学位的项目**。"),
            _p("国际学生在**清华大学研究生申请服务系统**在线申请。**2027 年 2 月 28 日 13:00 为最终截止**，截止后**不接受国籍资料等任何补充材料**。录取学生 **2027 年 9 月**开学。"),
            _p("课程在**周末或短期集中期间**进行，在学期间包括**两次赴美国康奈尔大学学习**（每次约 2 周）。"),
            _t(["项目", "2027 学年标准"], [
                ["招生项目", "清华-康奈尔双学位金融 MBA — 国际学生"],
                ["学制", "2 年 — 非全日制，周末或短期集中授课"],
                ["授课语言", "中英双语 — 清华与康奈尔教师各承担 50%"],
                ["申请截止", "2027 年 2 月 28 日 13:00（北京时间）"],
                ["GMAT·GRE", "2027 年 3 月 1 日前有效的 GMAT 或 GRE 成绩"],
                ["学位", "清华大学 MBA 学位证·硕士毕业证 + 康奈尔大学 MBA 学位证"],
                ["开学", "2027 年 9 月"],
                ["学费", "清华大学 351,000 元 + 康奈尔大学 56,870 美元"],
                ["地点", "北京市海淀区成府路 43 号 清华大学五道口金融学院"],
            ]),
            _n("以上日期以清华大学五道口金融学院 2027 年招生说明为准。"),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "金融 + 科学技术（AI）· 金融 + 创业创新 · 两次赴美学习", "body": [
            _p("项目融合清华与康奈尔两校的教育资源，是**中英双语**课程，两校教师各承担 50% 的教学内容，同时讲授中国金融市场与国际金融理论。"),
            _p("授课安排在**周末或短期集中**进行，主要授课地点为**北京市海淀区成府路 43 号 清华大学五道口金融学院**。在学期间有**两次赴美国康奈尔大学学习**，每次约 2 周；住宿、交通与往返机票由学生自理。"),
            _p("课程重点设置「**金融 + 科学技术（AI）**」与「**金融 + 创业创新**」两个方向。修完课程并通过论文评审后，获清华大学工商管理硕士（MBA）学位证、清华大学硕士研究生毕业证与康奈尔大学 MBA 学位证。"),
            _t(["项目", "内容"], [
                ["办学", "清华大学五道口金融学院与美国康奈尔大学约翰逊商学院合办"],
                ["授课", "中英双语，两校教师各 50%；周末或短期集中；主要在清华五道口金融学院"],
                ["赴美学习", "两次，每次约 2 周；住宿·交通·机票自理"],
                ["特色方向", "「金融 + 科学技术（AI）」「金融 + 创业创新」"],
                ["学位", "清华大学 MBA 学位证·清华大学硕士研究生毕业证·康奈尔大学 MBA 学位证（与康奈尔本部相同）"],
                ["I-20 英语要求", "2027-06-01 前：TOEFL 80（2026-01 后考试·平均 4.0 以上）· IELTS 7.0 · Duolingo 105 · English3 3.5 之一"],
            ]),
            _n("课程与方向以清华大学五道口金融学院 2027 年招生说明为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "学士后 3 年 · 硕士博士后 2 年全职经历 · 非中国国籍", "body": [
            _p("申请人须为**非中国国籍的外国人**，申请时须有有效的外国护照或国籍证明书。原中国国籍的申请人，须在**入学年度 4 月 30 日之前取得外国国籍满 6 年**，且已不具有中国国籍。"),
            _p("父母一方或双方为中国公民并定居外国，本人出生在外国、出生时即具有外国国籍且从未具有中国国籍的，其中国籍父母在本人出生时须已取得外国永久居留权。"),
            _p("学历与工作经历须在 **2027 年清华大学研究生新生注册日（含当日）** 前满足：**学士学位后全职工作 3 年以上，或硕士·博士学位后全职工作 2 年以上**。"),
            _p("在海外大学取得学位者，须提交教育部留学服务中心（CSCSE）《国（境）外学历学位认证书》。申请人须品行端正、身心健康，愿意遵守中国法律和清华大学规定。"),
            _t(["项目", "标准"], [
                ["国籍", "非中国国籍的外国人，持有效外国护照或国籍证明；原中国国籍者须在入学年度 4 月 30 日前取得外国国籍满 6 年且已无中国国籍"],
                ["出生时外国国籍", "父母一方或双方为中国公民并定居外国，本人出生在国外、出生时即具有外国国籍且从未具有中国国籍；中国籍父母在本人出生时须已取得外国永久居留权"],
                ["国籍资料", "按清华大学 2027 年国际研究生国籍身份资料提交说明在期限内提交；申请截止后不再接收"],
                ["学历·经历", "至 2027 年清华大学研究生新生注册日（含）：学士学位后全职工作 3 年以上，或硕士·博士学位后全职工作 2 年以上"],
                ["海外学位", "教育部留学服务中心（CSCSE）《国（境）外学历学位认证书》"],
                ["品行·健康", "品行端正、身心健康，愿意遵守中国法律和清华大学规定"],
            ]),
            _n("国籍资料提交期限以清华大学说明为准；截止后不能补交。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "在线申请 · 国籍资料 · CSCSE 认证", "body": [
            _p("申请人在**清华大学研究生申请服务系统**登录，填写申请信息并上传所需材料，之后在线缴纳申请费。**不缴纳申请费，申请不算完成。**"),
            _p("国籍身份资料按清华大学的另行说明在期限内提交；**截止后不能补充国籍资料**，原中国国籍者或出生时取得外国国籍的申请人应留足准备时间。"),
            _p("海外学位须提交教育部留学服务中心（CSCSE）的《国（境）外学历学位认证书》。其余材料以清华大学 2027 年国际研究生招生指南与招生专业目录为准。"),
            _p("项目可能在必要时要求申请人提供 **HSK 6 级** 考试合格证明。"),
            _t(["步骤", "内容"], [
                ["① 在线申请", "清华大学研究生申请服务系统 — 填写申请信息、上传材料、在线缴纳申请费"],
                ["② 材料审核", "学院专家组审核申请材料，确定综合评估人选"],
                ["③ 综合评估", "通常为面试 — 清华大学与康奈尔大学联合面试"],
                ["④ 面试构成", "中文面试为个人面试，英文面试为小组讨论"],
                ["⑤ GMAT·GRE", "2027 年 3 月 1 日前有效的 GMAT 或 GRE 成绩"],
                ["⑥ HSK", "项目认为必要时可要求 HSK 6 级"],
            ]),
            _n("材料清单以清华大学 2027 年国际研究生招生指南与招生专业目录为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "在线申请 → 材料审核 → 清华·康奈尔联合面试 → 录取", "body": [
            _p("**清华大学**以「申请-审核」制选拔国际研究生：学院专家组审核申请材料，根据综合审核结果确定参加综合评估的申请人。"),
            _p("综合评估通常为面试，由**清华大学与康奈尔大学共同面试**：中文面试为个人面试，英文面试为小组讨论。"),
            _p("申请人须提交 **2027 年 3 月 1 日前有效的 GMAT 或 GRE 成绩**。详情以清华大学 2027 年国际研究生招生指南与国际研究生招生专业目录为准。"),
            _t(["步骤", "内容"], [
                ["① 在线申请", "清华大学研究生申请服务系统 — 在线提交并缴费"],
                ["② 材料审核", "学院专家组审核材料"],
                ["③ 综合评估", "通常为面试；清华大学与康奈尔大学联合面试"],
                ["④ 面试形式", "中文个人面试 + 英文小组讨论"],
                ["⑤ GMAT·GRE", "2027 年 3 月 1 日前有效成绩"],
                ["⑥ 录取", "2027 年 9 月开学"],
            ]),
            _n("选拔以清华大学 2027 年国际研究生招生指南为准。"),
        ]},
        {"id": "fees", "label": "COST", "h": "清华 351,000 元 + 康奈尔 56,870 美元", "body": [
            _p("学费分**清华大学学费**与**康奈尔大学学费**两项，由学生分别直接缴纳。**清华大学学费 351,000 元**，以人民币分 **2 次**在每学年开始前缴纳；**康奈尔大学学费 56,870 美元**，以美元分 **4 次**在每学期开始前缴纳。"),
            _p("美国学习期间的**住宿与交通（含往返机票）** 费用由本人另行承担。"),
            _p("学费为参考金额，最终学费以录取通知书通知的金额为准。"),
            _t(["项目", "金额"], [
                ["清华大学学费", "351,000 元 — 人民币 2 次分缴，每学年开学前"],
                ["康奈尔大学学费", "56,870 美元 — 美元 4 次分缴，每学期开学前"],
                ["美国学习费用", "住宿·交通（含往返机票）自理"],
                ["申请费", "清华大学研究生申请服务系统在线缴纳"],
            ]),
            _n("最终学费以录取通知书所载金额为准。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "奖学金信息以清华大学当年公布为准", "body": [
            _p("这份招生说明没有列出奖学金项目与金额。清华大学国际研究生的奖学金（如中国政府奖学金等）另有招生指南与通知，申请前请确认清华大学当年度公布的奖学金信息。"),
            _n("奖学金项目与金额以清华大学公布为准。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "2012 年中国人民银行与清华大学共建 · 「金融黄埔」· 北京海淀五道口", "body": [
            _p("清华大学五道口金融学院于 **2012 年 3 月 29 日** 由中国人民银行与清华大学合作、在中国人民银行研究生部的基础上成立，是清华大学第 **17** 个学院。前身是 **1981 年** 中国人民银行总行金融研究所研究生部，**1994 年** 改称中国人民银行研究生部，是中国金融界培养金融高级管理人才的第一所高等教育机构。"),
            _p("学院位于北京海淀区五道口，因而被称为「**五道口**」，也有「**金融黄埔**」的别称。学院开设金融学博士、金融专业硕士、技术转移硕士、清华-康奈尔双学位金融 MBA、金融 EMBA 与高层管理教育课程。"),
            _p("学院下设清华大学国家金融研究院（2014 年成立）、清华大学金融科技研究院（2017 年成立）、清华大学国有资产管理研究院，拥有校级研究院 2 个、院级研究中心 32 个。"),
            _p("清华大学 1911 年从**清华学堂**起步，是**教育部直属**的综合性大学，属 211、985、「双一流」建设高校，位于北京市海淀区。"),
            _t(["项目", "内容"], [
                ["成立", "2012 年 3 月 29 日 — 中国人民银行与清华大学合作、在中国人民银行研究生部基础上成立的清华大学第 17 个学院"],
                ["前身", "1981 年中国人民银行总行金融研究所研究生部 → 1994 年中国人民银行研究生部 — 中国金融界培养金融高级管理人才的第一所高等教育机构"],
                ["别称", "位于北京海淀区五道口而称「五道口」，别称「金融黄埔」"],
                ["开设课程", "金融学博士、金融专业硕士、技术转移硕士、清华-康奈尔双学位金融 MBA、金融 EMBA、高层管理教育"],
                ["所属机构", "清华大学国家金融研究院（2014）、清华大学金融科技研究院（2017）、清华大学国有资产管理研究院"],
                ["研究组织", "校级研究院 2 个、院级研究中心 32 个"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 8 个问题", "body": [
            _p("**Q. 2027 年申请什么时候截止？** A. 2027 年 2 月 28 日 13:00（北京时间）。在清华大学研究生申请服务系统在线申请，截止后不能补交材料。"),
            _p("**Q. 申请资格是什么？** A. 非中国国籍，且学士学位后全职工作 3 年以上，或硕士·博士学位后全职工作 2 年以上。海外学位须有 CSCSE 认证书。"),
            _p("**Q. 学费是多少？** A. 清华大学 351,000 元与康奈尔大学 56,870 美元。清华学费分 2 次、康奈尔学费分 4 次缴纳；美国学习期间的住宿·交通·机票自理。"),
            _p("**Q. 怎么上课？** A. 2 年非全日制，周末或短期集中授课。中英双语，在学期间两次赴美国康奈尔大学，每次约 2 周。"),
            _p("**Q. 面试怎么进行？** A. 清华大学与康奈尔大学联合面试。中文面试为个人面试，英文面试为小组讨论。"),
            _p("**Q. GMAT·GRE 什么时候交？** A. 2027 年 3 月 1 日前有效的 GMAT 或 GRE 成绩。"),
            _p("**Q. 需要 HSK 成绩吗？** A. 项目认为必要时会要求申请人通过 HSK 6 级。"),
            _p("**Q. 拿到什么学位？** A. 清华大学工商管理硕士（MBA）学位证、清华大学硕士研究生毕业证、康奈尔大学 MBA 学位证（与康奈尔本部学位相同）。"),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMME", "h": "Tsinghua–Cornell double degree · two years part-time · closes 28 February 13:00", "body": [
            _p("**Tsinghua University's PBC School of Finance** runs a **two-year part-time Finance MBA** with **Cornell University's Johnson Graduate School of Management** for international students. It was the first programme in which an Ivy League university awards in China the same MBA degree as at its home campus."),
            _p("International applicants apply online in the **Tsinghua graduate application service system**. **The final deadline is 28 February 2027 at 13:00**, after which **no supplementary materials, including nationality documents, are accepted**. Admitted students start in **September 2027**."),
            _p("Classes run at **weekends or in short intensive blocks**, and the programme includes **two stays at Cornell University in the US** (about two weeks each)."),
            _t(["Item", "2027 standard"], [
                ["Programme", "Tsinghua–Cornell double-degree Finance MBA — international students"],
                ["Duration", "2 years — part-time, weekends or short intensive blocks"],
                ["Language", "Chinese and English — faculty of both schools teach 50% each"],
                ["Deadline", "28 February 2027, 13:00 (Beijing time)"],
                ["GMAT and GRE", "Valid GMAT or GRE score by 1 March 2027"],
                ["Degrees", "Tsinghua MBA diploma and master's graduation certificate + Cornell MBA"],
                ["Start", "September 2027"],
                ["Tuition", "Tsinghua 351,000 RMB + Cornell 56,870 USD"],
                ["Location", "PBC School of Finance, Tsinghua University, 43 Chengfu Road, Haidian, Beijing"],
            ]),
            _n("Dates follow the PBC School of Finance 2027 admissions information."),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "Finance + technology (AI) · finance + entrepreneurship · two US stays", "body": [
            _p("The programme combines the resources of Tsinghua and Cornell in a **Chinese–English bilingual** curriculum: faculty of both schools teach 50% each, covering Chinese financial markets and international finance theory together."),
            _p("Classes are held at **weekends or in short intensive blocks**, mainly at the **PBC School of Finance, 43 Chengfu Road, Haidian District, Beijing**. During the programme students make **two stays at Cornell University in the US**, about two weeks each; accommodation, transport and round-trip airfare are self-paid."),
            _p("The curriculum highlights two focus areas: **'finance + technology (AI)'** and **'finance + entrepreneurship and innovation'**. After completing the courses and passing the thesis review, students receive the Tsinghua MBA diploma, the Tsinghua master's graduation certificate and the Cornell MBA degree."),
            _t(["Item", "Content"], [
                ["Run by", "Tsinghua PBC School of Finance with Cornell University's Johnson Graduate School of Management"],
                ["Teaching", "Chinese and English, 50/50 faculty; weekends or short intensive blocks; mainly at PBCSF"],
                ["US stays", "Two stays, about two weeks each; accommodation, transport and airfare self-paid"],
                ["Focus areas", "'Finance + technology (AI)' and 'finance + entrepreneurship and innovation'"],
                ["Degrees", "Tsinghua MBA diploma · Tsinghua master's graduation certificate · Cornell MBA (same as at Cornell)"],
                ["English for I-20", "By 1 June 2027: one of TOEFL 80 (taken after January 2026, mean 4.0+), IELTS 7.0, Duolingo 105, English3 3.5"],
            ]),
            _n("Courses and focus areas follow the school's 2027 admissions information."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "3 years after a bachelor's · 2 after a master's or PhD · non-Chinese nationality", "body": [
            _p("Applicants must be **non-Chinese nationals** with a valid foreign passport or nationality certificate. Former Chinese nationals must have held foreign nationality for **6 years by 30 April of the entry year** and must no longer hold Chinese nationality."),
            _p("Where one or both parents are Chinese citizens settled abroad and the applicant was born abroad with foreign nationality at birth and has never held Chinese nationality, the Chinese parent must already have held a foreign permanent residence at the applicant's birth."),
            _p("Education and work experience must be met by the **2027 Tsinghua graduate registration date (inclusive)**: **3+ years' full-time work after a bachelor's degree, or 2+ years after a master's or PhD**."),
            _p("Overseas degrees require the CSCSE verification certificate. Applicants must show good conduct, be physically and mentally healthy, and be willing to obey Chinese law and Tsinghua's rules."),
            _t(["Item", "Standard"], [
                ["Nationality", "Non-Chinese national with a valid foreign passport or nationality certificate; former Chinese nationals: foreign nationality for 6+ years by 30 April of the entry year and no Chinese nationality"],
                ["Foreign nationality at birth", "One or both parents Chinese citizens settled abroad, born abroad with foreign nationality and never Chinese; the Chinese parent held a foreign permanent residence at birth"],
                ["Nationality documents", "Submitted within the period under Tsinghua's 2027 international graduate instructions; not accepted after the deadline"],
                ["Education and experience", "By the 2027 Tsinghua graduate registration date (inclusive): 3+ years' full-time work after a bachelor's degree, or 2+ years after a master's or PhD"],
                ["Overseas degrees", "CSCSE verification certificate from the Ministry of Education's service centre"],
                ["Conduct and health", "Good conduct, physically and mentally healthy, willing to obey Chinese law and Tsinghua's rules"],
            ]),
            _n("Deadlines for nationality documents follow Tsinghua's instructions; nothing can be added after the deadline."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Online application · nationality documents · CSCSE verification", "body": [
            _p("Applicants log in to the **Tsinghua graduate application service system**, fill in the application, upload the required documents and pay the application fee online. **An application is not complete without payment.**"),
            _p("Nationality documents are submitted within the period under Tsinghua's separate instructions. **Nationality documents cannot be added after the deadline**, so former Chinese nationals and those who acquired foreign nationality at birth should allow ample time."),
            _p("Overseas degrees require the CSCSE verification certificate. Other documents follow Tsinghua's 2027 international graduate admissions guide and programme list."),
            _p("The programme may require proof of **HSK Level 6** where necessary."),
            _t(["Step", "Content"], [
                ["1 Online application", "Tsinghua graduate application service system — fill in the form, upload documents, pay the application fee online"],
                ["2 Document review", "A school expert panel reviews the application and chooses who attends the comprehensive assessment"],
                ["3 Comprehensive assessment", "Usually an interview — a joint Tsinghua–Cornell interview"],
                ["4 Interview format", "The Chinese interview is individual; the English interview is a group discussion"],
                ["5 GMAT and GRE", "Valid GMAT or GRE score by 1 March 2027"],
                ["6 HSK", "HSK Level 6 may be required where the programme deems it necessary"],
            ]),
            _n("The document list follows Tsinghua's 2027 international graduate admissions guide and programme list."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online → document review → joint Tsinghua–Cornell interview → admission", "body": [
            _p("**Tsinghua** selects international graduate students through an 'application–review' system: the school's expert panel reviews applications and chooses candidates for the comprehensive assessment."),
            _p("The comprehensive assessment is usually an interview, held **jointly by Tsinghua and Cornell**: the Chinese interview is individual and the English interview is a group discussion."),
            _p("Applicants must submit a **valid GMAT or GRE score by 1 March 2027**. Details follow Tsinghua's 2027 international graduate admissions guide and programme list."),
            _t(["Step", "Content"], [
                ["1 Online application", "Tsinghua graduate application service system — submit online and pay"],
                ["2 Document review", "The school expert panel reviews the documents"],
                ["3 Comprehensive assessment", "Usually an interview; a joint Tsinghua–Cornell interview"],
                ["4 Interview format", "Chinese individual interview + English group discussion"],
                ["5 GMAT and GRE", "Valid score by 1 March 2027"],
                ["6 Admission", "Classes start September 2027"],
            ]),
            _n("Selection follows Tsinghua's 2027 international graduate admissions guide."),
        ]},
        {"id": "fees", "label": "COST", "h": "Tsinghua 351,000 RMB + Cornell 56,870 USD", "body": [
            _p("Tuition is split into **Tsinghua tuition** and **Cornell tuition**, paid directly to each university. **Tsinghua tuition is 351,000 RMB**, paid in RMB in **2 instalments** before the start of each academic year. **Cornell tuition is 56,870 USD**, paid in USD in **4 instalments** before the start of each semester."),
            _p("**Accommodation and transport (including round-trip airfare)** during the US stays are paid by the student separately."),
            _p("Tuition is for reference; the amount in the admission letter is final."),
            _t(["Item", "Amount"], [
                ["Tsinghua tuition", "351,000 RMB — 2 instalments in RMB before each academic year"],
                ["Cornell tuition", "56,870 USD — 4 instalments in USD before each semester"],
                ["US stay costs", "Accommodation and transport (including round-trip airfare) self-paid"],
                ["Application fee", "Paid online in the Tsinghua graduate application service system"],
            ]),
            _n("Final tuition follows the amount stated in the admission letter."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Scholarship information follows Tsinghua's annual notices", "body": [
            _p("This admissions information does not list scholarship programmes or amounts. Tsinghua's international graduate scholarships (such as the Chinese Government Scholarship) are covered by separate guides and notices; check Tsinghua's annual scholarship information before applying."),
            _n("Scholarship programmes and amounts follow Tsinghua's notices."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 2012 by the PBC and Tsinghua · 'Whampoa of finance' · Wudaokou, Haidian, Beijing", "body": [
            _p("The PBC School of Finance was established on **29 March 2012** by the People's Bank of China and Tsinghua University on the basis of the PBC Graduate School, as Tsinghua's **17th** school. Its predecessor was the **1981** Graduate School of Finance of the PBC head office, renamed the PBC Graduate School in **1994** — the first higher education institution in Chinese finance to train senior financial managers."),
            _p("Located in Wudaokou, Haidian District, Beijing, the school is called '**Wudaokou**' and nicknamed the '**Whampoa of finance**'. It offers a finance PhD, a finance professional master's, a technology transfer master's, the Tsinghua–Cornell double-degree Finance MBA, a finance EMBA and executive education."),
            _p("Attached to the school are the Tsinghua National Institute of Financial Research (2014), the Tsinghua Institute of Financial Technology (2017) and the Tsinghua Institute of State-owned Assets Management, with 2 university-level institutes and 32 school-level research centres."),
            _p("Tsinghua University began as **Tsinghua College** in 1911 and is a comprehensive university **directly under the Ministry of Education**, a 211, 985 and Double First-Class university in Haidian District, Beijing."),
            _t(["Item", "Content"], [
                ["Established", "29 March 2012 — Tsinghua's 17th school, founded by the People's Bank of China and Tsinghua University on the basis of the PBC Graduate School"],
                ["Predecessor", "1981 Graduate School of Finance of the PBC head office → 1994 PBC Graduate School — the first higher education institution in Chinese finance to train senior financial managers"],
                ["Nickname", "Called 'Wudaokou' after its location in Haidian, Beijing; nicknamed the 'Whampoa of finance'"],
                ["Programmes", "Finance PhD, finance professional master's, technology transfer master's, Tsinghua–Cornell double-degree Finance MBA, finance EMBA, executive education"],
                ["Attached institutes", "Tsinghua National Institute of Financial Research (2014), Tsinghua Institute of Financial Technology (2017), Tsinghua Institute of State-owned Assets Management"],
                ["Research organisation", "2 university-level institutes · 32 school-level research centres"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The eight questions asked most", "body": [
            _p("**Q. When is the 2027 deadline?** A. 28 February 2027 at 13:00 (Beijing time). Apply online in the Tsinghua graduate application service system; no materials can be added after the deadline."),
            _p("**Q. What are the eligibility requirements?** A. Non-Chinese nationality, plus 3+ years' full-time work after a bachelor's degree, or 2+ years after a master's or PhD. Overseas degrees need CSCSE verification."),
            _p("**Q. How much is tuition?** A. 351,000 RMB to Tsinghua and 56,870 USD to Cornell. Tsinghua tuition is paid in 2 instalments and Cornell in 4; accommodation, transport and airfare during the US stays are self-paid."),
            _p("**Q. How are classes held?** A. Two years part-time at weekends or in short intensive blocks, in Chinese and English, with two stays of about two weeks at Cornell in the US."),
            _p("**Q. How is the interview held?** A. A joint Tsinghua–Cornell interview: the Chinese interview is individual and the English interview is a group discussion."),
            _p("**Q. When is the GMAT or GRE needed?** A. A valid GMAT or GRE score by 1 March 2027."),
            _p("**Q. Is HSK required?** A. The programme may require HSK Level 6 where it deems it necessary."),
            _p("**Q. Which degrees are awarded?** A. The Tsinghua MBA diploma, the Tsinghua master's graduation certificate and the Cornell MBA degree (the same as at Cornell)."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/255", "label_zh": "다음 카페 요강 글 (V6Iw/255)", "label_en": "Cafe post (V6Iw/255)", "kind": "cafe"},
    ],
}


PAGES = [THUPBCSF]
