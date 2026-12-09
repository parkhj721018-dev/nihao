# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 과정 7 : 华东师范大学 2027 봄학기 중국어 어학연수

출처:
- 다음 카페 공개 발행 글 (7jVm/125, 2026-12-09 15:43)
  https://cafe.daum.net/nihaoabroad/7jVm/125
- 华东师范大学 国际汉语文化学院 「标准中文项目」 (2027 春季)
  https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_standard_chinese_language_program/list.htm
- 「强化汉语项目」 https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_intensive_chinese_language_program/list.htm
- 「商务汉语项目」 https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_business_chinese_language_program/list.htm
- 「标准中文项目（四月入学）」 https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_standard_chinese_language_program_enrollment_in_april/list.htm
- 「极峰预科项目（FIFP）」 https://lxs.ecnu.edu.cn/cn_admission_visiting_programs_FIFP/list.htm · 영문판
  https://lxs.ecnu.edu.cn/jp_admission_visiting_programs_FIFP/list.htm
- HSK 3.0 정식 시행 공고 (2026-12-13) https://admin.chinesetest.cn/gonewcontent.do?id=51336724
세 과정(표준·강화·예과) 모두 학교 페이지의 2027년 봄학기 값으로 대조했다.
"""

PAGES = [

# ────────────────────────────────────────────── 华东师范大学 标准中文
{
    "slug": "ecnu-language",
    "cat": "course",
    "order": 5,
    "ko_url": "https://cafe.daum.net/nihaoabroad/7jVm/125",
    "checked": "2026. 12. 09",
    "title_zh": "华东师范大学 2027 春季汉语进修（标准 12,000 元 · 强化 16,000 元 · 12 月 25 日截止）",
    "title_en": "East China Normal University 2027 spring Chinese language programme (¥12,000 standard, ¥16,000 intensive, closes 25 December)",
    "crumb_zh": "华东师范大学 汉语进修",
    "crumb_en": "East China Normal University (Chinese language)",
    "eyebrow_zh": "2027 春季 / 上海普陀 / 报名 2026. 12. 25 20:00 截止",
    "eyebrow_en": "SPRING 2027 / SHANGHAI PUTUO / APPLY BY 25 DEC 2026, 20:00",
    "h1_zh": "华东师范大学 汉语进修",
    "h1_en": "East China Normal University, Chinese language programmes",
    "sub_zh": "ECNU · 2027 年 3 月 1 日 ~ 6 月 18 日 · 16 周 · 标准每周 20 课时 · 强化每周 29 课时",
    "sub_en": "1 March – 18 June 2027 · 16 weeks · 20 periods a week standard, 29 intensive",
    "desc_zh": "华东师范大学 2027 年春季汉语进修：普陀校区 2027 年 3 月 1 日报到、3 月 8 日开课、6 月 18 日结课，共 16 周。标准中文每周 20 课时、学费 12,000 元；强化汉语每周 29 课时、学费 16,000 元；报名费 800 元。材料截止 2026 年 12 月 25 日 20:00，学费缴纳截止 2027 年 1 月 14 日 20:00。",
    "desc_en": "ECNU's spring 2027 Chinese programme: registration on 1 March 2027 at the Putuo campus, classes from 8 March to 18 June, 16 weeks in all. Standard Chinese runs 20 periods a week at ¥12,000 a semester, the intensive course 29 periods at ¥16,000, with an ¥800 application fee. Materials close on 25 December 2026 at 20:00 and tuition is due by 14 January 2027 at 20:00.",
    "lead_zh": "华东师大的语合项目有两件事要先算清。第一是时间：报名 12 月 25 日 20 点结束，学费 1 月 14 日结束，两段时间之间才是录取与宿舍预约，错过报名就没有春季学期。第二是课型：标准中文每周 20 课时、11 个等级、12,000 元；强化汉语每周 29 课时、5 个等级、16,000 元，同样的 16 周里多出 9 课时。目标是本科学位的话，两条都不对——要走极峰预科（FIFP），学费 30,000 元。",
    "lead_en": "Two things to settle first with ECNU's language programmes. One is timing: applications close on 25 December at 20:00 and tuition on 14 January, with admission and dormitory booking falling in between — miss the first date and spring is gone. The other is the course type: standard Chinese means 20 periods a week, 11 levels and ¥12,000; intensive means 29 periods, five levels and ¥16,000, nine periods more in the same 16 weeks. Neither is the right route for a degree — that is the FIFP foundation year at ¥30,000.",
    "tags_zh": ["报名 2026.12.25 20:00 截止", "标准 12,000 · 强化 16,000 元", "3. 1 报到 · 3. 8 开课 · 6. 18 结课"],
    "tags_en": ["Apply by 25 Dec 2026, 20:00", "Standard ¥12,000 · intensive ¥16,000", "Register 1 Mar · classes 8 Mar · ends 18 Jun"],
    "facts_zh": [
        ("校区", "普陀校区（上海市普陀区中山北路 3663 号）"),
        ("项目期间", "2027. 03. 01 ~ 06. 18（第一周为报到周，03. 08 开始上课）"),
        ("周数", "16 周（含报到周）· 中国法定节假日与学校活动停课"),
        ("标准中文", "每周 20 课时 · 11 个等级 · 学费 12,000 元/学期 · 每班不超过 25 人"),
        ("强化汉语", "每周 29 课时 · 5 个等级 · 学费 16,000 元/学期 · 每班不超过 25 人"),
        ("申请费", "800 元（不予退还）"),
        ("材料截止", "2026. 12. 25 20:00（北京时间）"),
        ("学费缴纳截止", "2027. 01. 14 20:00（北京时间）"),
        ("年龄", "原则 18~55 周岁（基准日 2027. 03. 01）· 16~18 周岁另行审核并需在华监护人"),
        ("学历", "高中毕业或同等学历以上"),
        ("申请系统", "lxsapply.ecnu.edu.cn · 审核约 2~4 周"),
        ("分班", "开课前线上分班考试（标准中文 2027. 01. 18 邮件通知）"),
    ],
    "facts_en": [
        ("Campus", "Putuo, 3663 Zhongshan North Road, Shanghai"),
        ("Term", "1 March – 18 June 2027; the first week is registration and classes start on 8 March"),
        ("Weeks", "16 including the registration week; Chinese public holidays and school events stop classes"),
        ("Standard Chinese", "20 periods a week, 11 levels, ¥12,000 a semester, no more than 25 per class"),
        ("Intensive Chinese", "29 periods a week, five levels, ¥16,000 a semester, no more than 25 per class"),
        ("Application fee", "¥800, non-refundable"),
        ("Materials deadline", "25 December 2026, 20:00 Beijing time"),
        ("Tuition deadline", "14 January 2027, 20:00 Beijing time"),
        ("Age", "Generally 18–55, counted on 1 March 2027; 16–18 reviewed separately with a guardian in China"),
        ("Education", "Senior high school diploma or equivalent or above"),
        ("Application", "lxsapply.ecnu.edu.cn; review takes about two to four weeks"),
        ("Placement", "Online placement test before term; standard Chinese candidates are emailed on 18 January 2027"),
    ],
    "secs_zh": [
        {"id": "schedule", "label": "SCHEDULE", "h": "日程 — 报名 12 月 25 日，缴费 1 月 14 日", "body": [
            ("table", {"head": ["阶段", "时间", "说明"], "rows": [
                ["材料提交截止", "**2026. 12. 25 20:00**", "北京时间 · 以完整材料上传为准 · 韩国时间 21:00"],
                ["强化汉语分班通知", "2026. 12. 28 起", "分批邮件通知录取学生填写水平问卷、安排线上分班考试"],
                ["学费缴纳截止", "**2027. 01. 14 20:00**", "缴清后才获得宿舍预约资格"],
                ["标准中文分班通知", "2027. 01. 18", "邮件发送水平问卷与线上分班考试安排"],
                ["宿舍首批预约", "2026. 12 月下旬起", "先到先得，具体以邮件通知"],
                ["报到周", "**2027. 03. 01 起**", "按学校指定日期入境报到，不要提前过多"],
                ["上课", "**2027. 03. 08**", "周一开课，45 分钟 1 课时"],
                ["结课", "**2027. 06. 18**", "16 周（含报到周）"],
            ]}),
            ("note", "报名与缴费之间隔着二十天，录取通知和缴费指引都在这段时间到达。用不常用的邮箱报名，最容易在“已录取但没缴费”这一步掉队。"),
        ]},
        {"id": "programme", "label": "PROGRAMME", "h": "标准与强化 — 同一学期，差 9 课时", "body": [
            ("p", "两条课程期间与校区相同，差别在每周课时与分级细度。标准中文 11 个等级，零基础到高级都能找到位置；强化汉语 5 个等级，进度快，每个等级须满 8 人才开班。"),
            ("table", {"head": ["项目", "每周课时", "等级", "学费", "上课时间"], "rows": [
                ["标准中文", "20 课时", "11 个等级", "12,000 元/学期", "零起点：周一至周五 13:30~15:00、15:15~16:45；非零起点：周一至周五 8:30~10:00、10:15~11:45"],
                ["强化汉语", "29 课时", "5 个等级（零起点·初级·中级·准高级·高级）", "16,000 元/学期", "上午 周一至周五 8:30~11:45；下午 周一·周二·周四 13:15~15:45"],
                ["商务汉语", "29 课时", "中级·准高级·高级（HSK 3 级以上）", "18,000 元/学期", "同上（强化课表）"],
                ["标准中文（四月入学）", "20 课时", "仅零起点", "10,000 元/学期", "2027. 04. 01 报到 · 04. 06 开课 ~ 06. 18（12 周）"],
            ]}),
            ("list", [
                "**标准中文适合**：第一次系统学中文、想把基础打匀，或同时要兼顾其他安排的人。零起点班排在下午。",
                "**强化汉语适合**：已有基础、想在 16 周里推进更快的人。每个等级满 8 人开班，人数不足的等级可能不开。",
                "**商务汉语适合**：已有 HSK 3 级以上、目标是把中文用在商务与贸易场景的人。",
                "**四月入学**：只为零基础学生开设，4 月 1 日报到、4 月 6 日开课，12 周到 6 月 18 日，学费 10,000 元。错过 12 月 25 日报名的零基础学生，这是同校的另一条入口。",
            ]),
            ("note", "一个报名期内只能报一个项目。标准与强化的学费差 4,000 元，折算下来是多出 9 课时/周 × 16 周；先想清楚每周能投入多少时间，再决定报哪一条。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费与另外要花的钱", "body": [
            ("table", {"head": ["项目", "金额", "说明"], "rows": [
                ["申请费", "800 元", "录取与否均不退还"],
                ["标准中文学费", "12,000 元/学期", "不含教材费"],
                ["强化汉语学费", "16,000 元/学期", "不含教材费"],
                ["商务汉语学费", "18,000 元/学期", "不含教材费"],
                ["教材", "按班级清单自购", "《基础汉语 40 课》《发展汉语》《新闻直通车》《中国微镜头》等"],
                ["宿舍", "另计", "校内宿舍：12 月下旬起预约，缴清学费者方可预约，先到先得"],
                ["保险", "按学校规定", "须持有符合要求的保险，或购买来华人员综合医疗保险"],
                ["文化考察", "另行收费", "每学期一次，自愿报名，学校承担部分旅行社费用"],
            ]}),
            ("note", "标准中文一学期实际支出约 12,800 元（学费 + 申请费），强化约 16,800 元，教材与住宿另计。学费可用系统在线支付，也可汇款到中国银行上海分行（SWIFT BKCHCNBJ300，户名华东师范大学），汇款后须把凭证上传系统。"),
        ]},
        {"id": "refund", "label": "REFUND", "h": "退费与转项目", "body": [
            ("list", [
                "**2027 年 3 月 1 日（含当日）之前**：因个人原因放弃入学，并完成签证注销全部手续，学费全额退还。",
                "**学期开始起两周内**：提出放弃或退学申请，完成退学与签证注销手续，退还学费的 70%。",
                "**开学超过两周**：办理退学手续，学费不予退还。",
                "**申请费**：无论是否录取，800 元都不退还。",
                "**转项目**：第一学期原则上不能转到其他汉语课程，需在学期结束后重新申请。",
            ]),
            ("note", "退费以人民币计算，退到中国银行账户；没有中国银行卡的，可以由他人代收。签证注销手续是全额退款的前提，只提交放弃申请不办签证手续，按 70% 或不予退款处理。"),
        ]},
        {"id": "fifp", "label": "FIFP", "h": "极峰预科（FIFP）— 目标是本科学位就走这条", "body": [
            ("p", "极峰预科（Fabridge International Foundation Program, FIFP）是华东师大为准备读中国本科的国际学生设的预科，与安生教育集团联合授课。学完并达到录取条件，可优先推荐到华东师大本科，也可按各校要求申请其他中国大学。2027 年春季插班：2 月 19 日报到、2 月 22 日至 6 月 18 日一个学期，学费 30,000 元，申请费 800 元。"),
            ("list", [
                "**语言门槛**：目标是中文授课本科者，HSK 4 级 180 分以上；目标是英文授课本科的非英语母语者，IELTS 6.0、TOEFL 85 或剑桥英语 B2 以上。",
                "**课程三条线**：中文（综合汉语、HSK 专项、专业中文）、学科（数学与物理，对应 CSCA 科目）、通识（中国国情、传统体育），另有文化体验与企业参访。",
                "**授课语言**：中文与通识课中英双语，数学与物理用英语授课。",
                "**上课地点**：上海安生学校与华东师大两处；住宿在安生学校或校外（校外仅限 18 周岁以上）。",
                "**材料 5 项**：护照信息页（有效期至 2027 年 7 月 15 日以后）、高中毕业证或预毕业证明、高中全部成绩单、HSK 4 级 180 分以上成绩单、IELTS·TOEFL·AST 英语成绩单（三选一）。",
                "**截止与缴费**：材料 2026 年 12 月 25 日，学费 2027 年 1 月 14 日；保险须符合规定，或购买来华人员综合医疗保险（半年 400 元）。",
            ]),
            ("note", "语合中心和预科是两套东西：语合项目练的是语言与 HSK，预科练的是“用中文学专业”的能力，并且把 CSCA 的数学、物理一起准备。要读本科，选预科；只想把中文学好，选标准或强化。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "申请材料 6 项", "body": [
            ("p", "材料在 lxsapply.ecnu.edu.cn 上传，须为中文或英文；原件为其他语种时需附经公证的翻译件。原稿在入学报到时带上核验。"),
            ("ol", [
                "护照复印件 — 有效期须覆盖所申请项目的学习期间；报到前原则上不受理护照信息更新。",
                "电子版免冠证件照 — 按护照照片标准，用于制作校园卡。",
                "在读证明或高中（预）毕业以上学历证明 — 中文或英文版本。",
                "中国境内在读证明或成绩单 — 目前在中国学习者提交；结业后须补交结业证明。",
                "中国签证页复印件（如有）。",
                "监护人保证书 — 入学时年满 16 周岁、未满 18 周岁者必交；监护人须为居住在中国境内的中国公民或外籍人士。",
            ]),
            ("note", "护照有效期是这类短期项目最常出问题的一项。项目到 6 月 18 日结束，护照却只剩几个月有效期，学校不受理报到前的信息更新，只能重新办证再改材料。"),
        ]},
        {"id": "visa", "label": "VISA", "h": "签证与宿舍", "body": [
            ("list", [
                "**签证类型**：一个学期的语合项目办 X2 签证；一年以上办 X1。",
                "**签证材料**：录取并缴清学费后，学校邮件发送电子录取通知书与 JW202（或 JW201/DQ）表，自行打印后到中国驻当地使领馆办理。",
                "**时间预留**：签证审核需要时间，行程里留出两三周。",
                "**入境**：按学校指定报到日期入境；过早入境会在学期末遇到签证到期问题。",
                "**宿舍**：12 月下旬开放首批预约，仅缴清学费者有资格，房间先到先得。",
                "**校外住宿**：可以，但须在入境后 24 小时内完成住宿登记，学校会先告知流程。",
            ]),
            ("note", "语合项目的学生不安排校内统一住宿，宿舍要自己预约。缴费与预约的顺序不能倒：先缴费拿到资格，再按邮件通知抢房。"),
        ]},
        {"id": "recent", "label": "HSK 3.0", "h": "HSK 3.0 与分班口径", "body": [
            ("p", "2026 年 12 月 13 日起，HSK 从原来的 1~6 级改为“三等九级”的 HSK 3.0。华东师大的分班说明同时对照《国际中文教育中文水平等级标准》与 HSK 3.0 等级，把 11 个等级换算过去，也就是说分班不会只按旧版 HSK 成绩单来切。"),
            ("list", [
                "**语合项目不看 HSK**：申请材料里没有 HSK 成绩，入学后由线上分班考试定级。",
                "**预科看 HSK 4 级 180**：FIFP 的申请条件明确要求，中文授课本科方向必须达到。",
                "**已在备考的人**：先确认自己报的是哪一套考试、哪一级；12 月 13 日这一场的报名在 12 月 3 日午夜截止。",
            ]),
            ("note", "如果打算 2027 年 9 月读本科，语言之外还要 CSCA 成绩。预科班把数学、物理与 CSCA 一起安排，纯语合项目不涉及这部分。"),
        ]},
        {"id": "notes", "label": "NOTES", "h": "报名前先确认这五件事", "body": [
            ("list", [
                "**12 月 25 日 20:00 是硬截止。** 只剩两周多，护照、毕业证明、照片三样要先备齐。",
                "**先定课型再报名。** 标准 12,000 元、强化 16,000 元、商务 18,000 元、四月入学 10,000 元，一个报名期只能报一个。",
                "**缴费才有宿舍资格。** 1 月 14 日前缴清学费，随后按邮件通知预约 12 月下旬起的首批房间。",
                "**要读本科选预科。** FIFP 30,000 元、HSK 4 级 180 分，同时准备 CSCA 数学与物理。",
                "**退费看签证注销。** 3 月 1 日之前放弃并注销签证才全额退；开学两周内退 70%；申请费不退。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "schedule", "label": "SCHEDULE", "h": "Dates — apply by 25 December, pay by 14 January", "body": [
            ("table", {"head": ["Stage", "When", "Notes"], "rows": [
                ["Materials deadline", "**25 December 2026, 20:00**", "Beijing time · complete uploads only · 21:00 Korean time"],
                ["Intensive placement notice", "From 28 December 2026", "Admitted students are emailed in batches for the level survey and online test"],
                ["Tuition deadline", "**14 January 2027, 20:00**", "Dormitory booking opens only after payment"],
                ["Standard placement notice", "18 January 2027", "Level survey and online placement test by email"],
                ["First dormitory booking", "From late December 2026", "First come, first served; details by email"],
                ["Registration week", "**From 1 March 2027**", "Enter China for the date the school sets; do not arrive far too early"],
                ["Classes start", "**8 March 2027**", "Monday start; one period is 45 minutes"],
                ["Term ends", "**18 June 2027**", "16 weeks including the registration week"],
            ]}),
            ("note", "Twenty days separate the application and the payment, and both the admission notice and the payment instructions arrive in between. Applying with an email you rarely check is the usual way to end up admitted and unpaid."),
        ]},
        {"id": "programme", "label": "PROGRAMME", "h": "Standard or intensive — nine periods apart", "body": [
            ("p", "Both courses run in the same term at the same campus; they differ in weekly hours and how finely they divide levels. Standard Chinese has 11 levels, so there is a place from zero to advanced. The intensive course has five levels, moves faster, and each level needs eight students to open."),
            ("table", {"head": ["Course", "Periods a week", "Levels", "Tuition", "Class hours"], "rows": [
                ["Standard Chinese", "20", "11 levels", "¥12,000 a semester", "Beginners: Mon–Fri 13:30–15:00 and 15:15–16:45; others: Mon–Fri 8:30–10:00 and 10:15–11:45"],
                ["Intensive Chinese", "29", "Five levels (zero, elementary, intermediate, upper-intermediate, advanced)", "¥16,000 a semester", "Mornings Mon–Fri 8:30–11:45; afternoons Mon, Tue, Thu 13:15–15:45"],
                ["Business Chinese", "29", "Intermediate, upper-intermediate, advanced (HSK 3 or above)", "¥18,000 a semester", "Same as the intensive timetable"],
                ["Standard Chinese, April entry", "20", "Beginners only", "¥10,000 a semester", "Register 1 April, classes 6 April to 18 June 2027 (12 weeks)"],
            ]}),
            ("list", [
                "**Standard suits** first-time learners who want an even foundation, or those fitting study around other plans. Beginner classes run in the afternoon.",
                "**Intensive suits** those with some Chinese who want to move faster in the same 16 weeks. Each level opens with eight students; a level below that may not run.",
                "**Business Chinese suits** those at HSK 3 or above who want Chinese for business and trade.",
                "**The April entry** is for absolute beginners only: registration 1 April, classes from 6 April to 18 June, 12 weeks, ¥10,000. It is the other way into the same school for beginners who miss 25 December.",
            ]),
            ("note", "One application period allows one course. The ¥4,000 difference between standard and intensive buys nine extra periods a week for 16 weeks — decide how much time you can give each week before choosing."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition and the rest of the bill", "body": [
            ("table", {"head": ["Item", "Amount", "Notes"], "rows": [
                ["Application fee", "¥800", "Not refunded whether admitted or not"],
                ["Standard Chinese tuition", "¥12,000 a semester", "Textbooks excluded"],
                ["Intensive Chinese tuition", "¥16,000 a semester", "Textbooks excluded"],
                ["Business Chinese tuition", "¥18,000 a semester", "Textbooks excluded"],
                ["Textbooks", "Bought from the class list", "Basic Chinese 40 Lessons, Developing Chinese, Newspaper Express, China Through Microfilms and others"],
                ["Accommodation", "Separate", "On-campus: booking from late December, only after tuition is paid, first come first served"],
                ["Insurance", "Per school rules", "Hold compliant insurance or buy the comprehensive medical insurance for foreigners"],
                ["Cultural trip", "Charged separately", "Once a semester, voluntary, with the school covering part of the travel agency cost"],
            ]}),
            ("note", "Standard Chinese costs about ¥12,800 in the first semester with the application fee, the intensive course about ¥16,800, before textbooks and housing. Tuition can be paid online in the system or by transfer to Bank of China Shanghai (SWIFT BKCHCNBJ300, account name East China Normal University), with the receipt uploaded afterwards."),
        ]},
        {"id": "refund", "label": "REFUND", "h": "Refunds and switching courses", "body": [
            ("list", [
                "**On or before 1 March 2027**: if you withdraw for personal reasons and complete the visa cancellation, tuition is refunded in full.",
                "**Within two weeks of the term starting**: withdrawal or discontinuation with the visa formalities completed brings a 70% refund.",
                "**More than two weeks after the start**: withdrawal brings no refund.",
                "**Application fee**: the ¥800 is not refunded either way.",
                "**Switching**: in the first semester you cannot move to another Chinese course; apply again after the term ends.",
            ]),
            ("note", "Refunds are calculated in renminbi and paid to a Bank of China account; someone else may receive it if you have no Chinese card. Visa cancellation is a condition of the full refund — a withdrawal request without it is treated as the 70% or no-refund case."),
        ]},
        {"id": "fifp", "label": "FIFP", "h": "The FIFP foundation year — the route to a degree", "body": [
            ("p", "The Fabridge International Foundation Program (FIFP) is ECNU's preparatory year for international students heading for a Chinese undergraduate degree, taught jointly with the Amber Education group. Completing it and meeting the conditions brings priority recommendation to an ECNU undergraduate programme, and students may also apply elsewhere. The spring 2027 entry registers on 19 February, runs from 22 February to 18 June, and costs ¥30,000 in tuition plus an ¥800 application fee."),
            ("list", [
                "**Language entry**: HSK level 4 at 180 or above for a Chinese-taught degree; IELTS 6.0, TOEFL 85 or Cambridge English B2 or above for non-native speakers heading for an English-taught degree.",
                "**Three strands**: Chinese (comprehensive Chinese, HSK preparation, academic Chinese), academic subjects (mathematics and physics, matching CSCA) and general education (China today, traditional sport), plus cultural visits and company trips.",
                "**Teaching language**: Chinese and general courses are bilingual, mathematics and physics are taught in English.",
                "**Where**: Shanghai Thomas School and ECNU; accommodation at Thomas School or off campus, the latter for students aged 18 and over.",
                "**Five documents**: passport data page valid beyond 15 July 2027, senior high school diploma or expected-graduation certificate, full high school transcripts, HSK level 4 at 180, and an IELTS, TOEFL or AST English report (one of the three).",
                "**Deadlines**: materials on 25 December 2026, tuition on 14 January 2027. Insurance must comply or be bought on the comprehensive plan at ¥400 for six months.",
            ]),
            ("note", "The language centre and the foundation year are different things: the language programmes build Chinese and HSK, the foundation year builds the ability to study a subject in Chinese and prepares CSCA mathematics and physics. Heading for a degree, take the FIFP; wanting only the language, take standard or intensive."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Six documents", "body": [
            ("p", "Documents are uploaded at lxsapply.ecnu.edu.cn in Chinese or English, with notarised translations where the original is in another language. Originals are brought for checking at registration."),
            ("ol", [
                "Passport copy — valid for the whole study period; passport details cannot normally be updated before registration.",
                "A digital passport-style photograph, used for the campus card.",
                "Certificate of enrolment, or a senior high school diploma or equivalent — in Chinese or English.",
                "Certificate of enrolment or transcripts for anyone currently studying in China; a completion certificate follows later.",
                "Copy of the Chinese visa page, if held.",
                "Guardian guarantee letter — required for applicants aged 16 to 18 at entry, with the guardian a Chinese or foreign national resident in China.",
            ]),
            ("note", "Passport validity is the usual snag on short programmes. A term that ends on 18 June against a passport with a few months left cannot be fixed before registration, so the passport has to be renewed and the file updated."),
        ]},
        {"id": "visa", "label": "VISA", "h": "Visa and accommodation", "body": [
            ("list", [
                "**Visa type**: X2 for a one-semester language course, X1 for a year or more.",
                "**Documents**: once admitted and paid, the school emails the electronic admission notice and the JW202 (or JW201/DQ) form to print and take to a Chinese embassy or consulate.",
                "**Allow time**: visa processing takes weeks; keep two to three weeks free in the travel plan.",
                "**Entry**: arrive for the registration date the school sets. Arriving far too early leaves the visa short at the end of term.",
                "**Accommodation**: first booking opens in late December, open only to those who have paid tuition, and rooms go first come, first served.",
                "**Off campus**: allowed, with accommodation registered within 24 hours of entry; the school explains the procedure first.",
            ]),
            ("note", "Language students are not assigned a room automatically — housing is booked individually. The order cannot be reversed: pay first for the right to book, then book when the email arrives."),
        ]},
        {"id": "recent", "label": "HSK 3.0", "h": "HSK 3.0 and how placement works", "body": [
            ("p", "From 13 December 2026 HSK moves from the old six levels to HSK 3.0, three bands and nine levels. ECNU's placement notes map its 11 course levels to both the Chinese Proficiency Grading Standards and the HSK 3.0 levels, so placement is not decided on an old-format HSK report alone."),
            ("list", [
                "**The language programmes do not ask for HSK**: there is no HSK document in the file, and placement follows the online test.",
                "**The FIFP does**: HSK level 4 at 180 is a stated condition for the Chinese-taught degree route.",
                "**Already preparing**: confirm which test and level you are sitting — registration for the 13 December session closed at midnight on 3 December.",
            ]),
            ("note", "For a September 2027 undergraduate place, a CSCA score is needed beyond the language. The foundation year builds mathematics, physics and CSCA in; the pure language course does not."),
        ]},
        {"id": "notes", "label": "NOTES", "h": "Five things to settle before applying", "body": [
            ("list", [
                "**25 December at 20:00 is hard.** A little over two weeks away — have the passport, diploma and photograph ready first.",
                "**Choose the course before applying.** Standard ¥12,000, intensive ¥16,000, business ¥18,000, April entry ¥10,000, and one course per intake.",
                "**Only paid students can book a room.** Pay tuition by 14 January, then book the first rooms from late December when the email arrives.",
                "**Heading for a degree, take the FIFP.** ¥30,000, HSK level 4 at 180, with CSCA mathematics and physics prepared alongside.",
                "**Refunds turn on visa cancellation.** Withdraw before 1 March with the visa cancelled for a full refund, 70% within two weeks of the start, and the application fee never.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "2027 春季华东师范大学汉语进修简章（韩语版）", "label_en": "2027 spring ECNU Chinese programme guide (Korean)", "url": "https://cafe.daum.net/nihaoabroad/7jVm/125"},
        {"kind": "official", "label_zh": "标准中文项目（2027 春季）", "label_en": "Standard Chinese programme, spring 2027", "url": "https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_standard_chinese_language_program/list.htm"},
        {"kind": "official", "label_zh": "强化汉语项目（2027 春季）", "label_en": "Intensive Chinese programme, spring 2027", "url": "https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_intensive_chinese_language_program/list.htm"},
        {"kind": "official", "label_zh": "商务汉语项目（2027 春季）", "label_en": "Business Chinese programme, spring 2027", "url": "https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_business_chinese_language_program/list.htm"},
        {"kind": "official", "label_zh": "标准中文项目（四月入学）", "label_en": "Standard Chinese, April entry", "url": "https://lxs.ecnu.edu.cn/cn_admission_chinese_language_programs_standard_chinese_language_program_enrollment_in_april/list.htm"},
        {"kind": "official", "label_zh": "极峰预科项目（FIFP）", "label_en": "Fabridge International Foundation Program", "url": "https://lxs.ecnu.edu.cn/cn_admission_visiting_programs_FIFP/list.htm"},
        {"kind": "official", "label_zh": "HSK 3.0 正式开考公告（2026. 12. 13）", "label_en": "HSK 3.0 launch announcement (13 Dec 2026)", "note_zh": "汉语考试服务机构公告", "note_en": "Testing authority announcement", "url": "https://admin.chinesetest.cn/gonewcontent.do?id=51336724"},
    ],
},

]
