# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 과정 3종 : 2026-12-07 새벽 다음 카페 공개 발행분

- 华中科技大学 2027 봄학기 중국어 어학연수 (카페 7jVm/124, 12-07 00:21)
- 上海宋庆龄学校 国际部 2027-2028 (카페 Oul4/245, 12-07 00:30)
- 清华附中国际部 THIS 2027-2028 (카페 Oul4/244, 12-07 00:26)

카페 글과 학교 공식 요강을 대조해 확인된 값만 실었다.
공식 원문:
- HUST 2027 Application Guide for Chinese Language Programs
  https://iso.hust.edu.cn/info/1194/5129.htm (2026-10-09)
  → 가을학기 종강일이 영문 2028.01.15 / 중문 2028.01.31로 달라 종강일은 쓰지 않았다.
- 上海宋庆龄学校 국제부 2027-2028 입학 안내
  https://scls.org.cn/primary-school-admid · 学杂费 https://scls.org.cn/tuition-fees
- 清华附中国际部 2027-2028 입학 안내 https://this.edu.cn/
"""

PAGES = [

# ────────────────────────────────────────────── 华中科技大学 汉语进修
{
    "slug": "hust-language",
    "cat": "course",
    "order": 4,
    "ko_url": "https://cafe.daum.net/nihaoabroad/7jVm/124",
    "checked": "2026. 12. 07",
    "title_zh": "华中科技大学 2027 春季汉语进修招生简章（一学期 · 8,000 元）",
    "title_en": "Huazhong University of Science and Technology 2027 spring Chinese language programme",
    "crumb_zh": "华中科技大学 汉语进修",
    "crumb_en": "Huazhong University of Science and Technology (Chinese language)",
    "eyebrow_zh": "2027 春季 / 12.31 申请截止 / 3.1 开课",
    "eyebrow_en": "SPRING 2027 / APPLY BY 31 DEC / STARTS 1 MAR",
    "h1_zh": "华中科技大学 汉语进修",
    "h1_en": "Chinese language programme at Huazhong University of Science and Technology",
    "sub_zh": "Huazhong University of Science and Technology · 武汉 · 一学期 8,000 元",
    "sub_en": "Wuhan · one semester ¥8,000",
    "desc_zh": "华中科技大学 2027 年春季汉语进修：2026 年 10 月 15 日至 12 月 31 日申请，2027 年 3 月 1 日开课至 7 月 15 日，学费 8,000 元/学期，A~F 六个等级，无需 HSK。",
    "desc_en": "HUST's spring 2027 Chinese language programme: apply 15 October to 31 December 2026, classes from 1 March to 15 July 2027, tuition ¥8,000 a semester across six levels A to F, with no HSK requirement.",
    "lead_zh": "华中科技大学是教育部直属的 211、985、“双一流”综合大学，位于武汉，被称为“森林大学”。2027 年春季汉语进修申请期为 2026 年 10 月 15 日至 12 月 31 日，2027 年 3 月 1 日开课、7 月 15 日结课，学费 8,000 元/学期（一学年 16,000 元）。按入学分级从 A 班到 F 班共 6 个等级，不需要 HSK 成绩；另有“3+3”（汉语 3 个月＋企业实习 3 个月）项目，学费 5,500 元/学期。",
    "lead_en": "Huazhong University of Science and Technology is a Ministry of Education university in Wuhan with 211, 985 and Double First-Class status, known as the forest campus. Its spring 2027 Chinese programme takes applications from 15 October to 31 December 2026, runs from 1 March to 15 July 2027, and costs ¥8,000 a semester (¥16,000 a year). Placement covers six levels, A to F, and no HSK score is needed; a separate 3+3 programme pairs three months of Chinese with three months of company internship at ¥5,500 a semester.",
    "tags_zh": ["申请 2026.10.15 ~ 12.31", "2027.03.01 开课 · 07.15 结课", "学费 8,000 元/学期"],
    "tags_en": ["Apply 15 Oct – 31 Dec 2026", "Classes 1 Mar – 15 Jul 2027", "¥8,000 a semester"],
    "facts_zh": [
        ("春季申请", "2026. 10. 15 ~ 2026. 12. 31"),
        ("春季上课", "2027. 03. 01 ~ 2027. 07. 15"),
        ("秋季申请", "2026. 10. 15 ~ 2027. 06. 30"),
        ("学费", "8,000 元/学期 · 16,000 元/学年"),
        ("“3+3”项目", "5,500 元/学期（汉语 3 个月＋企业实习 3 个月）"),
        ("报名费", "800 元（不退还）"),
        ("医疗保险", "500 元/学期 · 1,000 元/学年"),
        ("住宿费", "700 ~ 1,400 元/月（每人）"),
        ("等级", "A~F 六个等级（初级 A、B／中级 C、D／高级 E、F）"),
        ("申请资格", "16 ~ 35 周岁（以 2027. 09. 01 为准）· 高中毕业以上"),
        ("HSK", "无需（入学后分级测试分班）"),
        ("资金证明", "3,000 美元以上"),
    ],
    "facts_en": [
        ("Spring application", "15 October – 31 December 2026"),
        ("Spring term", "1 March – 15 July 2027"),
        ("Autumn application", "15 October 2026 – 30 June 2027"),
        ("Tuition", "¥8,000 a semester · ¥16,000 a year"),
        ("3+3 programme", "¥5,500 a semester (three months of Chinese plus three months of internship)"),
        ("Application fee", "¥800, non-refundable"),
        ("Insurance", "¥500 a semester · ¥1,000 a year"),
        ("Housing", "¥700–1,400 a month a person"),
        ("Levels", "Six, A to F (elementary A–B, intermediate C–D, advanced E–F)"),
        ("Eligibility", "16–35 as of 1 September 2027; high school graduation or above"),
        ("HSK", "Not required; placement follows a level check after arrival"),
        ("Financial proof", "Funds of at least US$3,000"),
    ],
    "secs_zh": [
        {"id": "schedule", "label": "SCHEDULE", "h": "日程", "body": [
            ("table", {"head": ["学期", "上课时间", "申请时间"], "rows": [
                ["2027 春季", "**2027. 03. 01 ~ 2027. 07. 15**", "**2026. 10. 15 ~ 2026. 12. 31**"],
                ["2027 秋季", "2027. 09. 01 开课", "2026. 10. 15 ~ 2027. 06. 30"],
            ]}),
            ("note", "申请以在线申请表提交并缴纳 800 元报名费为完成；只上传材料不缴费的申请不予受理。12 月 31 日之后申请春季学期，只能改报 9 月学期。"),
        ]},
        {"id": "program", "label": "PROGRAM", "h": "课程构成", "body": [
            ("p", "长期汉语进修分一学期与一学年两种，按汉语水平分入门至高级 6 个层级。核心课程是综合汉语，配合汉语听力、口语、阅读、写作，听说读写在同一学期里一起训练。"),
            ("table", {"head": ["等级", "内容"], "rows": [
                ["初级 A、B", "从发音、汉字、基础句型开始，学到日常会话"],
                ["中级 C、D", "加长句子，听说读写一起训练"],
                ["高级 E、F", "用新闻、讲座、讨论等真实语料扩大表达范围"],
            ]}),
            ("p", "课程内还按项目安排太极拳、书法、中国画、剪纸、中国美食等文化活动。学完后想继续读一学年，可以在同一申请期内报秋季学期。"),
        ]},
        {"id": "threeplus", "label": "3+3", "h": "“3+3” 汉语＋企业实习", "body": [
            ("p", "“3+3”项目把 3 个月在校汉语学习与 3 个月中国企业实习结合。在校阶段学习基础综合汉语、商务汉语、汉语视听说、中国概况等，之后进入企业实习。学费 5,500 元/学期，低于正规汉语进修。"),
            ("note", "申请时须另交个人简历与工作、实习经历证明；适合想同时积累中国职场经历、已有一定汉语基础的学生。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请资格", "body": [
            ("list", [
                "持有效外国护照的非中国籍公民。",
                "**以 2027 年 9 月 1 日为准，16 ~ 35 周岁**。",
                "高中毕业或同等学历；应届毕业生先交预毕业证明，注册时补交正式证书。",
                "无犯罪记录，身心健康，成绩与品行良好。",
                "遵守中国法律与校规，对中国持友好态度。",
                "未满 18 周岁者须指定在华法定监护人，并提交经签名、公证的委托文件。",
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "申请材料 9 项", "body": [
            ("ol", [
                "护照信息页扫描件。",
                "最高学历证明，或在读证明。",
                "最高学历阶段成绩单。",
                "《外国人体格检查表》；已在中国的申请者可交健康证明或有效居留许可代替。",
                "无犯罪记录证明（当地警察机关等出具）。",
                "**3,000 美元以上**资金证明或银行余额证明；奖学金申请者上传奖学金申请表。",
                "未满 18 周岁者：在华法定监护人指定签名、公证文件。",
                "“3+3”项目申请者：个人简历与工作、实习证明。",
                "短期项目申请者：与项目负责老师联系后按指导提交。",
            ]),
            ("note", "非中英文文件须附公证翻译；扫描不清晰或内容缺失的申请不予受理。体格检查表与无犯罪记录证明发放机构与有效期各不相同，建议最先办理。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "费用与住宿", "body": [
            ("table", {"head": ["项目", "标准"], "rows": [
                ["长期汉语进修", "8,000 元/学期 · 16,000 元/学年"],
                ["“3+3”项目", "5,500 元/学期"],
                ["短期项目（汉语＋传统体育／汉语＋中国城镇化）", "3,000 元（约 2 周）"],
                ["报名费", "800 元（不退）"],
                ["医疗保险", "500 元/学期 · 1,000 元/学年"],
                ["住宿费", "700 ~ 1,400 元/月（每人，按房型与设施）"],
            ]}),
            ("p", "报名费可用中国银联、支付宝、微信支付或国际卡（VISA、MasterCard）在线支付。学费、住宿费、保险费在录取后按通知分别缴纳。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "奖学金", "body": [
            ("p", "学校建议汉语进修生申请国际中文教师奖学金（International Chinese Language Teachers Scholarship），面向学习汉语与中国文化、或计划从事中文教育的学生。"),
            ("note", "奖学金须在入学申请之外，另行走中外语言交流合作中心的申请程序，招募时间与条件每年公告。资金证明环节，奖学金申请者上传奖学金申请表代替存款证明。"),
        ]},
        {"id": "notes", "label": "NOTES", "h": "需要留意的地方", "body": [
            ("list", [
                "**12 月 31 日是春季学期最后一天。** 年末体检、证明发放与公证都会变慢，建议 12 月中旬前把材料办完。",
                "**年龄 16 至 35 周岁**；未满 18 岁要办在华监护人公证，时间要留足。",
                "**办理顺序**：先办体格检查表与无犯罪记录证明，其余材料在等待期间准备。",
                "**报名费不缴等于没申请。** 上传完材料后要完成 800 元缴费。",
                "**“3+3”学费更低但需简历与经历证明**，且需要一定汉语基础。",
                "**秋季学期申请开到 2027 年 6 月 30 日**，错过春季可转秋季，不必等一年。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "schedule", "label": "SCHEDULE", "h": "Dates", "body": [
            ("table", {"head": ["Term", "Classes", "Application"], "rows": [
                ["Spring 2027", "**1 March – 15 July 2027**", "**15 October – 31 December 2026**"],
                ["Autumn 2027", "Starts 1 September 2027", "15 October 2026 – 30 June 2027"],
            ]}),
            ("note", "An application is complete only when the online form is filed and the ¥800 fee is paid; uploads alone are not processed. After 31 December the spring intake is closed and the September term is the next option."),
        ]},
        {"id": "program", "label": "PROGRAM", "h": "How the course runs", "body": [
            ("p", "The long-term programme runs one semester or one academic year across six levels from elementary to advanced. Comprehensive Chinese is the core, with listening, speaking, reading and writing practised together through the semester."),
            ("table", {"head": ["Level", "Content"], "rows": [
                ["Elementary A–B", "Pronunciation, characters and basic patterns through to everyday conversation"],
                ["Intermediate C–D", "Longer sentences, with listening, reading and writing trained together"],
                ["Advanced E–F", "Newspapers, lectures and debate material to widen expression"],
            ]}),
            ("p", "Cultural activities such as Tai Chi, calligraphy, Chinese painting, paper-cutting and cooking are arranged within the programme. To continue for a full year, apply for the autumn term in the same window."),
        ]},
        {"id": "threeplus", "label": "3+3", "h": "The 3+3 programme", "body": [
            ("p", "The 3+3 programme pairs three months of Chinese on campus with three months of internship at a Chinese company. Coursework covers elementary comprehensive Chinese, business Chinese, Chinese viewing, listening and speaking, and an overview of China, before the internship. Tuition is ¥5,500 a semester, below the regular programme."),
            ("note", "Applicants add a CV and proof of work or internship experience. It suits students with some Chinese who want workplace experience in China."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Who can apply", "body": [
            ("list", [
                "A non-Chinese citizen with a valid foreign passport.",
                "**16 to 35 years old as of 1 September 2027.**",
                "High school graduation or equivalent; final-year students file an expected graduation certificate and bring the diploma at registration.",
                "No criminal record, good physical and mental health, sound academic standing and conduct.",
                "Observance of Chinese law and university rules, with a friendly attitude to China.",
                "Applicants under 18 appoint a legal guardian in China and file a signed, notarised authorisation.",
            ]),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Documents (9)", "body": [
            ("ol", [
                "A scan of the passport data page.",
                "The highest qualification certificate, or proof of current enrolment.",
                "Transcripts for the highest stage of study.",
                "The Foreigner Physical Examination Form; applicants already in China may submit a health certificate or valid residence permit instead.",
                "A police record certificate from the local police or equivalent authority.",
                "**Proof of funds of at least US$3,000**, or a bank statement; scholarship applicants upload the scholarship form instead.",
                "Applicants under 18: the notarised guardian appointment signed in China.",
                "3+3 applicants: a CV and proof of work or internship experience.",
                "Short-term applicants: documents advised by the programme officer after contact.",
            ]),
            ("note", "Documents in other languages need a notarised translation, and unclear or incomplete scans are refused. The medical form and police certificate have different issuers and validity periods — start them first."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Costs and housing", "body": [
            ("table", {"head": ["Item", "Amount"], "rows": [
                ["Long-term Chinese programme", "¥8,000 a semester · ¥16,000 a year"],
                ["3+3 programme", "¥5,500 a semester"],
                ["Short courses (Chinese plus traditional sports, or Chinese plus urbanisation)", "¥3,000 for about two weeks"],
                ["Application fee", "¥800, non-refundable"],
                ["Medical insurance", "¥500 a semester · ¥1,000 a year"],
                ["Accommodation", "¥700–1,400 a month a person, by room type and facilities"],
            ]}),
            ("p", "The fee can be paid online by China UnionPay card, Alipay, WeChat Pay or an international card (VISA, MasterCard). Tuition, housing and insurance are paid separately after admission, as instructed."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Scholarships", "body": [
            ("p", "The university encourages Chinese language students to apply for the International Chinese Language Teachers Scholarship, aimed at students learning Chinese and Chinese culture or planning a career in Chinese teaching."),
            ("note", "The scholarship is filed separately through the Center for Language Education and Cooperation, with annual notice of timing and terms. In the financial-proof step, scholarship applicants upload the scholarship form in place of a bank statement."),
        ]},
        {"id": "notes", "label": "NOTES", "h": "What to watch", "body": [
            ("list", [
                "**31 December is the last day for spring.** Year-end medical checks, certificates and notarisation all slow down, so aim to finish by mid-December.",
                "**The age range is 16 to 35.** Under 18 requires a notarised guardian in China — allow time.",
                "**Order of work**: start the medical form and police certificate first, and prepare the rest while waiting.",
                "**No fee means no application.** The ¥800 payment completes the file.",
                "**The 3+3 programme costs less but needs a CV and experience proof**, and some Chinese ability.",
                "**Autumn applications stay open until 30 June 2027**, so a missed spring does not cost a full year.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "2027 华中科技大学汉语进修简章全文（韩语版）", "label_en": "Full 2027 HUST Chinese language guide (Korean)", "url": "https://cafe.daum.net/nihaoabroad/7jVm/124"},
        {"kind": "official", "label_zh": "2027 华中科技大学国际学生汉语进修生招生简章", "label_en": "HUST 2027 Chinese language programme guide", "url": "https://iso.hust.edu.cn/info/1194/5129.htm"},
        {"kind": "official", "label_zh": "华中科技大学国际学生在线申请系统", "label_en": "HUST online application system", "url": "http://admission.hust.edu.cn/"},
    ],
},

# ────────────────────────────────────────────── 上海宋庆龄学校 国际部
{
    "slug": "scls-intl",
    "cat": "course",
    "order": 6,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul4/245",
    "checked": "2026. 12. 07",
    "title_zh": "上海宋庆龄学校 国际部 2027-2028 招生简章（1~12 年级）",
    "title_en": "Shanghai Soong Ching Ling School, International Division — 2027-28 admissions (Grades 1–12)",
    "crumb_zh": "上海宋庆龄学校 国际部",
    "crumb_en": "Shanghai Soong Ching Ling School (International Division)",
    "eyebrow_zh": "2027-2028 / 1~12 年级 / 一年级 2027.03.01 截止",
    "eyebrow_en": "2027-28 / GRADES 1–12 / GRADE 1 CLOSES 1 MAR 2027",
    "h1_zh": "上海宋庆龄学校 国际部",
    "h1_en": "Shanghai Soong Ching Ling School, International Division",
    "sub_zh": "上海 · 青浦区 · 1~12 年级 · 外籍人员子女学校",
    "sub_en": "Qingpu, Shanghai · Grades 1–12 · school for children of foreign nationals",
    "desc_zh": "上海宋庆龄学校国际部 2027-2028 学年：1~12 年级，学费 15~21 万元/年，一年级集体招生 2027 年 3 月 1 日截止，须满足上海市教委四类家庭条件之一，申请费 1,000 元。",
    "desc_en": "Soong Ching Ling School's International Division for 2027-28: Grades 1–12, tuition ¥150,000–210,000 a year, the Grade 1 group admission closes 1 March 2027, one of four Shanghai Education Commission family categories is required, and the application fee is ¥1,000.",
    "lead_zh": "上海宋庆龄学校坐落于青浦区，国际部是面向外籍人员子女的 12 年一贯制学校，1 至 12 年级都招收外国国籍与港澳台学生。一年级新生通过集体招生活动录取，报名截止 2027 年 3 月 1 日；2 至 12 年级按学期插班申请，一学期只能报名一次。学费 1~5 年级 15 万元、6~8 年级 19 万元、9~12 年级 21 万元，申请费每人每学期 1,000 元。资格首先看父母在上海的居留与工作形态，而不是学生成绩。",
    "lead_en": "Soong Ching Ling School sits in Qingpu, and its International Division is a twelve-year school for the children of foreign nationals, taking foreign and Hong Kong, Macao and Taiwan students from Grade 1 to Grade 12. Grade 1 entry runs through a group admission activity closing on 1 March 2027; Grades 2 to 12 apply as transfers once a semester. Tuition is ¥150,000 in Grades 1–5, ¥190,000 in 6–8 and ¥210,000 in 9–12, with a ¥1,000 application fee per applicant per semester. Eligibility turns first on the parents' residence and employment in Shanghai, not on the child's results.",
    "tags_zh": ["一年级 2027.03.01 截止", "学费 15 万~21 万元/年", "须满足市教委四类条件之一"],
    "tags_en": ["Grade 1 closes 1 Mar 2027", "¥150,000–210,000 a year", "One of four municipal categories required"],
    "facts_zh": [
        ("招生年级", "1 ~ 12 年级（小学 1~5 · 初中 6~8 · 高中 9~12）"),
        ("一年级申请截止", "2027. 03. 01（集体招生活动）"),
        ("2~12 年级", "按学期插班，一学期只能报名一次"),
        ("申请费", "1,000 元/申请者·学期（不退还）"),
        ("学费", "1~5 年级 150,000 元/年 · 6~8 年级 190,000 元/年 · 9~12 年级 210,000 元/年"),
        ("活动费", "300 元/学期（按实际支出结算，多退少补）"),
        ("餐费", "1~4 年级 38 元/天（含两次点心与午餐）· 5~12 年级自选餐"),
        ("校车", "6 公里以内 1,000 元/月 · 6 公里以外 1,200 元/月"),
        ("资格", "上海市教委外籍人员子女学校四类家庭之一"),
        ("1、6、9 年级", "接受录取时缴纳学费 20% 留位费"),
        ("地址", "上海市青浦区赵巷业辉路 2 号"),
        ("开放日", "中学 2026.11.22 · 2027.03.27 / 小学 2026.11.26 · 2026.12.16"),
    ],
    "facts_en": [
        ("Grades", "1–12 (primary 1–5, middle 6–8, high 9–12)"),
        ("Grade 1 deadline", "1 March 2027 for the group admission activity"),
        ("Grades 2–12", "Transfer entry each semester; one application a semester"),
        ("Application fee", "¥1,000 per applicant per semester, non-refundable"),
        ("Tuition", "Grades 1–5 ¥150,000 a year · 6–8 ¥190,000 · 9–12 ¥210,000"),
        ("Activity fee", "¥300 a semester, settled against actual cost with the balance refunded"),
        ("Meals", "Grades 1–4 ¥38 a day (morning snack, lunch, afternoon snack); Grades 5–12 optional meal plan"),
        ("School bus", "¥1,000 a month within 6 km · ¥1,200 beyond"),
        ("Eligibility", "One of the four Shanghai Education Commission categories for schools of foreign nationals"),
        ("Grades 1, 6 and 9", "A 20% tuition prepayment secures the place on accepting the offer"),
        ("Address", "No. 2 Yehui Road, Zhaoxiang, Qingpu District, Shanghai"),
        ("Open days", "Middle 22 Nov 2026 and 27 Mar 2027; primary 26 Nov and 16 Dec 2026"),
    ],
    "secs_zh": [
        {"id": "overview", "label": "OVERVIEW", "h": "招生概况", "body": [
            ("p", "上海宋庆龄学校是为纪念宋庆龄先生而建的 12 年一贯制学校，同时运营中国部与国际部。国际部按上海市教委规定的外籍人员子女学校口径招生，1 至 12 年级接收外国国籍学生和港澳台学生，校址在青浦区赵巷业辉路 2 号。"),
            ("table", {"head": ["阶段", "年级"], "rows": [
                ["小学", "1 ~ 5 年级"],
                ["初中", "6 ~ 8 年级"],
                ["高中", "9 ~ 12 年级"],
            ]}),
            ("note", "一年级新生通过集体招生活动录取，报名截止 2027 年 3 月 1 日；2 至 12 年级以学期中插班方式申请，一学期只能报名一次，一年级也只能参加一次集体招生。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请资格 — 市教委四类", "body": [
            ("p", "上海市教委把外籍人员子女学校的申请家庭分为四类，必须完整满足其中一类，各类所需材料不同，不能跨类拼凑。"),
            ("table", {"head": ["类别", "条件"], "rows": [
                ["1", "父母一方持境外有效护照，并拥有在上海的合法工作签证（外国人工作许可证）"],
                ["2", "港澳台永久居民，并在上海工作"],
                ["3", "父母为中国公民，孩子持有效境外出生证明"],
                ["4", "持中国护照、全家均获国外永久居留权，回沪工作居住（需上海市教委批文）"],
            ]}),
            ("p", "韩国家庭最常适用的是第 1 类：父母一方须在上海持就业签证并实际工作，因此只送孩子来的早期留学无法申请。父母国籍不同时可以选择有利的一类，但所选类别的要求必须全部具备。"),
            ("note", "目前居住在海外、尚未搬来上海的家庭，必须在孩子开始就读前 60 天内提供居留许可与在沪居住证明。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "提交材料", "body": [
            ("p", "材料全部在线申请时上传，按所选类别提交完整一套。"),
            ("list", [
                "**所有类别共同**：学生与父母双方的护照、签证（港澳台另交永久身份证与大陆往来通行证）；父母一方在职证明原件（公司抬头纸，含姓名、出生日期、职位、聘用期限、公司注册名称、地址、电话、部门负责人签名与公章）；父母一方营业执照副本复印件（加盖公章）；在沪居住证明（户口本、房产证或房屋租赁合同）；父母子女亲属关系证明（户口本或出生证明）。",
                "**类别 1 追加**：父母一方的外国人居留许可复印件、外国人工作许可证。",
                "**类别 3 追加**：孩子的海外出生证明及经公证的翻译件。",
                "**类别 4 追加**：上海市教委批文。",
                "**再婚家庭**：无抚养方生父（母）同意继父母抚养的承诺书原件。",
                "**插班申请者**：近两年在读学校成绩报告单，以及班主任教师推荐信（模板可在学校官网下载，由原校老师直接发至招生办）。",
            ]),
            ("note", "一年级新生不需要成绩单与推荐信。在职证明若缺少聘用期限、职位、公司注册名称与地址、电话、负责人签名或公章中的任何一项，会被退回。"),
        ]},
        {"id": "process", "label": "PROCESS", "h": "报名流程", "body": [
            ("table", {"head": ["步骤", "内容"], "rows": [
                ["1", "在线申请 — 在学校官网“招生信息 → 国际部”注册账号，填写申请表并上传材料"],
                ["2", "缴纳申请费 — 1,000 元/申请者·学期，保留缴费凭证"],
                ["3", "申请确认与评估 — 材料与费用核实后，招生办公室以邮件通知评估安排"],
                ["4", "招生委员会审核 — 综合评估结果与全部申请材料作出决定"],
            ]}),
            ("p", "结果分为录取、等待名单、未录取三种。一年级、六年级、九年级新生在办理入学手续时须缴纳学费 20% 的留位费，逾期未缴名额转给其他学生。"),
        ]},
        {"id": "placement", "label": "PLACEMENT", "h": "年级对应 — 按出生日期", "body": [
            ("p", "2027-2028 学年各年级按出生日期对应，与韩国学制可能相差一个学期，申请前先确认孩子出生日期落在哪一年级。"),
            ("table", {"head": ["年级", "出生日期", "入学年龄"], "rows": [
                ["1 年级", "2020. 09. 01 ~ 2021. 08. 31", "6 岁"],
                ["2 年级", "2019. 09. 01 ~ 2020. 08. 31", "7 岁"],
                ["3 年级", "2018. 09. 01 ~ 2019. 08. 31", "8 岁"],
                ["4 年级", "2017. 09. 01 ~ 2018. 08. 31", "9 岁"],
                ["5 年级", "2016. 09. 01 ~ 2017. 08. 31", "10 岁"],
                ["6 年级", "2015. 09. 01 ~ 2016. 08. 31", "11 岁"],
                ["7 年级", "2014. 09. 01 ~ 2015. 08. 31", "12 岁"],
                ["8 年级", "2013. 09. 01 ~ 2014. 08. 31", "13 岁"],
                ["9 年级", "2012. 09. 01 ~ 2013. 08. 31", "14 岁"],
                ["10 年级", "2011. 09. 01 ~ 2012. 08. 31", "15 岁"],
                ["11 年级", "2010. 09. 01 ~ 2011. 08. 31", "16 岁"],
                ["12 年级", "2009. 09. 01 ~ 2010. 08. 31", "17 岁"],
            ]}),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费与附加费用", "body": [
            ("table", {"head": ["项目", "标准"], "rows": [
                ["学费 1~5 年级", "150,000 元/年（每学期 75,000 元）"],
                ["学费 6~8 年级", "190,000 元/年（每学期 95,000 元）"],
                ["学费 9~12 年级", "210,000 元/年（每学期 105,000 元）"],
                ["申请费", "1,000 元/申请者·学期（不退还）"],
                ["活动费", "300 元/学期（按实际支出结算，多退少补）"],
                ["餐费", "1~4 年级 38 元/天 · 5~12 年级自选餐（按实际消费）"],
                ["校服", "通过微信公众号 SCLS 校服商店在线购买"],
                ["校车", "6 公里以内 1,000 元/月 · 6 公里以外 1,200 元/月（按学期缴费，仅限已开通线路）"],
            ]}),
            ("note", "学校声明可在不事先通知的情况下变更费用。校车只在已开通线路内运行，选址前先确认线路。"),
        ]},
        {"id": "calendar", "label": "CALENDAR", "h": "开放日", "body": [
            ("table", {"head": ["场次", "时间"], "rows": [
                ["国际部中学开放日", "2026. 11. 22 · 2027. 03. 27，9:00~12:00"],
                ["国际部小学开放日", "2026. 11. 26 · 2026. 12. 16，9:30~12:00"],
            ]}),
            ("p", "地点在上海宋庆龄学校（青浦区赵巷业辉路 2 号），须在学校官网提前预约。"),
        ]},
        {"id": "notes", "label": "NOTES", "h": "申请前确认三件事", "body": [
            ("list", [
                "**资格在先。** 父母在上海的工作与居住形态是审核的起点，比孩子成绩或英语水平更先被卡。",
                "**年级按出生日期确定。** 可能与韩国学制相差一个学期，插班一学期只能报名一次。",
                "**费用不止学费。** 活动费、餐费、校服、校车另计，校车取决于距离与是否已有线路。",
                "**1、6、9 年级须缴 20% 留位费**，接受后逾期未缴名额会被释放。",
                "**申请费每学期重新缴纳。** 1,000 元不退还，安排申请时间时一并计算。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "overview", "label": "OVERVIEW", "h": "Admissions at a glance", "body": [
            ("p", "Soong Ching Ling School was founded in memory of Soong Ching Ling and runs a Chinese division and an International Division across twelve years. The International Division admits under Shanghai's rules for schools of foreign nationals, taking foreign and Hong Kong, Macao and Taiwan students in Grades 1 to 12 at No. 2 Yehui Road, Zhaoxiang, Qingpu District."),
            ("table", {"head": ["Stage", "Grades"], "rows": [
                ["Primary", "1–5"],
                ["Middle", "6–8"],
                ["High", "9–12"],
            ]}),
            ("note", "Grade 1 entry runs through the group admission activity closing 1 March 2027; Grades 2 to 12 apply as mid-year transfers once a semester, and a Grade 1 applicant may sit the group activity only once."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Eligibility — four municipal categories", "body": [
            ("p", "The Shanghai Education Commission divides applicant families into four categories. One must be met in full, each needs its own documents, and requirements cannot be mixed across categories."),
            ("table", {"head": ["Category", "Condition"], "rows": [
                ["1", "One parent holds a foreign passport with a lawful work visa and alien employment permit in Shanghai"],
                ["2", "Hong Kong, Macao or Taiwan permanent resident working in Shanghai"],
                ["3", "Parents hold Chinese nationality while the student holds a foreign birth certificate"],
                ["4", "A Chinese passport holder whose whole family holds foreign permanent residence, back in Shanghai to live and work (with a Shanghai Education Commission waiver)"],
            ]}),
            ("p", "Korean families usually fall under category 1: one parent must hold a work visa and actually work in Shanghai, so sending a child alone does not qualify. Where the parents hold different nationalities, the more favourable category may be chosen, but every requirement of that category must then be met."),
            ("note", "Families still living overseas must produce the residence permit and proof of Shanghai residence within 60 days before the child starts school."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Documents", "body": [
            ("p", "Everything is uploaded with the online application as one complete set for the chosen category."),
            ("list", [
                "**Common to all categories**: passports and visas for the student and both parents (Hong Kong, Macao and Taiwan residents add permanent identity cards and mainland travel permits); an original employment certificate for one parent on company letterhead with stamp and signature; a copy of one parent's business licence with company stamp; proof of Shanghai residence (household register, property deed or lease); proof of the parent–child relationship (household register or birth certificate).",
                "**Category 1 adds**: a copy of one parent's foreigner residence permit and the alien employment permit.",
                "**Category 3 adds**: the student's foreign birth certificate with a notarised translation.",
                "**Category 4 adds**: the Shanghai Education Commission waiver.",
                "**Step families**: an original letter from the birth parent agreeing that the step-parent is raising the student.",
                "**Transfer applicants**: report cards from the last two years at the current school and a homeroom teacher's recommendation, downloaded from the school site and sent by the teacher directly to the school.",
            ]),
            ("note", "Grade 1 entrants need no report cards or recommendation. An employment certificate missing any of period, position, registered company name and address, telephone, department head's signature or company stamp is returned."),
        ]},
        {"id": "process", "label": "PROCESS", "h": "How selection runs", "body": [
            ("table", {"head": ["Step", "What happens"], "rows": [
                ["1", "Online application — create an account under Admissions → International Division on the school site and upload the form and documents"],
                ["2", "Application fee — ¥1,000 per applicant per semester; keep the receipt"],
                ["3", "Confirmation and assessment — once documents and payment are verified, the admissions office emails the assessment schedule"],
                ["4", "Admissions committee — the assessment and the whole file are reviewed together"],
            ]}),
            ("p", "Outcomes are an offer, a waiting list place or an unsuccessful application. New Grade 1, 6 and 9 students pay 20% of tuition as a place deposit when accepting; otherwise the place passes to another student."),
        ]},
        {"id": "placement", "label": "PLACEMENT", "h": "Grade placement by date of birth", "body": [
            ("p", "Grades for 2027-28 follow date of birth, and Korean schooling can sit about a semester away, so check which grade your child's birth date falls into first."),
            ("table", {"head": ["Grade", "Born between", "Age"], "rows": [
                ["Grade 1", "1 Sep 2020 – 31 Aug 2021", "6"],
                ["Grade 2", "1 Sep 2019 – 31 Aug 2020", "7"],
                ["Grade 3", "1 Sep 2018 – 31 Aug 2019", "8"],
                ["Grade 4", "1 Sep 2017 – 31 Aug 2018", "9"],
                ["Grade 5", "1 Sep 2016 – 31 Aug 2017", "10"],
                ["Grade 6", "1 Sep 2015 – 31 Aug 2016", "11"],
                ["Grade 7", "1 Sep 2014 – 31 Aug 2015", "12"],
                ["Grade 8", "1 Sep 2013 – 31 Aug 2014", "13"],
                ["Grade 9", "1 Sep 2012 – 31 Aug 2013", "14"],
                ["Grade 10", "1 Sep 2011 – 31 Aug 2012", "15"],
                ["Grade 11", "1 Sep 2010 – 31 Aug 2011", "16"],
                ["Grade 12", "1 Sep 2009 – 31 Aug 2010", "17"],
            ]}),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition and extras", "body": [
            ("table", {"head": ["Item", "Amount"], "rows": [
                ["Tuition, Grades 1–5", "¥150,000 a year (¥75,000 a semester)"],
                ["Tuition, Grades 6–8", "¥190,000 a year (¥95,000 a semester)"],
                ["Tuition, Grades 9–12", "¥210,000 a year (¥105,000 a semester)"],
                ["Application fee", "¥1,000 per applicant per semester, non-refundable"],
                ["Activity fee", "¥300 a semester, settled against actual cost with the balance refunded"],
                ["Meals", "Grades 1–4 ¥38 a day; Grades 5–12 optional plan charged on use"],
                ["Uniform", "Bought online from the SCLS uniform shop on WeChat"],
                ["School bus", "¥1,000 a month within 6 km · ¥1,200 beyond, paid by semester, on existing routes only"],
            ]}),
            ("note", "The school reserves the right to change fees without notice. The bus runs only on established routes, so check the route before choosing where to live."),
        ]},
        {"id": "calendar", "label": "CALENDAR", "h": "Open days", "body": [
            ("table", {"head": ["Event", "When"], "rows": [
                ["Middle school open day", "22 November 2026 and 27 March 2027, 9:00–12:00"],
                ["Primary open day", "26 November and 16 December 2026, 9:30–12:00"],
            ]}),
            ("p", "Held at the school, No. 2 Yehui Road, Zhaoxiang, Qingpu District, booked in advance on the school website."),
        ]},
        {"id": "notes", "label": "NOTES", "h": "Three checks before applying", "body": [
            ("list", [
                "**Eligibility comes first.** The parents' employment and residence in Shanghai open the review, ahead of the child's results or English.",
                "**Grade follows birth date.** It can sit a semester away from Korean schooling, and transfers apply once a semester only.",
                "**Costs run beyond tuition**: activity fee, meals, uniform and bus, with the bus depending on distance and existing routes.",
                "**Grades 1, 6 and 9 need the 20% deposit** on accepting; missing the deadline releases the place.",
                "**The application fee is paid again each semester.** The ¥1,000 is not refunded, so factor it into timing.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "上海宋庆龄学校国际部 2027-2028 简章全文（韩语版）", "label_en": "Full 2027-28 SCLS International Division guide (Korean)", "url": "https://cafe.daum.net/nihaoabroad/Oul4/245"},
        {"kind": "official", "label_zh": "上海宋庆龄学校 · 国际部入学申请", "label_en": "SCLS International Division admissions", "url": "https://scls.org.cn/primary-school-admid"},
        {"kind": "official", "label_zh": "上海宋庆龄学校 · 学费及费用", "label_en": "SCLS tuition and fees", "url": "https://scls.org.cn/tuition-fees"},
        {"kind": "official", "label_zh": "2027-2028 招生手册 (PDF)", "label_en": "SCLS 2027-28 admissions brochure (PDF)", "url": "https://scls.org.cn/Public/Uploads/ueditor/upload/file/20261013/1791875263535374.pdf"},
    ],
},

# ────────────────────────────────────────────── 清华附中国际部 THIS
{
    "slug": "this",
    "cat": "course",
    "order": 7,
    "ko_url": "https://cafe.daum.net/nihaoabroad/Oul4/244",
    "checked": "2026. 12. 07",
    "title_zh": "清华附中国际部（THIS）2027-2028 招生简章（1~11 年级 · 英语授课）",
    "title_en": "Tsinghua International School (THIS) 2027-28 admissions, Grades 1–11",
    "crumb_zh": "清华附中国际部 THIS",
    "crumb_en": "Tsinghua International School (THIS)",
    "eyebrow_zh": "2027-2028 / 一年级新生 · 2~11 年级插班 / 全年滚动",
    "eyebrow_en": "2027-28 / GRADE 1 AND GRADES 2–11 TRANSFERS / ROLLING",
    "h1_zh": "清华附中国际部",
    "h1_en": "Tsinghua International School",
    "sub_zh": "北京 · 海淀区 · 1~12 年级 · IPC·AP · 英语授课",
    "sub_en": "Haidian, Beijing · Grades 1–12 · IPC and AP · English-taught",
    "desc_zh": "清华附中国际部（THIS）2027-2028 学年：一年级新生与 2~11 年级插班滚动招生，建议 2027 年 5 月前申请；学费（2026-2027 标准）小学 193,000、初中 216,000、高中 226,000 元/年，住宿 12,000 元/年。",
    "desc_en": "Tsinghua International School for 2027-28 admits Grade 1 and transfer students in Grades 2–11 on a rolling basis, with May 2027 the advised latest; 2026-27 fees are ¥193,000 primary, ¥216,000 middle and ¥226,000 high school, with boarding at ¥12,000.",
    "lead_zh": "清华附中国际部（THIS）位于北京海淀区清华附中校园内，是 2009 年设立的非营利 K-12 国际学校，小学 1~5 年级用 IPC 课程，高中 9~12 年级开设 20 多门 AP 课程，全程英语授课，具备 WASC 认证和 College Board AP、ACT、SAT 考点资格。2027-2028 学年招一年级新生与 2~11 年级插班生，滚动招生、录满即止，不接受 12 年级申请，学校建议最晚 2027 年 5 月前提交。学费按 2026-2027 学年标准为小学 19.3 万元、初中 21.6 万元、高中 22.6 万元/年。",
    "lead_en": "Tsinghua International School sits inside the Tsinghua University High School campus in Haidian, Beijing. Founded in 2009 as a non-profit K-12 school, it teaches entirely in English: the International Primary Curriculum in Grades 1–5 and more than twenty AP courses in Grades 9–12, with WASC accreditation and College Board status as an AP, ACT and SAT centre. For 2027-28 it admits Grade 1 and transfer students in Grades 2–11 on a rolling basis until places fill, does not accept Grade 12 applications, and advises filing by May 2027. Fees on the 2026-27 scale are ¥193,000 primary, ¥216,000 middle and ¥226,000 high school a year.",
    "tags_zh": ["一年级新生 · 2~11 年级插班", "滚动招生 · 建议 2027.05 前", "学费 19.3 万~22.6 万元/年（26-27 标准）"],
    "tags_en": ["Grade 1 and Grades 2–11 transfers", "Rolling; file by May 2027", "¥193,000–226,000 a year (2026-27)"],
    "facts_zh": [
        ("招生年级", "一年级新生 · 2~11 年级插班（不接受 12 年级）"),
        ("招生方式", "滚动招生，录满即止"),
        ("建议申请时间", "2027. 05 之前"),
        ("一年级年龄", "2027. 08. 31 前满 6 周岁"),
        ("2026-27 第二学期插班", "2027. 03. 15 截止 · 8 年级以上须在 2027. 03. 01 前入学"),
        ("学费（2026-2027 标准）", "小学 193,000 元/年 · 初中 216,000 元/年 · 高中 226,000 元/年"),
        ("住宿费", "12,000 元/年（9 年级以上可申请）"),
        ("餐费", "另计实费（校内食堂每餐约 15~25 元）"),
        ("奖学金", "无奖学金，无兄弟姐妹、提前缴费减免"),
        ("语言", "英语授课 · 中文为分班测试（与录取无关）"),
        ("课程", "IPC（小学）· 20 余门 AP（高中）· WASC 认证"),
        ("评估", "英语面试 20 分钟＋英文笔试 1 小时 · 数学 1.5 小时（7 年级以上）"),
    ],
    "facts_en": [
        ("Grades open", "Grade 1 new students; Grades 2–11 transfers; no Grade 12"),
        ("Method", "Rolling admission until places fill"),
        ("Advised timing", "File before May 2027"),
        ("Grade 1 age", "Six by 31 August 2027"),
        ("2026-27 second-semester transfer", "Closes 15 March 2027; Grade 8 and above must start by 1 March 2027"),
        ("Tuition (2026-27)", "Primary ¥193,000 · middle ¥216,000 · high ¥226,000 a year"),
        ("Boarding", "¥12,000 a year, Grade 9 and above"),
        ("Meals", "Charged separately; about ¥15–25 a meal in the school canteen"),
        ("Scholarships", "None, and no sibling or early-payment discounts"),
        ("Language", "English-taught; Chinese is a placement test only, not an admission criterion"),
        ("Curriculum", "IPC in primary, 20+ AP courses in high school, WASC accredited"),
        ("Assessment", "20-minute English interview plus a one-hour English test; 1.5-hour mathematics from Grade 7"),
    ],
    "secs_zh": [
        {"id": "overview", "label": "OVERVIEW", "h": "招生概况", "body": [
            ("p", "THIS 是 2009 年在清华附中校园内设立的非营利 K-12 国际学校，设小学 1~5 年级（IPC 课程）、初中 6~8 年级、高中 9~12 年级（20 余门 AP），全程英语授课，中文是所有年级的必修科目。"),
            ("table", {"head": ["年级", "内容"], "rows": [
                ["1 年级", "新生 · 2027. 08. 31 前满 6 周岁"],
                ["2~11 年级", "插班 · 少量名额，滚动招生"],
                ["12 年级", "不接受申请"],
            ]}),
            ("note", "公办学校六年级毕业的学生建议申请七年级。须指定北京本地法定监护人。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "申请资格", "body": [
            ("list", [
                "**外国国籍学生（含韩国国籍）** — 持有效外国护照与有效中国签证。",
                "**港澳台永久居民** — 永久居民身份证与来往内地通行证（回乡证、台胞证）。",
                "**须指定北京本地法定监护人。**",
                "**中文水平不计入录取**，入学后按母语分 A 班、非母语分 B 班授课。",
                "一年级须在 2027 年 8 月 31 日前满 6 周岁。",
            ]),
        ]},
        {"id": "process", "label": "PROCESS", "h": "申请流程与评估", "body": [
            ("p", "THIS 采用录满即止的滚动招生，2027-2028 学年现在即可申请。材料齐全后安排评估与面谈，学校建议最晚 2027 年 5 月前提交。"),
            ("table", {"head": ["步骤", "内容"], "rows": [
                ["1", "在线申请 — 学校官网“招生 → 在线申请入口”注册账号，填写并上传材料"],
                ["2", "材料审核 — 护照与签证、成绩单、推荐信等"],
                ["3", "学生评估 — 英语面试 20 分钟＋英文笔试 1 小时（听说读写综合）；7 年级以上加数学 1.5 小时；非母语学生中文分班测试"],
                ["4", "一年级 — 通过笔试与面试后参加小规模模拟课堂（行为观察），不设家庭面谈"],
                ["5", "2~11 年级 — 评估通过约一周后进行 30 分钟家庭面谈"],
            ]}),
            ("note", "海外家庭可参加线上评估（中学部原则上为多设备在线监考），评估结果有效期 6 个月。除一年级外，整个流程约 2~3 周。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "申请材料", "body": [
            ("list", [
                "学生护照复印件与有效中国签证页。",
                "近期彩色证件照（3.3cm × 4.8cm）。",
                "英文成绩单（原件）：2 年级为最近 1 年，3~8 年级为最近 2 年，9~11 年级为最近 2 年及 9 年级以来全部成绩。",
                "教师推荐信：1 年级 1 份（幼儿园教师评价表），2~11 年级 2 份。",
                "学校推荐表（1~6 年级）或学生背景表（7~11 年级）。",
                "预防接种证明、获奖与活动证明（如有）。",
                "父母双方有效身份证件（护照）复印件与本科以上学历证明复印件。",
            ]),
            ("note", "在线提交申请后上传扫描件，线下评估时携带原件。教师推荐信须由原校老师通过学校官方渠道直接发送。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费·住宿·奖学金", "body": [
            ("table", {"head": ["项目", "标准（2026-2027）"], "rows": [
                ["小学 1~5 年级", "193,000 元/年"],
                ["初中 6~8 年级", "216,000 元/年"],
                ["高中 9~12 年级", "226,000 元/年"],
                ["住宿费", "12,000 元/年（9 年级以上可申请）"],
                ["餐费", "另计实费（每餐约 15~25 元）"],
            ]}),
            ("note", "上表为 2026-2027 学年官方标准，2027-2028 学年学费按学校年度调整后另行公布。学校不设奖学金制度，也没有兄弟姐妹或提前缴费减免。"),
        ]},
        {"id": "notes", "label": "NOTES", "h": "申请时注意事项", "body": [
            ("list", [
                "**身份条件在先。** 没有外国护照与有效中国签证页，或港澳台永久居民身份证与通行证，材料无法受理；中国内地户籍学生不在招生范围内。",
                "**不接受 12 年级申请。** 需要高三插班时，须同时考虑其他学校。",
                "**中文与录取无关，但要参加分班测试。** 非母语学生从 B 班开始。",
                "**推荐信由教师直接发送**，家长不能代交，须提前联系原校老师。",
                "**2027-2028 学年学费尚未确定**，申请前向学校确认当年标准。",
                "**工作日可预约小型校园参观**，定期开放日一般在 3 月与 10 月。",
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "overview", "label": "OVERVIEW", "h": "Admissions at a glance", "body": [
            ("p", "THIS opened in 2009 inside the Tsinghua University High School campus as a non-profit K-12 international school: Grades 1–5 follow the IPC, Grades 6–8 form the middle school and Grades 9–12 offer more than twenty AP courses. Everything is taught in English, and Chinese is a required subject at every level."),
            ("table", {"head": ["Grade", "What is open"], "rows": [
                ["Grade 1", "New entrants, six years old by 31 August 2027"],
                ["Grades 2–11", "Transfer places, a small number, rolling"],
                ["Grade 12", "No applications"],
            ]}),
            ("note", "Students finishing Grade 6 at a local public school are advised to apply for Grade 7. A legal guardian in Beijing must be appointed."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Who can apply", "body": [
            ("list", [
                "**Foreign national students, Korean included** — a valid foreign passport and a valid Chinese visa.",
                "**Hong Kong, Macao and Taiwan permanent residents** — permanent identity card and mainland travel permit.",
                "**A legal guardian in Beijing is mandatory.**",
                "**Chinese level does not affect admission** — students are streamed after entry into Group A for native speakers and Group B for non-native speakers.",
                "Grade 1 applicants must be six by 31 August 2027.",
            ]),
        ]},
        {"id": "process", "label": "PROCESS", "h": "Timing and assessment", "body": [
            ("p", "Admission is rolling, reviewed until places fill, and 2027-28 applications are open now. Once the file is complete the assessment and interview follow; the school advises filing before May 2027."),
            ("table", {"head": ["Step", "What happens"], "rows": [
                ["1", "Online application through Admissions → Online application on the school site"],
                ["2", "Document review — passport and visa, transcripts, recommendations"],
                ["3", "Student assessment — a 20-minute English interview and a one-hour English test (listening, speaking, reading, writing); 1.5 hours of mathematics from Grade 7; a Chinese placement test for non-native speakers"],
                ["4", "Grade 1 — after the tests, a small-group sample class observed for behaviour; no family interview"],
                ["5", "Grades 2–11 — a 30-minute family interview about a week after a strong assessment"],
            ]}),
            ("note", "Families abroad can assess online, with multi-device proctoring for middle and high school; results stay valid six months. Apart from Grade 1, the process takes about two to three weeks."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Documents", "body": [
            ("list", [
                "The student's passport copy and valid Chinese visa page.",
                "A recent colour photograph, 3.3 cm by 4.8 cm.",
                "English original transcripts: the last year for Grade 2, the last two years for Grades 3–8, and the last two years plus everything since Grade 9 for Grades 9–11.",
                "Teacher recommendations: one for Grade 1 (kindergarten teacher evaluation), two for Grades 2–11.",
                "The school recommendation form (Grades 1–6) or student background form (Grades 7–11).",
                "Immunisation record and award or activity certificates, where applicable.",
                "Copies of both parents' identity documents or passports and their bachelor's-level degree certificates.",
            ]),
            ("note", "Scans go up with the online form and originals come to the in-person interview. Teachers must send their recommendations directly to the school through its official channel."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition, boarding and scholarships", "body": [
            ("table", {"head": ["Item", "2026-27 rate"], "rows": [
                ["Primary, Grades 1–5", "¥193,000 a year"],
                ["Middle, Grades 6–8", "¥216,000 a year"],
                ["High, Grades 9–12", "¥226,000 a year"],
                ["Boarding", "¥12,000 a year, Grade 9 and above"],
                ["Meals", "Charged separately, about ¥15–25 a meal"],
            ]}),
            ("note", "These are the official 2026-27 rates; 2027-28 tuition is announced after the school's annual review. There is no scholarship scheme and no sibling or early-payment discount."),
        ]},
        {"id": "notes", "label": "NOTES", "h": "Before you apply", "body": [
            ("list", [
                "**Identity comes first.** Without a foreign passport and valid Chinese visa page, or Hong Kong, Macao or Taiwan permanent residence and travel permit, the file is not accepted. Mainland household students are outside the remit.",
                "**Grade 12 is closed.** If a senior-year transfer is needed, look at other schools alongside.",
                "**Chinese does not decide admission but is tested for placement.** Non-native speakers start in Group B.",
                "**Teachers send recommendations themselves**, so ask the previous school early.",
                "**2027-28 fees are not yet fixed**; confirm the year's rate with the school before applying.",
                "**Weekday campus tours** can be booked, and open days usually fall in March and October.",
            ]),
        ]},
    ],
    "sources": [
        {"kind": "cafe", "label_zh": "清华附中国际部 2027-2028 简章全文（韩语版）", "label_en": "Full 2027-28 THIS guide (Korean)", "url": "https://cafe.daum.net/nihaoabroad/Oul4/244"},
        {"kind": "official", "label_zh": "清华附中国际部 官网 · 招生", "label_en": "Tsinghua International School — admissions", "url": "https://this.edu.cn/"},
        {"kind": "official", "label_zh": "THIS 在线申请平台", "label_en": "THIS online application portal", "url": "https://this.openapply.cn/"},
    ],
},

]
