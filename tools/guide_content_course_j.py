# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-11 17시 동기화분 (어학연수 1편)

- 中国海洋大学 2027 长期汉语进修（봄학기 2026-12-20 마감）
  근거: 中国海洋大学 국제교육학원 「长期汉语进修」 안내(sie.ouc.edu.cn / clajc.ouc.edu.cn/31547/list.htm),
        2027 长期汉语进修项目招生简章 및 费用说明(2027 모집 브로슈어),
        다음 카페 공개 글 7jVm/126 (2026-12-11 15:42 발행)
"""

PAGES = [

# ────────────────────────────────────────────── 中国海洋大学 长期汉语
{
    "slug": "ouc-language",
    "cat": "course",
    "order": 8,
    "ko_url": "https://cafe.daum.net/nihaoabroad/7jVm/126",
    "checked": "2026. 12. 11",
    "title_zh": "中国海洋大学 2027 长期汉语进修（春季 12 月 20 日截止 · 一学期 7,000 元）",
    "title_en": "Ocean University of China 2027 long-term Chinese course (spring intake closes 20 December · 7,000 RMB a semester)",
    "crumb_zh": "中国海洋大学 汉语进修",
    "crumb_en": "Ocean University of China (Chinese language)",
    "eyebrow_zh": "2027 汉语进修 / 青岛 / 18 周 · 上午四节课 / 学期 7,000 元",
    "eyebrow_en": "2027 CHINESE LANGUAGE / QINGDAO / 18 WEEKS, FOUR MORNING CLASSES / 7,000 RMB A SEMESTER",
    "h1_zh": "中国海洋大学 2027 长期汉语进修",
    "h1_en": "Ocean University of China: 2027 long-term Chinese language programme",
    "sub_zh": "春季 2026. 09. 01~12. 20 · 秋季 2027. 01. 01~06. 10 · 16~60 岁 · 1 学期~2 学年",
    "sub_en": "Spring 1 September-20 December 2026; autumn 1 January-10 June 2027; ages 16-60; one semester to two academic years",
    "desc_zh": "中国海洋大学 2027 年长期汉语进修招生：每学期 18 周，周一至周五上午四节课，按水平分为初级（A·B）、中级（C·D）、高级（E）班，下午开设书法、太极拳、茶道、京剧等文化课。学费每学期 7,000 元，报名费 400 元，校内双人间每学期 5,500 元（每床位），保险每学期 400 元或每年 800 元。2027 年春季申请截至 2026 年 12 月 20 日，秋季截至 2027 年 6 月 10 日。",
    "desc_en": "Ocean University of China's 2027 long-term Chinese programme runs 18 weeks a semester with four morning classes Monday to Friday, streamed into elementary (A, B), intermediate (C, D) and advanced (E) groups and with afternoon culture classes in calligraphy, tai chi, tea and Peking opera. Tuition is 7,000 RMB a semester, the application fee 400 RMB, a campus double room 5,500 RMB a semester per bed, and insurance 400 RMB a semester or 800 a year. Spring 2027 applications close on 20 December 2026 and autumn on 10 June 2027.",
    "lead_zh": "一个学期 18 周，上午四节课学语言，下午学书法、太极、茶道、京剧。学费 7,000 元，加上住宿和保险，一个学期的学校费用大约 1.3 万元。春季的门 12 月 20 日关，离现在只有九天——这份材料里最花时间的是无犯罪记录证明和体检表。",
    "lead_en": "Eighteen weeks a semester: four language classes each morning, then calligraphy, tai chi, tea or Peking opera in the afternoon. Tuition is 7,000 RMB, and with housing and insurance the university bill comes to roughly 13,000 RMB a semester. The spring door closes on 20 December, nine days away — and the slowest items here are the police record and the medical form.",
    "tags_zh": ["春季截止 2026. 12. 20", "学费 7,000 元/学期 · 住宿 5,500 元", "16~60 岁 · 1 学期~2 学年"],
    "tags_en": ["Spring closes 20 December 2026", "Tuition 7,000 RMB a semester; housing 5,500", "Ages 16-60; one semester to two years"],
    "facts_zh": [
        ("申请期", "春季 **2026. 09. 01 ~ 12. 20** · 秋季 **2027. 01. 01 ~ 06. 10**"),
        ("学费", "**7,000 元/学期**（14,000 元/学年）"),
        ("报名费", "**400 元**（每人）"),
        ("住宿", "校内 **5,500 元/学期**（双人间 · 每床位）"),
        ("保险", "400 元/学期 · 800 元/年（注册日购买）"),
        ("年龄", "**16~60 岁** · 非中国籍 · 身心健康"),
        ("期间", "1 学期 ~ 2 学年"),
        ("课程", "18 周 · 周一至周五上午 4 节课 · 每学期 4~5 门 · 下午文化体验课"),
        ("班级", "初级 A·B / 中级 C·D / 高级 E（到校后按水平分班）"),
    ],
    "facts_en": [
        ("Application", "Spring **1 September-20 December 2026**; autumn **1 January-10 June 2027**"),
        ("Tuition", "**7,000 RMB a semester** (14,000 a year)"),
        ("Application fee", "**400 RMB** a person"),
        ("Housing", "Campus double room **5,500 RMB a semester** per bed"),
        ("Insurance", "400 RMB a semester or 800 a year, bought on registration day"),
        ("Age", "**16-60**, non-Chinese, in good health"),
        ("Length", "One semester to two academic years"),
        ("Classes", "18 weeks, four morning classes Monday to Friday, four or five subjects a semester, culture classes in the afternoon"),
        ("Levels", "Elementary A and B, intermediate C and D, advanced E, assigned on arrival"),
    ],
    "secs_zh": [
        {"id": "structure", "label": "STRUCTURE", "h": "一学期怎么排：上午语言，下午文化", "body": [
            ("p", "课程由国际教育学院（国际教育）承担，按汉语水平分班。每学期 4~5 门课，主要包括精读、口语、听力、阅读、写作、报刊等。一个学期 18 周，周一至周五每天上午四节课。"),
            ("p", "下午安排 1~2 门中国文化体验课，书法、太极拳、茶道、京剧等。到校后先分班，水平不同，起点不同。"),
            ("table", {"head": ["级别", "班级", "适合"], "rows": [
                ["初级", "A 班 · B 班", "零基础，或只会打招呼和简单日常表达"],
                ["中级", "C 班 · D 班", "日常生活能沟通，想练读和写"],
                ["高级", "E 班", "准备用汉语读书或工作"],
            ]}),
            ("p", "学制从 1 学期到 2 学年，可以只读一学期，也可以连着读两年。两个学期都开课，春季与秋季的资格、费用相同。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "费用：学校收的四笔", "body": [
            ("table", {"head": ["项目", "金额", "说明"], "rows": [
                ["报名费", "400 元", "申请时每人缴纳"],
                ["学费", "7,000 元/学期", "14,000 元/学年"],
                ["住宿费", "5,500 元/学期", "双人间每床位 · 按学期"],
                ["医疗保险", "400 元/学期 · 800 元/年", "注册日购买，不买不能注册"],
            ]}),
            ("p", "一个学期的学校费用约 13,300 元（报名费+学费+住宿+保险），两个学期约 26,200 元。机票、餐费、教材、市内交通另算。"),
            ("note", "校内不同楼栋、不同房型价格有差：崂山校区双人间每床位每学期 5,250~5,740 元，单人间每学期 11,000 元。以上为学校费用页所列区间。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "申请：平台在线提交六项材料", "body": [
            ("p", "在“中国海洋大学国际学生服务平台”（ouc.at0086.cn）注册，选择“在线申请”，填写信息并上传材料。"),
            ("table", {"head": ["材料", "内容"], "rows": [
                ["护照", "首页扫描件 + 2 寸照片"],
                ["学历", "最终学历证明与成绩单"],
                ["简历", "个人简历"],
                ["体检", "外国人体格检查表"],
                ["犯罪记录", "无犯罪记录证明"],
                ["在职", "在职证明（有工作经历者）"],
            ]}),
            ("p", "最花时间的是无犯罪记录证明和体检表，两项都要几天到几周。冲 12 月 20 日的话，这两项应该最先动手，护照有效期也一并检查。"),
        ]},
        {"id": "campus", "label": "CAMPUS", "h": "青岛：四个校区，海边城市", "body": [
            ("p", "学校在青岛有崂山、鱼山、浮山、西海岸四个校区，新生注册在国际教育学院所在的崂山校区。青岛是山东半岛东南沿海的海港城市，生活费和房租比北京、上海低一档。"),
            ("p", "语言进修没有学历要求，最终学历证明和成绩单是作为申请材料提交，不作为录取门槛——高中毕业、大学在读、已经工作的人都可以报，年龄在 16 到 60 岁之间。"),
            ("note", "错过春季（12 月 20 日），下一个入口是秋季，2027 年 1 月 1 日开、6 月 10 日关，资格与费用与春季相同。"),
        ]},
    ],
    "secs_en": [
        {"id": "structure", "label": "STRUCTURE", "h": "A semester: language in the morning, culture after lunch", "body": [
            ("p", "The programme is run by the Institute of International Education and streamed by Chinese level. Each semester carries four or five subjects, mainly intensive reading, speaking, listening, reading, writing and newspapers. A semester is 18 weeks with four classes every morning from Monday to Friday."),
            ("p", "Afternoons hold one or two Chinese culture classes: calligraphy, tai chi, tea ceremony, Peking opera. Students are placed after arrival, so the starting point differs by level."),
            ("table", {"head": ["Level", "Groups", "Suits"], "rows": [
                ["Elementary", "A and B", "Complete beginners, or greetings and simple daily phrases"],
                ["Intermediate", "C and D", "Comfortable in daily life, wanting to read and write better"],
                ["Advanced", "E", "Preparing to study or work in Chinese"],
            ]}),
            ("p", "Study runs from one semester to two academic years, so a single semester or two full years are both possible. Both intakes share the same eligibility and fees."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Four payments to the university", "body": [
            ("table", {"head": ["Item", "Amount", "Note"], "rows": [
                ["Application fee", "400 RMB", "Per applicant, on application"],
                ["Tuition", "7,000 RMB a semester", "14,000 a year"],
                ["Housing", "5,500 RMB a semester", "Per bed in a double room, by semester"],
                ["Medical insurance", "400 RMB a semester or 800 a year", "Bought on registration day; no insurance, no registration"],
            ]}),
            ("p", "One semester comes to about 13,300 RMB for the university (application, tuition, housing and insurance) and two semesters about 26,200. Flights, food, books and local transport are separate."),
            ("note", "Prices vary by building and room type: on the Laoshan campus a double room is 5,250-5,740 RMB per bed a semester and a single room 11,000 RMB a semester, per the university's fee page."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Six documents on the online platform", "body": [
            ("p", "Register on the OUC international student service platform (ouc.at0086.cn), choose online application, fill in the form and upload the documents."),
            ("table", {"head": ["Document", "Content"], "rows": [
                ["Passport", "Identity page scan plus a two-inch photo"],
                ["Education", "Highest qualification certificate and transcripts"],
                ["CV", "Personal résumé"],
                ["Medical", "Foreigner physical examination form"],
                ["Police record", "Certificate of no criminal record"],
                ["Employment", "Proof of employment, if the applicant has worked"],
            ]}),
            ("p", "The police record and the medical form take the longest, from days to weeks. For the 20 December closing, start with those two and check passport validity at the same time."),
        ]},
        {"id": "campus", "label": "CAMPUS", "h": "Qingdao: four campuses by the sea", "body": [
            ("p", "The university has four campuses in Qingdao — Laoshan, Yushan, Fushan and West Coast — and new students register at Laoshan, where the Institute of International Education sits. Qingdao is a port city on the southeast coast of the Shandong peninsula, with living costs a step below Beijing and Shanghai."),
            ("p", "The language course sets no academic threshold: the highest qualification and transcripts are application documents, not a bar. High-school graduates, university students and people already working can all apply between the ages of 16 and 60."),
            ("note", "Missing the spring intake on 20 December leaves the autumn door, open from 1 January to 10 June 2027 on the same terms and fees."),
        ]},
    ],
    "sources": [
        {"kind": "official", "url": "https://clajc.ouc.edu.cn/31547/list.htm", "label_zh": "中国海洋大学 国际教育（长期汉语进修课程构成）", "label_en": "OUC international education: long-term Chinese programme structure"},
        {"kind": "official", "url": "https://sie.ouc.edu.cn/", "label_zh": "中国海洋大学 国际教育学院（2027 招生简章·费用说明）", "label_en": "OUC Institute of International Education (2027 brochure and fees)"},
        {"kind": "cafe", "url": "https://cafe.daum.net/nihaoabroad/7jVm/126", "label_zh": "韩语原版：中国海洋大学 2027 春季长期汉语进修", "label_en": "Korean original: OUC 2027 spring Chinese language programme"},
    ],
},

]
