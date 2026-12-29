# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-29 17:00 동기화분 (1)

- 上海中医药大学 2027 外籍硕士研究生 — 카페 V6Iw/227
- 上海工程技术大学 2027 国际学生硕士 — 카페 V6Iw/228

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일·지원 URL)는 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


SHUTCM = {
    "slug": "shutcm-grad-2027",
    "cat": "grad",
    "order": 227,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/227",
    "checked": "2026. 12. 29",
    "title_zh": "上海中医药大学 2027 年外籍硕士研究生招生 — 学制 3 年，5 月 15 日截止，中文授课 34,000 元/年·英文·日文授课 51,000 元/年",
    "title_en": "Shanghai University of Traditional Chinese Medicine 2027 International Master's Admission — 3 years, deadline 15 May 2027, tuition 34,000 RMB a year Chinese-taught or 51,000 RMB English- and Japanese-taught",
    "crumb_zh": "上海中医药大学 外籍硕士（2027）",
    "crumb_en": "Shanghai University of Traditional Chinese Medicine — International Master's (2027)",
    "eyebrow_zh": "上海·浦东新区张江科学城（校园 500 余亩）· 1956 年创建 — 新中国最早的中医药高等教育机构 4 所之一 · 教育部·国家中医药管理局·上海市人民政府共建 · 国家「双一流」建设高校·上海市重点建设高水平大学 · 中医学·中药学 国家双一流建设学科 · 第四轮学科评估 中医学·中药学·中西医结合 3 个学科 A+ · 国家重点学科 4 个（中医外科学·中药学·中医内科学·中医骨伤科学）· 教职工 1,300 余人（两院院士 3·国医大师 3·国家级高层次人才 99）· 全日制在校生约 1 万人 · 附属医院 10 所（龙华·曙光·岳阳 3 所直属）· 床位 8,654 张·年诊疗约 2,118 万人次 · WHO 传统医学合作中心·ISO/TC-249 中医药技术委员会秘书处 / 2027 外籍硕士（全日制）· 学制 3 年（最长 5 年）· 中文·英文授课（部分指导·培养以日文并行） / 申请 2026-12-01 ~ 2027-05-15 · 学校国际学生在线申请系统 / 外国国籍·本科以上学历或学士学位·一般 55 周岁以下·身体健康 · 中文授课 新 HSK 5 级 180 · 英文授课 IELTS 6.5 / TOEFL 90 / 学费 全日制中文授课 34,000 元/年·英文·日文授课 51,000 元/年 · 申请费 800 元（不退）· 保险 800 元/年 · 需先取得导师签名及综合考察综述（2027-04-15 前）",
    "eyebrow_en": "ZHANGJIANG SCIENCE CITY, PUDONG NEW AREA, SHANGHAI (CAMPUS 500+ MU) · FOUNDED 1956 — ONE OF NEW CHINA'S FIRST FOUR HIGHER INSTITUTIONS OF TRADITIONAL CHINESE MEDICINE · CO-BUILT BY THE MINISTRY OF EDUCATION, THE NATIONAL ADMINISTRATION OF TRADITIONAL CHINESE MEDICINE AND THE SHANGHAI MUNICIPAL GOVERNMENT · NATIONAL DOUBLE FIRST-CLASS UNIVERSITY · SHANGHAI KEY HIGH-LEVEL UNIVERSITY · CHINESE MEDICINE AND CHINESE PHARMACOLOGY ARE NATIONAL DOUBLE FIRST-CLASS DISCIPLINES · 4TH DISCIPLINE ASSESSMENT: CHINESE MEDICINE, CHINESE PHARMACOLOGY AND INTEGRATIVE MEDICINE ALL A+ · 4 NATIONAL KEY DISCIPLINES (TCM SURGERY, CHINESE PHARMACOLOGY, TCM INTERNAL MEDICINE, TCM ORTHOPAEDICS) · STAFF 1,300+ (3 ACADEMICIANS, 3 NATIONAL MASTERS OF TCM, 99 NATIONAL HIGH-LEVEL TALENTS) · ABOUT 10,000 FULL-TIME STUDENTS · 10 AFFILIATED HOSPITALS (3 DIRECT — LONGHUA, SHUGUANG, YUEYANG) · 8,654 BEDS · ABOUT 21.18 MILLION OUTPATIENT VISITS A YEAR · WHO COLLABORATING CENTRE FOR TRADITIONAL MEDICINE · SECRETARIAT OF ISO/TC-249 / 2027 INTERNATIONAL MASTER'S (FULL-TIME) · 3 YEARS (UP TO 5) · CHINESE AND ENGLISH (SOME SUPERVISION IN JAPANESE) / APPLICATION 1 DECEMBER 2026 – 15 MAY 2027 · UNIVERSITY ONLINE APPLICATION SYSTEM FOR INTERNATIONAL STUDENTS / FOREIGN NATIONALITY · BACHELOR'S DEGREE OR HIGHER · GENERALLY UNDER 55 · GOOD HEALTH · CHINESE-TAUGHT NEW HSK LEVEL 5 180 · ENGLISH-TAUGHT IELTS 6.5 / TOEFL 90 / TUITION: FULL-TIME CHINESE-TAUGHT 34,000 RMB A YEAR, ENGLISH AND JAPANESE-TAUGHT 51,000 RMB A YEAR · APPLICATION FEE 800 RMB (NON-REFUNDABLE) · INSURANCE 800 RMB A YEAR · SUPERVISOR SIGNATURE AND A LITERATURE REVIEW REQUIRED BEFORE APPLYING (BY 15 APRIL 2027)",
    "h1_zh": "上海中医药大学 2027 年外籍硕士研究生招生",
    "h1_en": "Shanghai University of Traditional Chinese Medicine: 2027 International Master's Admission",
    "sub_zh": "上海·浦东张江 · 1956 年 · 新中国最早的中医药高等院校之一 · 教育部·国家中医药管理局·上海市政府共建 · 双一流 · 中医学·中药学 双一流建设学科 · 学制 3 年 · 2026-12-01 ~ 2027-05-15 · HSK 5 级 180 / IELTS 6.5 · 学费 34,000 / 51,000 元/年 · 申请费 800 元",
    "sub_en": "Pudong Zhangjiang, Shanghai · founded 1956 · one of the first four TCM higher institutions of New China · co-built by the Ministry of Education, the National Administration of TCM and the Shanghai Municipal Government · Double First-Class · 3 years · 1 December 2026 – 15 May 2027 · HSK Level 5 180 / IELTS 6.5 · tuition 34,000 or 51,000 RMB a year · application fee 800 RMB",
    "desc_zh": "上海中医药大学 2027 年外籍硕士研究生招生：全日制，学制 3 年（含休学·保留学籍最长 5 年），中文·英文授课，部分指导以日文并行。申请 2026 年 12 月 1 日至 2027 年 5 月 15 日。本科以上学历或学士学位，一般 55 周岁以下；中文授课新 HSK 5 级 180，英文授课 IELTS 6.5 或 TOEFL 90。中文授课学费 34,000 元/年，英文·日文授课 51,000 元/年，申请费 800 元。报名前须取得导师签名并提交综合考察综述。",
    "desc_en": "Shanghai University of Traditional Chinese Medicine 2027 international master's admission: full-time, 3 years (up to 5 including leave and retained status), taught in Chinese and English with some supervision in Japanese. Apply 1 December 2026 to 15 May 2027. Bachelor's degree or higher, generally under 55; new HSK Level 5 180 for Chinese-taught or IELTS 6.5 / TOEFL 90 for English-taught. Tuition 34,000 RMB a year Chinese-taught, 51,000 RMB English- and Japanese-taught; application fee 800 RMB. A supervisor's signature and a literature review are required before applying.",
    "lead_zh": "**上海中医药大学（Shanghai University of Traditional Chinese Medicine, SHUTCM）2027 年外籍硕士研究生招生**。学校 **1956 年**创建，是**新中国最早的中医药高等教育机构 4 所之一**，位于**上海市浦东新区张江科学城**核心区域，校园 500 余亩；由**教育部、国家中医药管理局、上海市人民政府共建**，是国家「**双一流**」建设高校和上海市重点建设高水平大学。中医学、中药学为国家双一流建设学科，第四轮学科评估中**中医学、中药学、中西医结合 3 个学科均获 A+**，国家重点学科 4 个（中医外科学、中药学、中医内科学、中医骨伤科学）。学校有教职工 1,300 余人（两院院士 3 名、国医大师 3 名、国家级高层次人才 99 名），全日制在校生约 1 万人，附属医院 10 所（龙华、曙光、岳阳 3 所直属），床位 8,654 张，年诊疗约 2,118 万人次；与 20 余个国家和地区 50 余所海外大学·机构合作，设世界卫生组织（WHO）传统医学合作中心、ISO/TC-249 中医药技术委员会秘书处。**2027 年外籍硕士**为**全日制**，学制 **3 年**（含休学、保留学籍最长 5 年），授课语言为**中文与英文**，部分指导·培养以**日文**并行；非全日制（兼读制）仅面向中外合作培养合作学校的学生。**申请期间 2026 年 12 月 1 日至 2027 年 5 月 15 日**。**资格**：外国国籍、有效外国护照、本科以上学历或学士学位、一般 **55 周岁以下**（长期合作单位推荐或学术能力突出者可以放宽）、身体健康；中文授课 **新 HSK 5 级 180 分以上**（以中文完成中等·高等教育者可免），英文·日文授课无中文要求，非英语母语的英文授课申请者须 **TOEFL 90 或 IELTS 6.5** 以上；无中医学背景者须有医学或相关科学专业的本科教育背景。**报名前**须联系导师并在申请表「导师意见」栏取得**导师签名**，并在 **2027 年 4 月 15 日前**向导师与国际教育学院招生办公室提交**综合考察（综述）能力测试**综述。**费用**：全日制中文授课 **34,000 元/年**、英文·日文授课 **51,000 元/年**，申请费 **800 元**（不退），保险 800 元/年（全员强制）。**奖学金**：中国政府奖学金、上海市政府奖学金（A 类·B 类）、学校校级奖学金。",
    "lead_en": "**Shanghai University of Traditional Chinese Medicine (SHUTCM) 2027 international master's admission**. Founded in **1956**, SHUTCM is **one of New China's first four higher institutions of traditional Chinese medicine**, based in the core area of **Zhangjiang Science City, Pudong New Area, Shanghai**, with a campus of more than 500 mu. It is **co-built by the Ministry of Education, the National Administration of Traditional Chinese Medicine and the Shanghai Municipal Government**, a national **Double First-Class** university and a Shanghai key high-level university. Chinese medicine and Chinese pharmacology are national Double First-Class disciplines; in the fourth discipline assessment **Chinese medicine, Chinese pharmacology and integrative Chinese-Western medicine all received A+**. There are 4 national key disciplines (TCM surgery, Chinese pharmacology, TCM internal medicine, TCM orthopaedics). The university has 1,300+ staff (3 academicians, 3 national masters of TCM, 99 national high-level talents), about 10,000 full-time students, and 10 affiliated hospitals (3 direct — Longhua, Shuguang, Yueyang) with 8,654 beds and about 21.18 million outpatient visits a year. It works with 50+ overseas universities and institutions in 20+ countries and regions, and hosts the WHO Collaborating Centre for Traditional Medicine and the secretariat of ISO/TC-249. The **2027 international master's** is **full-time** over **3 years** (up to 5 including leave and retained status), taught in **Chinese and English** with some supervision and training in **Japanese**; the part-time (in-service) mode is open only to students of partner universities in Chinese-foreign joint programmes. **Applications run from 1 December 2026 to 15 May 2027.** **Eligibility**: foreign nationality, valid foreign passport, bachelor's degree or higher, generally **under 55** (relaxed for candidates recommended by long-term partner institutions or with outstanding academic ability), good health; Chinese-taught applicants need **new HSK Level 5 with 180 or above** (waived for those who completed secondary or higher education in Chinese); English- and Japanese-taught applicants need no Chinese score, and non-native English speakers need **TOEFL 90 or IELTS 6.5** or above; applicants without a TCM background must hold a bachelor's education in medicine or a related science. **Before applying**, contact a supervisor and obtain the **supervisor's signature** in the 'supervisor's opinion' field of the application form, and send a **comprehensive review (literature review) test** essay to the supervisor and the admissions office of the International Education College **by 15 April 2027**. **Costs**: full-time Chinese-taught **34,000 RMB a year**, English- and Japanese-taught **51,000 RMB a year**; application fee **800 RMB** (non-refundable); insurance 800 RMB a year (compulsory for all). **Scholarships**: Chinese Government Scholarship, Shanghai Municipal Government Scholarship (Type A and B) and the university's own scholarship.",
    "tags_zh": [
        "2027 · 外籍硕士（全日制）· 学制 3 年（最长 5 年）· 中文·英文授课（部分日文并行）· 申请 2026-12-01 ~ 2027-05-15 · 非全日制仅限中外合作培养合作院校学生",
        "外国国籍·有效外国护照·本科以上学历或学士学位·一般 55 周岁以下·身体健康 · 中文授课 新 HSK 5 级 180 分以上 · 英文授课 IELTS 6.5 / TOEFL 90 · 无中医学背景者须有医学或相关科学本科教育背景 · 在华申请人须现场面试",
        "材料 12 项：申请表（导师意见签名）· 护照扫描件（有效期 10 个月以上）· 6 个月内免冠正面照 3.5×5.4cm·626×413 像素·100~500KB · 最高学历·学位证明 · 本科以上成绩单（学校公章）· HSK 或 TOEFL·IELTS · 副教授以上推荐信 1 封（中文或英文）· 发表论文·学术成果（如有）· 申请费缴费凭证 · 经济担保证明或书面承诺 · 无犯罪记录证明或书面承诺 · 《外国人体格检查表》（仅中国政府奖学金·上海市政府奖学金申请者）",
        "学费 全日制中文授课 34,000 元/年 · 英文·日文授课 51,000 元/年 · 非全日制中文授课 51,000 元/年 · 英文·日文授课 60,000 元/年 · 申请费 800 元（不退）· 保险 800 元/年（全员强制）· 学费含授课·临床实践·导师指导·论文评审，教材·住宿·医疗费另计 · 奖学金：中国政府奖学金 · 上海市政府奖学金 A·B 类 · 校级奖学金",
    ],
    "tags_en": [
        "2027 · international master's (full-time) · 3 years (up to 5) · taught in Chinese and English (some supervision in Japanese) · application 1 December 2026 – 15 May 2027 · part-time mode only for students of Chinese-foreign joint programme partners",
        "Foreign nationality · valid foreign passport · bachelor's degree or higher · generally under 55 · good health · Chinese-taught new HSK Level 5 180+ · English-taught IELTS 6.5 / TOEFL 90 · no TCM background requires a bachelor's education in medicine or a related science · applicants in China must attend the interview in person",
        "12 documents: application form (supervisor's signature) · passport scan (valid 10+ months) · front-facing photo within 6 months, 3.5×5.4cm, 626×413 px, 100–500KB · highest degree certificate · undergraduate transcripts (school seal) · HSK or TOEFL·IELTS · 1 recommendation letter (associate professor or above, Chinese or English) · published papers or academic achievements (if any) · proof of application fee payment · financial guarantee or written pledge · non-criminal record or written pledge · Foreigner Physical Examination Form (scholarship applicants only)",
        "Tuition: full-time Chinese-taught 34,000 RMB a year · English- and Japanese-taught 51,000 RMB a year · part-time Chinese-taught 51,000 RMB a year · English- and Japanese-taught 60,000 RMB a year · application fee 800 RMB (non-refundable) · insurance 800 RMB a year (compulsory) · tuition covers teaching, clinical practice, supervisor guidance and thesis review; textbooks, accommodation and medical costs are extra · scholarships: Chinese Government Scholarship · Shanghai Municipal Government Scholarship Type A·B · university scholarship",
    ],
    "facts_zh": [
        ["学校", "**上海中医药大学（Shanghai University of Traditional Chinese Medicine, SHUTCM）** · 上海市浦东新区张江科学城 · 校园 500 余亩 · 1956 年创建，新中国最早的中医药高等教育机构 4 所之一 · 教育部·国家中医药管理局·上海市人民政府共建 · 国家「双一流」建设高校·上海市重点建设高水平大学 · 中医学·中药学 国家双一流建设学科 · 第四轮学科评估 中医学·中药学·中西医结合 A+ · 国家重点学科 4 个 · 教职工 1,300 余人（两院院士 3·国医大师 3·国家级高层次人才 99）· 全日制在校生约 1 万人 · 附属医院 10 所（3 所直属）· 床位 8,654 张·年诊疗约 2,118 万人次 · WHO 传统医学合作中心·ISO/TC-249 秘书处"],
        ["项目", "**2027 年外籍硕士（全日制）** · 学制 3 年（含休学、保留学籍最长 5 年）· 中文·英文授课（部分指导·培养以日文并行）· 非全日制（兼读制）仅限中外合作培养合作院校学生"],
        ["申请时间", "**2026-12-01 ~ 2027-05-15** · 学校国际学生在线申请系统 · 需先取得导师签名并在 2027-04-15 前提交综合考察综述 · 面试后 2027 年 7 月中旬前以邮件发放录取通知书"],
        ["申请资格", "外国国籍 · 有效外国护照 · 本科以上学历或学士学位 · 一般 55 周岁以下（长期合作单位推荐或学术能力突出者可放宽）· 身体健康 · 中文授课 新 HSK 5 级 180 分以上 · 英文授课 IELTS 6.5 / TOEFL 90 · 无中医学背景者须有医学或相关科学专业本科教育背景"],
        ["申请材料", "12 项 — 申请表（导师意见签名）· 护照扫描件（有效期 10 个月以上）· 6 个月内免冠正面照片（3.5×5.4cm·626×413 像素·100~500KB）· 最高学历·学位证明 · 本科以上成绩单（学校公章）· 语言成绩 · 副教授以上推荐信 1 封 · 发表论文·学术成果 · 申请费缴费凭证 · 经济担保证明或书面承诺 · 无犯罪记录证明或书面承诺 · 《外国人体格检查表》（中国政府奖学金·上海市政府奖学金申请者）"],
        ["费用", "**学费 全日制中文授课 34,000 元/年** · 英文·日文授课 51,000 元/年 · 非全日制中文授课 51,000 元/年 · 英文·日文授课 60,000 元/年 · **申请费 800 元（不退）** · 保险 800 元/年（全员强制）· 学费含授课·临床实践·导师指导·论文评审（教材·住宿·医疗费另计）"],
        ["奖学金", "**中国政府奖学金**（学费·医疗保险·校内住宿·生活费）· **上海市政府奖学金**（A 类·B 类）· **上海中医药大学校级奖学金** · 奖学金申请者同样须缴申请费、网上报名并经资格审查·面试"],
    ],
    "facts_en": [
        ["University", "**Shanghai University of Traditional Chinese Medicine (SHUTCM)** · Zhangjiang Science City, Pudong New Area, Shanghai · campus 500+ mu · founded 1956, one of New China's first four higher institutions of TCM · co-built by the Ministry of Education, the National Administration of TCM and the Shanghai Municipal Government · national Double First-Class university and Shanghai key high-level university · Chinese medicine and Chinese pharmacology are national Double First-Class disciplines · 4th discipline assessment: Chinese medicine, Chinese pharmacology and integrative medicine A+ · 4 national key disciplines · 1,300+ staff (3 academicians, 3 national masters of TCM, 99 national high-level talents) · about 10,000 full-time students · 10 affiliated hospitals (3 direct) · 8,654 beds, about 21.18 million outpatient visits a year · WHO Collaborating Centre for Traditional Medicine and ISO/TC-249 secretariat"],
        ["Programme", "**2027 international master's (full-time)** · 3 years (up to 5 including leave and retained status) · taught in Chinese and English (some supervision in Japanese) · the part-time (in-service) mode is open only to students of partner universities in Chinese-foreign joint programmes"],
        ["Timeline", "**1 December 2026 – 15 May 2027** · university online application system for international students · supervisor's signature first and a literature review sent by 15 April 2027 · admission notices emailed by mid-July 2027 after interview"],
        ["Eligibility", "Foreign nationality · valid foreign passport · bachelor's degree or higher · generally under 55 (relaxed for those recommended by long-term partners or with outstanding academic ability) · good health · Chinese-taught new HSK Level 5 180+ · English-taught IELTS 6.5 / TOEFL 90 · applicants without a TCM background need a bachelor's education in medicine or a related science"],
        ["Documents", "12 items — application form (supervisor's signature) · passport scan (valid 10+ months) · photo within 6 months (3.5×5.4cm, 626×413 px, 100–500KB) · highest degree certificate · undergraduate transcripts (school seal) · language score · 1 recommendation letter (associate professor or above) · published papers and academic achievements · application fee receipt · financial guarantee or written pledge · non-criminal record or written pledge · Foreigner Physical Examination Form (Chinese Government Scholarship and Shanghai Municipal Government Scholarship applicants)"],
        ["Costs", "**Tuition: full-time Chinese-taught 34,000 RMB a year** · English- and Japanese-taught 51,000 RMB a year · part-time Chinese-taught 51,000 RMB a year · English- and Japanese-taught 60,000 RMB a year · **application fee 800 RMB (non-refundable)** · insurance 800 RMB a year (compulsory) · tuition covers teaching, clinical practice, supervisor guidance and thesis review (textbooks, accommodation and medical costs extra)"],
        ["Scholarship", "**Chinese Government Scholarship** (tuition, medical insurance, on-campus accommodation, stipend) · **Shanghai Municipal Government Scholarship** (Type A and B) · **SHUTCM university scholarship** · scholarship applicants also pay the application fee, apply online and go through qualification review and interview"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 外籍硕士（全日制）· 学制 3 年 · 中文·英文授课·部分日文并行 · 申请 2026-12-01 ~ 2027-05-15 · 学费 34,000 / 51,000 元/年", "body": [
            _t(["项目", "2027 上海中医药大学外籍硕士招生标准"], [
                ["招生类别", "外籍硕士 — 全日制（非全日制·兼读制仅限中外合作培养合作院校学生）"],
                ["学制", "3 年（含休学、保留学籍最长 5 年）"],
                ["授课语言", "中文 · 英文（部分指导·培养以日文并行）"],
                ["申请期间", "2026 年 12 月 1 日 ~ 2027 年 5 月 15 日"],
                ["申请资格", "外国国籍 · 本科以上学历或学士学位 · 一般 55 周岁以下 · 身体健康"],
                ["语言", "中文授课 新 HSK 5 级 180 分以上 · 英文授课 IELTS 6.5 / TOEFL 90"],
                ["学费", "全日制中文授课 34,000 元/年 · 英文·日文授课 51,000 元/年"],
                ["申请费", "800 元（不退）"],
                ["位置", "上海市浦东新区张江"],
            ]),
            _p("2027 年外籍硕士分全日制与非全日制（兼读制）。非全日制仅面向中外合作培养合作学校的学生开设，一般申请人报全日制。授课与指导以中文、英文进行，部分名额以日文并行。录取后一般在学期间不受理更换导师。"),
            _n("招生专业与研究方向以学校国际教育学院发布的当年招生目录为准；报名前需先联系拟报考的导师。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "外国国籍 · 学士学位 · 一般 55 周岁以下 · 中文授课 HSK 5 级 180 / 英文授课 IELTS 6.5 · 6 个月内体检", "body": [
            _t(["项目", "2027 招生标准"], [
                ["国籍", "外国国籍者 · 持有有效的外国护照"],
                ["学历", "本科以上学历或学士学位"],
                ["年龄", "一般 55 周岁以下 — 长期合作单位推荐或学术能力突出者可放宽"],
                ["健康", "身体健康"],
                ["中文授课", "新 HSK 5 级 180 分以上（以中文完成中等·高等教育者免交）"],
                ["英文·日文授课", "无中文要求 · 非英语母语的英文授课申请者 IELTS 6.5 / TOEFL 90 以上"],
                ["中医学背景", "无中医学背景者须有医学或相关科学专业本科教育背景 — 具备自学·研究中医学知识的能力"],
                ["面试", "在华申请人须参加现场面试 — 缺席者不能优先推荐政府·市级奖学金"],
            ]),
            _p("中文授课申请者以新 HSK 5 级 180 分为基本线；以中文完成中等或高等教育者可免交。英文·日文授课申请者不要求中文成绩，但英语非母语的英文授课申请者必须提交 TOEFL 90 分或 IELTS 6.5 分以上成绩。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "12 项 — 申请表（导师意见签名）· 护照·照片·学历学位·成绩单·语言成绩·推荐信 1 封（副教授以上）· 论文成果·申请费凭证·经济担保·无犯罪记录·体检表（奖学金申请者）", "body": [
            _p("先在学校导师目录中确定拟报考导师并取得签名，再在在线申请系统上传以下材料。除中文·英文以外的材料须附公证译文。"),
            _t(["编号", "提交材料"], [
                ["1", "《上海中医药大学外籍研究生申请表》 — 含「导师意见」栏导师签名"],
                ["2", "普通护照扫描件 — 护照信息不可变更，有效期 10 个月以上"],
                ["3", "6 个月内免冠正面照片 — 3.5×5.4cm·626×413 像素·100~500KB"],
                ["4", "最高学历·学位证明扫描件 — 在校生提交在学证明，海外学历必要时公证"],
                ["5", "本科（或以上）成绩单扫描件 — 学校公章，中文·英文以外须公证译文"],
                ["6", "语言成绩扫描件 — HSK 5 级或 TOEFL·IELTS"],
                ["7", "副教授以上专家推荐信 1 封 — 中文或英文"],
                ["8", "已发表论文·学术成果（如有）"],
                ["9", "申请费缴费凭证 — 不退"],
                ["10", "经济担保证明 — 银行存款证明等，或无犯罪·经济书面承诺"],
                ["11", "无犯罪记录证明 — 或学校无犯罪记录书面承诺"],
                ["12", "《外国人体格检查表》 — 仅中国政府奖学金·上海市政府奖学金申请者提交"],
            ]),
            _n("体检表只在中国政府奖学金或上海市政府奖学金申请时提交；普通自费申请人不需要。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "导师确认 → 综合考察综述（2027-04-15 前）→ 网上申请 → 申请费 800 元 → 面试 → 7 月中旬录取通知书", "body": [
            ["ol", [
                "在学校导师目录中联系意向导师，在《上海中医药大学外籍研究生申请表》「导师意见」栏取得导师签名。",
                "完成「综合考察（综述）能力测试」：围绕所报专业、研究方向近 3 年的文献，或导师指定的文献撰写综述，2027 年 4 月 15 日前以邮件发送给拟报考导师与国际教育学院招生办公室。",
                "在学校国际学生在线申请系统填写申请信息、上传申请材料。",
                "缴纳申请费 800 元后正式提交 — 无缴费凭证无效；中国政府奖学金 A 类获得者免申请费。",
                "面试由设有导师的学院教务办公室在申请截止后以邮件通知 — 在中国大陆的申请人须现场面试；在海外确实难以现场面试者须提交理由证明并获批准。",
            ]],
            _p("录取综合申请材料、导师意见与面试成绩评定；2027 年 7 月中旬前以邮件发放录取通知书。入学后一般不受理更换导师。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "全日制中文授课 34,000 元/年 · 英文·日文授课 51,000 元/年 · 申请费 800 元（不退）· 保险 800 元/年（全员强制）", "body": [
            _t(["项目", "2027 标准（元）"], [
                ["学费 — 全日制 中文授课", "34,000 元 / 年"],
                ["学费 — 全日制 英文·日文授课", "51,000 元 / 年"],
                ["学费 — 非全日制 中文授课", "51,000 元 / 年"],
                ["学费 — 非全日制 英文·日文授课", "60,000 元 / 年"],
                ["申请费", "800 元（不退）"],
                ["保险", "800 元 / 年（全员强制参保）"],
                ["学费包含", "授课·临床实践·导师指导·论文评审 — 教材·住宿·医疗费另计"],
                ["住宿", "校内宿舍（2027 年 7 月中旬前公布分配）或经学校批准自费校外住宿"],
            ]),
            _p("学费含理论授课、临床实践、导师指导与论文评审费用；教材费、住宿费、医疗费另计。校内宿舍分配于 2027 年 7 月中旬公布，校外住宿须经学校批准并由本人承担费用。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金 · 上海市政府奖学金（A 类·B 类）· 上海中医药大学校级奖学金", "body": [
            _p("2027 年外籍硕士可申请中国政府奖学金、上海市政府奖学金（A 类·B 类）和上海中医药大学校级奖学金。奖学金申请者同样须缴纳申请费、网上报名，并经过资格审查与面试。中国政府奖学金资助学费、医疗保险、校内住宿及生活费，预录取通知书向国际教育学院招生办公室咨询；上海市政府奖学金 A 类·B 类经缴费、网上申请、资格审查、面试后选拔；校级奖学金条件见国际教育学院奖学金介绍页。"),
            _t(["奖学金", "2027 说明"], [
                ["中国政府奖学金", "学费·医疗保险·校内住宿·生活费 — 预录取通知书向国际教育学院招生办公室咨询"],
                ["上海市政府奖学金", "A 类·B 类 — 须缴费、网上申请、资格审查、面试"],
                ["上海中医药大学校级奖学金", "学校国际教育学院奖学金介绍页"],
                ["共同", "奖学金申请者同样须缴纳申请费、网上报名并经过资格审查·面试"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1956 年创建 · 新中国最早的中医药高等院校之一 · 双一流 · 中医学·中药学 双一流建设学科 · 3 个学科 A+ · 直属附属医院 3 所", "body": [
            _t(["项目", "上海中医药大学（SHUTCM）"], [
                ["位置", "上海市浦东新区张江科学城核心区域 — 校园 500 余亩"],
                ["创建", "1956 年 — 新中国最早的中医药高等教育机构 4 所之一"],
                ["性质", "教育部·国家中医药管理局·上海市人民政府共建 · 国家「双一流」建设高校 · 上海市重点建设高水平大学"],
                ["学科", "中医学·中药学 国家双一流建设学科（连续入选）· 第四轮学科评估 中医学·中药学·中西医结合 3 个学科 A+"],
                ["重点学科", "国家重点学科 4 个 — 中医外科学·中药学·中医内科学·中医骨伤科学"],
                ["师资", "教职工 1,300 余人 — 两院院士 3 名·国医大师 3 名·国家级高层次人才 99 名"],
                ["学生", "全日制在校生约 1 万人"],
                ["附属医院", "附属医院 10 所（龙华·曙光·岳阳 3 所直属）— 覆盖上海市所有三级中医·中西医结合医院 · 床位 8,654 张 · 年诊疗约 2,118 万人次"],
                ["国际", "20 余个国家和地区 50 余所海外大学·机构合作 · 世界卫生组织（WHO）传统医学合作中心 · ISO/TC-249 中医药技术委员会秘书处"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 international master's (full-time) · 3 years · Chinese and English taught, some in Japanese · application 1 December 2026 – 15 May 2027 · tuition 34,000 / 51,000 RMB a year", "body": [
            _t(["Item", "2027 SHUTCM international master's"], [
                ["Mode", "International master's — full-time (the part-time mode is open only to students of Chinese-foreign joint programme partner universities)"],
                ["Duration", "3 years (up to 5 including leave and retained status)"],
                ["Language of instruction", "Chinese and English (some supervision and training in Japanese)"],
                ["Application period", "1 December 2026 – 15 May 2027"],
                ["Eligibility", "Foreign nationality · bachelor's degree or higher · generally under 55 · good health"],
                ["Language", "Chinese-taught new HSK Level 5 180+ · English-taught IELTS 6.5 / TOEFL 90"],
                ["Tuition", "Full-time Chinese-taught 34,000 RMB a year · English- and Japanese-taught 51,000 RMB a year"],
                ["Application fee", "800 RMB (non-refundable)"],
                ["Location", "Zhangjiang, Pudong New Area, Shanghai"],
            ]),
            _p("The 2027 international master's is offered full-time and part-time (in-service). The part-time mode is open only to students of partner universities in Chinese-foreign joint programmes; general applicants apply full-time. Teaching and supervision are in Chinese and English, with some places also in Japanese. A change of supervisor is generally not accepted after enrolment."),
            _n("The list of majors and research directions follows the school's annual admissions catalogue published by the International Education College; contact the intended supervisor before applying."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Foreign nationality · bachelor's degree · generally under 55 · Chinese-taught HSK Level 5 180 / English-taught IELTS 6.5 · medical check within 6 months", "body": [
            _t(["Item", "2027 standard"], [
                ["Nationality", "Foreign national · holding a valid foreign passport"],
                ["Education", "Bachelor's degree or higher"],
                ["Age", "Generally under 55 — relaxed for those recommended by long-term partner institutions or with outstanding academic ability"],
                ["Health", "Good health"],
                ["Chinese-taught", "New HSK Level 5 180 or above (waived for those who completed secondary or higher education in Chinese)"],
                ["English- and Japanese-taught", "No Chinese requirement · non-native English speakers applying to English-taught programmes need IELTS 6.5 / TOEFL 90+"],
                ["TCM background", "Applicants without a TCM background need a bachelor's education in medicine or a related science — able to study and research TCM knowledge independently"],
                ["Interview", "Applicants in China must attend the interview in person — absence forfeits priority recommendation for government and municipal scholarships"],
            ]),
            _p("Chinese-taught applicants need new HSK Level 5 with 180 as the baseline, waived for those whose secondary or higher education was in Chinese. English- and Japanese-taught applicants need no Chinese score, but non-native English speakers applying to English-taught programmes must submit TOEFL 90 or IELTS 6.5 or above."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "12 items — application form (supervisor's signature) · passport · photo · degree · transcripts · language score · 1 recommendation letter (associate professor+) · papers · fee receipt · financial guarantee · non-criminal record · medical form (scholarship applicants)", "body": [
            _p("First choose a supervisor from the school's supervisor directory and obtain the signature, then upload the following documents in the online application system. Documents in languages other than Chinese or English need notarised translations."),
            _t(["No.", "Documents"], [
                ["1", "SHUTCM International Graduate Application Form — with the supervisor's signature in the 'supervisor's opinion' field"],
                ["2", "Ordinary passport scan — passport details unchangeable, valid for 10+ months"],
                ["3", "Front-facing photo taken within 6 months — 3.5×5.4cm, 626×413 px, 100–500KB"],
                ["4", "Highest education and degree certificates — current students submit proof of enrolment; overseas degrees notarised if required"],
                ["5", "Bachelor's (or higher) transcripts — school seal; notarised translation if not in Chinese or English"],
                ["6", "Language score — HSK Level 5 or TOEFL·IELTS"],
                ["7", "1 recommendation letter from an expert at associate professor level or above — Chinese or English"],
                ["8", "Published papers and academic achievements (if any)"],
                ["9", "Proof of application fee payment — non-refundable"],
                ["10", "Financial guarantee — bank deposit certificate or similar, or written pledge"],
                ["11", "Non-criminal record certificate — or the school's written non-criminal-record pledge"],
                ["12", "Foreigner Physical Examination Form — only for Chinese Government Scholarship and Shanghai Municipal Government Scholarship applicants"],
            ]),
            _n("The medical form is only submitted for the Chinese Government Scholarship or Shanghai Municipal Government Scholarship; self-funded applicants do not need it."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Supervisor confirmation → review essay (by 15 April 2027) → online application → 800 RMB fee → interview → admission notice by mid-July", "body": [
            ["ol", [
                "Contact the intended supervisor from the supervisor directory and obtain the supervisor's signature in the 'supervisor's opinion' field of the SHUTCM International Graduate Application Form.",
                "Complete the 'comprehensive review (literature review) ability test': write a review of the literature of the last three years in the intended major or research direction, or of the literature assigned by the supervisor, and email it to the supervisor and the admissions office of the International Education College by 15 April 2027.",
                "Fill in the application and upload documents in the university's online application system for international students.",
                "Pay the 800 RMB application fee and submit formally — the application is invalid without the payment receipt; recipients of Chinese Government Scholarship Type A are exempt from the fee.",
                "The academic office of the school that hosts the supervisor notifies the interview by email after the deadline — applicants in mainland China attend in person; those abroad who genuinely cannot must submit a reason with proof and be approved.",
            ]],
            _p("Admission is decided on the documents, the supervisor's opinion and the interview score; admission notices are emailed by mid-July 2027. A change of supervisor is generally not accepted after enrolment."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Full-time Chinese-taught 34,000 RMB a year · English- and Japanese-taught 51,000 RMB a year · application fee 800 RMB (non-refundable) · insurance 800 RMB a year (compulsory for all)", "body": [
            _t(["Item", "2027 standard (RMB)"], [
                ["Tuition — full-time Chinese-taught", "34,000 RMB a year"],
                ["Tuition — full-time English- and Japanese-taught", "51,000 RMB a year"],
                ["Tuition — part-time Chinese-taught", "51,000 RMB a year"],
                ["Tuition — part-time English- and Japanese-taught", "60,000 RMB a year"],
                ["Application fee", "800 RMB (non-refundable)"],
                ["Insurance", "800 RMB a year (compulsory for all students)"],
                ["Tuition covers", "Teaching, clinical practice, supervisor guidance and thesis review — textbooks, accommodation and medical costs extra"],
                ["Accommodation", "On-campus dormitory (allocation announced by mid-July 2027) or off-campus housing at own cost with school approval"],
            ]),
            _p("Tuition covers lectures, clinical practice, supervisor guidance and thesis review; textbooks, accommodation and medical costs are extra. On-campus dormitory allocation is announced by mid-July 2027; off-campus housing needs school approval and is at the student's own cost."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese Government Scholarship · Shanghai Municipal Government Scholarship (Type A and B) · SHUTCM university scholarship", "body": [
            _p("2027 international master's students may apply for the Chinese Government Scholarship, the Shanghai Municipal Government Scholarship (Type A and B) and the SHUTCM university scholarship. Scholarship applicants also pay the application fee, apply online and go through qualification review and interview. The Chinese Government Scholarship covers tuition, medical insurance, on-campus accommodation and a stipend; ask the admissions office of the International Education College about the pre-admission notice. The Shanghai Municipal Government Scholarship Type A and B is selected after fee payment, online application, qualification review and interview; see the International Education College scholarship page for the university scholarship."),
            _t(["Scholarship", "2027 notes"], [
                ["Chinese Government Scholarship", "Tuition, medical insurance, on-campus accommodation and stipend — ask the admissions office of the International Education College for the pre-admission notice"],
                ["Shanghai Municipal Government Scholarship", "Type A and B — fee payment, online application, qualification review and interview required"],
                ["SHUTCM university scholarship", "See the International Education College scholarship page"],
                ["Common", "Scholarship applicants also pay the application fee, apply online and go through qualification review and interview"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Founded 1956 · one of New China's first TCM higher institutions · Double First-Class · Chinese medicine and Chinese pharmacology Double First-Class disciplines · 3 disciplines A+ · 3 direct affiliated hospitals", "body": [
            _t(["Item", "Shanghai University of Traditional Chinese Medicine (SHUTCM)"], [
                ["Location", "Core area of Zhangjiang Science City, Pudong New Area, Shanghai — campus 500+ mu"],
                ["Founded", "1956 — one of New China's first four higher education institutions of traditional Chinese medicine"],
                ["Affiliation", "Co-built by the Ministry of Education, the National Administration of TCM and the Shanghai Municipal Government · national Double First-Class university · Shanghai key high-level university"],
                ["Disciplines", "Chinese medicine and Chinese pharmacology are national Double First-Class disciplines (consecutive selection) · 4th discipline assessment: Chinese medicine, Chinese pharmacology and integrative medicine all A+"],
                ["Key disciplines", "4 national key disciplines — TCM surgery, Chinese pharmacology, TCM internal medicine, TCM orthopaedics"],
                ["Faculty", "1,300+ staff — 3 academicians, 3 national masters of TCM, 99 national high-level talents"],
                ["Students", "About 10,000 full-time students"],
                ["Affiliated hospitals", "10 affiliated hospitals (3 direct — Longhua, Shuguang, Yueyang) — covering every tertiary TCM and integrative hospital in Shanghai · 8,654 beds · about 21.18 million outpatient visits a year"],
                ["International", "Partnerships with 50+ overseas universities and institutions in 20+ countries and regions · WHO Collaborating Centre for Traditional Medicine · secretariat of ISO/TC-249 (TCM technical committee)"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/227", "label_zh": "다음 카페 요강 글 (V6Iw/227)", "label_en": "Cafe post (V6Iw/227)", "kind": "cafe"},
    ],
}


SUES = {
    "slug": "sues-grad-2027",
    "cat": "grad",
    "order": 228,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/228",
    "checked": "2026. 12. 29",
    "title_zh": "上海工程技术大学 2027 年国际学生硕士招生 — 23 个专业，6 月 15 日截止，学费 25,000 元/年，SUES 奖学金学费·综合保险全免",
    "title_en": "Shanghai University of Engineering Science 2027 International Master's Admission — 23 majors, deadline 15 June 2027, tuition 25,000 RMB a year, SUES Scholarship covers tuition and insurance in full",
    "crumb_zh": "上海工程技术大学 国际学生硕士（2027）",
    "crumb_en": "Shanghai University of Engineering Science — International Master's (2027)",
    "eyebrow_zh": "上海·松江·长宁·虹口 3 个校区（校园约 1,500 亩）· 1978 年上海交通大学机电分校起步 → 1985 年教育部批准建校 → 2003 年上海市高级技工学校并入 · 上海市政府设立的公立大学 · 教育部「卓越工程师教育培养计划」首批试点 · 上海市高水平地方应用型大学试点建设 · 教学机构 19 个·一级学科博士点 1·一级学科硕士点 15·专业硕士点 12·本科专业 64 个 · 全日制 26,500 余人（研究生 6,000 余人）· 教职工 2,000 余人（专任教师 1,560 余人） / 2027 国际学生硕士 · 学制 2~3 年 · 中文授课 22 个·英文授课 1 个 共 23 个专业 / 申请 2027-01-01 ~ 06-15（自费）· SUES 奖学金 2027-01-01 ~ 05-20 / 非中国国籍·健康·学士以上·22~35 周岁 · 中文授课 HSK 4 级 180 · 英文授课 IELTS 6.0 / TOEFL iBT 70 / 学费 25,000 元/学年 · MBA 全程 168,000·工程管理专业硕士全程 98,000 · 报名费 400 元（不退）· 综合保险 800 元/学年 · 宿舍 4 人间 1,200 元/学年 · SUES 奖学金 学费·综合保险全免",
    "eyebrow_en": "SONGJIANG · CHANGNING · HONGKOU, SHANGHAI (3 CAMPUSES, ABOUT 1,500 MU) · FROM THE SHANGHAI JIAOTONG UNIVERSITY ELECTRICAL BRANCH IN 1978 → APPROVED BY THE MINISTRY OF EDUCATION IN 1985 → SHANGHAI HIGHER TECHNICAL SCHOOL MERGED IN 2003 · PUBLIC UNIVERSITY RUN BY THE SHANGHAI MUNICIPAL GOVERNMENT · FIRST PILOT OF THE MINISTRY OF EDUCATION'S EXCELLENT ENGINEER EDUCATION AND TRAINING PROGRAMME · PILOT OF SHANGHAI HIGH-LEVEL LOCAL APPLICATION-ORIENTED UNIVERSITIES · 19 TEACHING UNITS · 1 FIRST-LEVEL DOCTORAL DISCIPLINE · 15 FIRST-LEVEL MASTER'S DISCIPLINES · 12 PROFESSIONAL MASTER'S DEGREES · 64 UNDERGRADUATE MAJORS · 26,500+ FULL-TIME STUDENTS (6,000+ POSTGRADUATE) · 2,000+ STAFF (1,560+ FULL-TIME TEACHERS) / 2027 INTERNATIONAL MASTER'S · 2–3 YEARS · 23 MAJORS: 22 CHINESE-TAUGHT AND 1 ENGLISH-TAUGHT / APPLICATION 1 JANUARY – 15 JUNE 2027 (SELF-FUNDED) · SUES SCHOLARSHIP 1 JANUARY – 20 MAY 2027 / NON-CHINESE NATIONALITY · GOOD HEALTH · BACHELOR'S OR ABOVE · AGED 22–35 · CHINESE-TAUGHT HSK LEVEL 4 180 · ENGLISH-TAUGHT IELTS 6.0 / TOEFL iBT 70 / TUITION 25,000 RMB A YEAR · MBA 168,000 TOTAL · ENGINEERING MANAGEMENT PROFESSIONAL MASTER'S 98,000 TOTAL · REGISTRATION FEE 400 RMB (NON-REFUNDABLE) · COMPREHENSIVE INSURANCE 800 RMB A YEAR · DORMITORY QUADRUPLE 1,200 RMB A YEAR · SUES SCHOLARSHIP COVERS TUITION AND INSURANCE IN FULL",
    "h1_zh": "上海工程技术大学 2027 年国际学生硕士招生",
    "h1_en": "Shanghai University of Engineering Science: 2027 International Master's Admission",
    "sub_zh": "上海·松江·长宁·虹口 · 1978 年交通大学机电分校起步 · 1985 年建校 · 上海市属公立 · 教育部「卓越工程师教育培养计划」首批试点 · 学制 2~3 年 · 2027-01-01 ~ 06-15（SUES 奖学金 05-20）· HSK 4 级 180 / IELTS 6.0 · 学费 25,000 元/年",
    "sub_en": "Songjiang, Changning and Hongkou, Shanghai · from the 1978 Jiaotong University electrical branch · founded 1985 · public university of the Shanghai Municipality · first pilot of the Ministry of Education's Excellent Engineer Education and Training Programme · 2–3 years · 1 January – 15 June 2027 (SUES Scholarship to 20 May) · HSK Level 4 180 / IELTS 6.0 · tuition 25,000 RMB a year",
    "desc_zh": "上海工程技术大学 2027 年国际学生硕士招生：23 个硕士专业（中文授课 22 个、英文授课 1 个），学制 2~3 年。自费申请 2027 年 1 月 1 日至 6 月 15 日，SUES 奖学金 1 月 1 日至 5 月 20 日。学士以上、22~35 周岁，中文授课 HSK 4 级 180，英文授课 IELTS 6.0 或 TOEFL iBT 70。学费 25,000 元/学年，MBA 全程 168,000 元，工程管理专业硕士全程 98,000 元。SUES 奖学金覆盖学费与综合保险。",
    "desc_en": "Shanghai University of Engineering Science 2027 international master's admission: 23 master's majors (22 Chinese-taught, 1 English-taught) over 2–3 years. Self-funded applications run 1 January to 15 June 2027; SUES Scholarship 1 January to 20 May. Bachelor's degree or above, aged 22–35; HSK Level 4 180 for Chinese-taught, IELTS 6.0 or TOEFL iBT 70 for English-taught. Tuition 25,000 RMB a year; MBA 168,000 RMB total; Engineering Management professional master's 98,000 RMB total. The SUES Scholarship covers tuition and comprehensive insurance.",
    "lead_zh": "**上海工程技术大学（Shanghai University of Engineering Science, SUES）2027 年国际学生硕士招生**。学校是**上海市政府设立的公立大学**，前身是 **1978 年**的上海交通大学机电分校与华东纺织工学院分院，**1985 年**经教育部批准正式建校，2003 年上海市高级技工学校并入；主校区在**上海市松江区龙腾路 333 号**，另有长宁校区（长宁区仙霞路 350 号）和虹口校区（虹口区逸仙路 88 号），校园面积约 1,500 亩。学校是教育部「**卓越工程师教育培养计划**」首批试点高校、上海市「**高水平地方应用型大学**」试点建设单位，以「**工程 × 经营 × 设计**」融合为特色；设教学机构 19 个，一级学科博士点 1 个、一级学科硕士点 15 个、专业硕士点 12 个、本科专业 64 个，全日制学生 26,500 余人（研究生 6,000 余人），教职工 2,000 余人（专任教师 1,560 余人）；2025 软科中国最好学科排名中设计学、机械工程、工商管理、统计学、马克思主义理论 5 个学科上榜。**2027 年国际学生硕士**在 9 个学院开设 **23 个专业**（**中文授课 22 个、英文授课 1 个**——设计学院「设计（产品设计）专业硕士」），学制 **2~3 年**（专业硕士 2 年或 3 年，一般硕士多为 3 年），每年 9 月入学。**申请**：自费 **2027 年 1 月 1 日至 6 月 15 日**，**SUES 奖学金 1 月 1 日至 5 月 20 日**。**资格**：非中国国籍、身体健康、**学士学位以上**、**22~35 周岁**（本科 18~25 周岁，16~18 周岁提交监护人保证书）；中文授课 **HSK 4 级 180 分以上**（在中国以中文完成本科者可免），英文授课英语母语或 **IELTS 6.0、TOEFL iBT 70** 以上等。**费用**：学费 **25,000 元/学年**（MBA 全程 168,000 元、工程管理专业硕士全程 98,000 元），注册费 **400 元**（不退），综合保险 800 元/学年，4 人间宿舍 1,200 元/学年。**奖学金**：**SUES 奖学金**全额资助学费与综合保险。",
    "lead_en": "**Shanghai University of Engineering Science (SUES) 2027 international master's admission**. SUES is a **public university run by the Shanghai Municipal Government**. Its roots are the **1978** Shanghai Jiaotong University electrical branch and the branch of the East China Textile Engineering Institute; it was formally founded by Ministry of Education approval in **1985**, and the Shanghai Higher Technical School merged in 2003. The main campus is at **333 Longteng Road, Songjiang District, Shanghai**, with the Changning campus (350 Xianxia Road) and Hongkou campus (88 Yixian Road); the campuses cover about 1,500 mu. SUES is a first pilot of the Ministry of Education's **Excellent Engineer Education and Training Programme** and a pilot of Shanghai's **high-level local application-oriented universities**, known for integrating **engineering, management and design**. It has 19 teaching units, 1 first-level doctoral discipline, 15 first-level master's disciplines, 12 professional master's degrees and 64 undergraduate majors, with 26,500+ full-time students (6,000+ postgraduate) and 2,000+ staff (1,560+ full-time teachers); in the 2025 ShanghaiRanking Best Chinese Disciplines, design, mechanical engineering, business administration, statistics and Marxist theory were listed. The **2027 international master's** offers **23 majors in 9 schools** (**22 Chinese-taught, 1 English-taught** — the Design School's professional master's in Design (Product Design)) over **2–3 years** (professional master's 2 or 3 years, academic master's mostly 3), starting each September. **Applications**: self-funded **1 January – 15 June 2027**; **SUES Scholarship 1 January – 20 May 2027**. **Eligibility**: non-Chinese nationality, good health, **bachelor's degree or above**, **aged 22–35** (undergraduate 18–25; 16–18 with a guardian's guarantee); Chinese-taught **HSK Level 4 180+** (waived for those who completed a Chinese-taught bachelor's in China); English-taught native English speaker or **IELTS 6.0 / TOEFL iBT 70** or above. **Costs**: tuition **25,000 RMB a year** (MBA 168,000 RMB total; Engineering Management professional master's 98,000 RMB total), registration fee **400 RMB** (non-refundable), comprehensive insurance 800 RMB a year, quadruple dormitory 1,200 RMB a year. **Scholarship**: the **SUES Scholarship** covers tuition and comprehensive insurance in full.",
    "tags_zh": [
        "2027 · 国际学生硕士 · 9 个学院 23 个专业（中文授课 22 个·英文授课 1 个：设计学院「设计（产品设计）专业硕士」）· 学制 2~3 年 · 自费 2027-01-01 ~ 06-15 · SUES 奖学金 2027-01-01 ~ 05-20 · 每年 9 月入学",
        "非中国国籍·身体健康·学士学位以上 · 硕士 22~35 周岁（本科 18~25 周岁，16~18 周岁提交监护人保证书）· 中文授课 HSK 4 级 180 分以上（中国境内中文授课本科毕业者免）· 英文授课 英语母语·IELTS 6.0·TOEFL iBT 70·SUES 英语测试合格·英文授课本科毕业 中之一",
        "材料 13 项：学士学位证·本科毕业证·本科成绩单 · 语言证明 · 学习计划书 500 词以上（按报考授课语言撰写）· 护照复印件（有效期 2028-02-28 以后）· 6 个月内照片 · 推荐信 2 封（副教授以上）· 申请承诺书（Application Commitment Letter）· 财务保证证明或承诺 · 无犯罪记录证明或承诺 · 出生证明或亲属关系证明 · 设计作品集（仅英文授课硕士）· 《外国人体格检查表》· 补充材料",
        "学费 25,000 元/学年（MBA 全程 168,000 元·工程管理专业硕士全程 98,000 元）· 注册费 400 元（不退）· 综合保险 800 元/学年 · 4 人间宿舍 1,200 元/学年 · SUES 奖学金 学费·综合保险全免（获中国政府或其他机构奖学金者不可申请·须每年评估）· 录取后 9 月注册",
    ],
    "tags_en": [
        "2027 · international master's · 23 majors in 9 schools (22 Chinese-taught · 1 English-taught: the Design School's professional master's in Design (Product Design)) · 2–3 years · self-funded 1 January – 15 June 2027 · SUES Scholarship 1 January – 20 May 2027 · September entry",
        "Non-Chinese nationality · good health · bachelor's degree or above · aged 22–35 for master's (undergraduate 18–25; 16–18 with guardian's guarantee) · Chinese-taught HSK Level 4 180+ (waived for a Chinese-taught bachelor's in China) · English-taught: native speaker · IELTS 6.0 · TOEFL iBT 70 · SUES English test · English-taught bachelor's — one of these",
        "13 documents: bachelor's degree certificate · graduation certificate · undergraduate transcripts · language certificate · study plan 500+ words in the language of instruction · passport copy (valid after 28 February 2028) · photo within 6 months · 2 recommendation letters (associate professor or above) · Application Commitment Letter · financial guarantee or pledge · non-criminal record or pledge · birth certificate or proof of family relationship · design portfolio (English-taught master's only) · Foreigner Physical Examination Form · supplementary documents",
        "Tuition 25,000 RMB a year (MBA 168,000 total · Engineering Management professional master's 98,000 total) · registration fee 400 RMB (non-refundable) · comprehensive insurance 800 RMB a year · quadruple dormitory 1,200 RMB a year · SUES Scholarship: tuition and comprehensive insurance in full (not available to holders of Chinese government or other institutional scholarships · annual review) · September registration after admission",
    ],
    "facts_zh": [
        ["学校", "**上海工程技术大学（Shanghai University of Engineering Science, SUES）** · 上海市松江区龙腾路 333 号 主校区 · 长宁区仙霞路 350 号 · 虹口区逸仙路 88 号 · 校园约 1,500 亩 · 1978 年上海交通大学机电分校·华东纺织工学院分院起步 → 1985 年教育部批准建校 → 2003 年上海市高级技工学校并入 · 上海市政府公立大学 · 教育部「卓越工程师教育培养计划」首批试点 · 上海市「高水平地方应用型大学」试点建设单位 · 教学机构 19 个·一级学科博士点 1·一级学科硕士点 15·专业硕士点 12·本科专业 64 个 · 全日制 26,500 余人（研究生 6,000 余人）· 教职工 2,000 余人（专任教师 1,560 余人）"],
        ["项目", "**2027 年国际学生硕士** — 9 个学院 23 个专业：**中文授课 22 个 · 英文授课 1 个**（设计学院 设计（产品设计）专业硕士）· 学制 2~3 年 · 每年 9 月入学"],
        ["申请时间", "**自费 2027-01-01 ~ 06-15** · **SUES 奖学金 2027-01-01 ~ 05-20** · 学校在线申请系统 · 材料审核 → 专业入学考核 → 原件核验 → 9 月注册"],
        ["申请资格", "非中国国籍 · 身体健康 · **学士学位以上** · **22~35 周岁**（本科 18~25 周岁，16~18 周岁提交监护人保证书）· 中文授课 **HSK 4 级 180 分以上**（中国境内中文授课本科毕业者免）· 英文授课 英语母语·IELTS 6.0·TOEFL iBT 70·SUES 英语测试合格·英文授课本科毕业 中之一"],
        ["申请材料", "13 项 — 学士学位证·本科毕业证·本科成绩单 · 语言证明 · 学习计划书 500 词以上（按报考授课语言）· 护照复印件（有效期 2028-02-28 以后）· 6 个月内照片 · 推荐信 2 封（副教授以上）· 申请承诺书 · 财务保证证明或承诺 · 无犯罪记录证明或承诺 · 出生证明或亲属关系证明 · 设计作品集（仅英文授课硕士）· 《外国人体格检查表》· 补充材料"],
        ["费用", "**学费 25,000 元/学年** · MBA 全程 168,000 元 · 工程管理专业硕士全程 98,000 元 · **注册费 400 元（不退）** · 综合保险 800 元/学年 · 4 人间宿舍 1,200 元/学年（保险·宿舍费另缴）"],
        ["奖学金", "**SUES 奖学金** — 学费与综合保险全额资助 · 须符合入学资格与学校·专业入学条件，学业·综合成绩优秀 · 已获中国政府或其他机构奖学金者不可申请 · 下一学年续领须每年评估通过 · 申请 2027-01-01 ~ 05-20"],
    ],
    "facts_en": [
        ["University", "**Shanghai University of Engineering Science (SUES)** · main campus 333 Longteng Road, Songjiang District, Shanghai · 350 Xianxia Road, Changning · 88 Yixian Road, Hongkou · about 1,500 mu · from the 1978 Shanghai Jiaotong University electrical branch and East China Textile Engineering Institute branch → Ministry of Education approval 1985 → Shanghai Higher Technical School merged 2003 · public university of the Shanghai Municipality · first pilot of the Ministry of Education's Excellent Engineer Education and Training Programme · pilot of Shanghai high-level local application-oriented universities · 19 teaching units, 1 first-level doctoral discipline, 15 first-level master's disciplines, 12 professional master's degrees, 64 undergraduate majors · 26,500+ full-time students (6,000+ postgraduate) · 2,000+ staff (1,560+ full-time teachers)"],
        ["Programme", "**2027 international master's** — 23 majors in 9 schools: **22 Chinese-taught, 1 English-taught** (Design School, professional master's in Design (Product Design)) · 2–3 years · September entry each year"],
        ["Timeline", "**Self-funded 1 January – 15 June 2027** · **SUES Scholarship 1 January – 20 May 2027** · school online application system · document review → programme admission assessment → original document verification → September registration"],
        ["Eligibility", "Non-Chinese nationality · good health · **bachelor's degree or above** · **aged 22–35** (undergraduate 18–25; 16–18 with guardian's guarantee) · Chinese-taught **HSK Level 4 180+** (waived for a Chinese-taught bachelor's in China) · English-taught: native English speaker · IELTS 6.0 · TOEFL iBT 70 · SUES English test · English-taught bachelor's — one of these"],
        ["Documents", "13 items — bachelor's degree certificate, graduation certificate and undergraduate transcripts · language certificate · study plan of 500+ words in the language of instruction · passport copy (valid after 28 February 2028) · photo within 6 months · 2 recommendation letters (associate professor or above) · Application Commitment Letter · financial guarantee or pledge · non-criminal record or pledge · birth certificate or proof of family relationship · design portfolio (English-taught master's only) · Foreigner Physical Examination Form · supplementary documents"],
        ["Costs", "**Tuition 25,000 RMB a year** · MBA 168,000 RMB total · Engineering Management professional master's 98,000 RMB total · **registration fee 400 RMB (non-refundable)** · comprehensive insurance 800 RMB a year · quadruple dormitory 1,200 RMB a year (insurance and dormitory paid separately)"],
        ["Scholarship", "**SUES Scholarship** — tuition and comprehensive insurance covered in full · must meet admission and programme requirements and have strong academic and overall results · holders of Chinese government or other institutional scholarships may not apply · annual review to renew · apply 1 January – 20 May 2027"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 国际学生硕士 · 9 个学院 23 个专业（中文授课 22 个·英文授课 1 个）· 学制 2~3 年 · 自费 01-01 ~ 06-15 · SUES 奖学金 01-01 ~ 05-20", "body": [
            _t(["项目", "2027 上海工程技术大学国际学生硕士"], [
                ["招生类别", "本科 · 硕士（2027 学年 9 月入学）"],
                ["硕士专业", "23 个 — 中文授课 22 个 · 英文授课 1 个"],
                ["学制", "硕士 2~3 年"],
                ["申请资格", "非中国国籍 · 身体健康 · 学士学位以上"],
                ["年龄", "硕士 22~35 周岁（本科 18~25 周岁）"],
                ["语言", "中文授课 HSK 4 级 180 分以上 · 英文授课 IELTS 6.0 / TOEFL iBT 70 以上"],
                ["申请期间", "2027-01-01 ~ 06-15（自费）· SUES 奖学金 2027-01-01 ~ 05-20"],
                ["学费", "硕士 25,000 元/学年 — MBA 全程 168,000 元 · 工程管理专业硕士全程 98,000 元"],
                ["位置", "上海市松江区·长宁区·虹口区"],
            ]),
            _t(["学院", "2027 硕士专业"], [
                ["机械·汽车工程学院", "机械工程 · 机械工程（专业硕士）· 能源动力（专业硕士）"],
                ["电子·电气工程学院", "控制科学与工程 · 智能科学与技术 · 电子信息（专业硕士）· 集成电路科学与工程 · 能源动力（电气工程方向）（专业硕士）"],
                ["管理学院", "工商管理 · 行政管理"],
                ["化学·化学工程学院", "化学工程与技术 · 药学 · 资源与环境（专业硕士）· 生物与医药（专业硕士）"],
                ["材料科学与工程学院", "材料科学与工程"],
                ["设计学院", "设计学 · 设计（专业硕士）· 设计（产品设计）（专业硕士·英文授课）"],
                ["航空运输学院", "交通运输（专业硕士）"],
                ["纺织·服装学院", "纺织科学与工程 · 设计（服装·服饰设计）（专业硕士）"],
                ["城市轨道交通学院", "交通运输工程 · 交通运输（专业硕士）"],
            ]),
            _n("英文授课仅设计学院「设计（产品设计）专业硕士」1 个专业，申请时须提交以往设计作品集；专业硕士学制为 2 年或 3 年，一般硕士多为 3 年。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "非中国国籍 · 学士以上 · 22~35 周岁 · 中文授课 HSK 4 级 180 / 英文授课 IELTS 6.0 · 身体健康", "body": [
            _t(["项目", "2027 招生标准"], [
                ["国籍", "非中华人民共和国国籍的外国国籍者 — 遵守教育部《学校招收国际学生管理办法》等规定"],
                ["年龄", "硕士 22~35 周岁 · 本科 18~25 周岁（16~18 周岁提交监护人保证书）"],
                ["学历", "硕士 学士学位以上 · 本科 高中毕业以上"],
                ["语言 — 中文授课", "HSK 4 级 180 分以上 — 在中国境内中文授课本科毕业者免"],
                ["语言 — 英文授课", "英语母语 · IELTS 6.0 · TOEFL iBT 70 · SUES 英语测试合格 · 英文授课本科毕业 中之一"],
                ["健康", "身体健康 — 录取后注册时核验原件"],
            ]),
            _p("硕士申请者提交学士学位证、本科毕业证与本科成绩单。中文授课硕士须 HSK 4 级 180 分以上；英文授课硕士须满足英语母语、IELTS 6.0、TOEFL iBT 70、SUES 英语测试合格或英文授课本科毕业中的一项。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "13 项 — 学位证·毕业证·成绩单 · 语言证明 · 学习计划书 500 词 · 护照（2028-02-28 以后）· 照片 · 推荐信 2 封（副教授以上）· 申请承诺书 · 财务保证 · 无犯罪记录 · 出生·亲属关系证明 · 作品集（英文授课）· 体检表", "body": [
            _p("申请材料在学校在线申请系统上传。硕士申请者基本材料为学士学位证·本科毕业证·本科成绩单、语言证明、500 词以上学习计划书（按报考授课语言撰写）、护照复印件（有效期 2028 年 2 月 28 日以后）、6 个月内照片、副教授以上推荐信 2 封。"),
            _t(["编号", "提交材料（硕士）"], [
                ["1", "学士学位证 · 本科毕业证 · 本科成绩单"],
                ["2", "语言证明 — HSK 4 级以上或 IELTS·TOEFL 等英语成绩"],
                ["3", "学习计划书 — 500 词以上，按报考授课语言撰写"],
                ["4", "护照复印件 — 有效期 2028 年 2 月 28 日以后"],
                ["5", "6 个月内照片（电子版）"],
                ["6", "推荐信 2 封 — 副教授以上"],
                ["7", "申请承诺书（Application Commitment Letter）"],
                ["8", "财务保证证明或承诺"],
                ["9", "无犯罪记录证明或承诺"],
                ["10", "出生证明或亲属关系证明"],
                ["11", "以往设计作品集 — 仅英文授课硕士"],
                ["12", "《外国人体格检查表》 — 指定格式"],
                ["13", "补充材料 — 学校要求时"],
            ]),
            _p("材料审核后参加与专业对应的入学考核；审核过程中可要求补充材料，录取后核验原件并于 9 月注册。"),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 25,000 元/学年 · MBA 全程 168,000 元 · 工程管理专业硕士全程 98,000 元 · 注册费 400 元（不退）· 综合保险 800 元/学年 · 4 人间宿舍 1,200 元/学年", "body": [
            _t(["项目", "2027 标准"], [
                ["学费 — 其他硕士专业", "25,000 元 / 学年"],
                ["学费 — MBA", "168,000 元 / 全程"],
                ["学费 — 工程管理专业硕士", "98,000 元 / 全程"],
                ["注册费", "400 元（不退）"],
                ["综合保险", "800 元 / 学年"],
                ["宿舍", "1,200 元 / 学年（4 人间）"],
            ]),
            _p("硕士学费大多数专业为每学年 25,000 元；MBA 全程 168,000 元，工程管理（Engineering Management）专业硕士全程 98,000 元。注册费 400 元不退；综合保险每学年 800 元，4 人间宿舍每学年 1,200 元，保险与宿舍费与学费分开缴纳。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "SUES 奖学金 — 学费与综合保险全额资助 · 申请 2027-01-01 ~ 05-20 · 须每年评估", "body": [
            _p("SUES 奖学金资助学费与综合保险全额。申请者须具备入学资格并满足学校·专业入学条件，学业与综合成绩优秀；已获得中国政府或其他机构奖学金的人员不能申请。下一学年续领须每年通过评估。申请期间为 2027 年 1 月 1 日至 5 月 20 日。"),
            _t(["奖学金", "2027 说明"], [
                ["资助内容", "SUES 奖学金 — 学费与综合保险全额资助"],
                ["申请资格", "符合入学资格与学校·专业入学条件，学业·综合成绩优秀"],
                ["限制", "已获中国政府或其他机构奖学金者不可申请"],
                ["续领条件", "下一学年续领须每年评估通过"],
                ["申请期间", "2027 年 1 月 1 日 ~ 5 月 20 日"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1978 年交通大学机电分校起步 · 1985 年建校 · 上海市属公立 · 教育部「卓越工程师教育培养计划」首批试点 · 「工程 × 经营 × 设计」融合", "body": [
            _t(["项目", "上海工程技术大学（SUES）"], [
                ["位置", "上海市 — 主校区松江区龙腾路 333 号 · 长宁区仙霞路 350 号 · 虹口区逸仙路 88 号"],
                ["前身", "1978 年上海交通大学机电分校 · 华东纺织工学院分院"],
                ["建校", "1985 年教育部批准成立上海工程技术大学 · 2003 年上海市高级技工学校并入"],
                ["性质", "上海市政府公立 — 教育部「卓越工程师教育培养计划」首批试点 · 上海市高水平地方应用型大学试点建设单位"],
                ["规模", "教学机构 19 个 · 一级学科博士点 1 个 · 一级学科硕士点 15 个 · 专业硕士点 12 个 · 本科专业 64 个"],
                ["学生·教师", "全日制 26,500 余人（研究生 6,000 余人）· 教职工 2,000 余人（专任教师 1,560 余人）"],
                ["特色", "「工程 × 经营 × 设计」融合 — 2025 软科中国最好学科排名 设计学·机械工程·工商管理·统计学·马克思主义理论 5 个学科上榜"],
            ]),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMMES", "h": "2027 international master's · 23 majors in 9 schools (22 Chinese-taught · 1 English-taught) · 2–3 years · self-funded 01-01 to 06-15 · SUES Scholarship 01-01 to 05-20", "body": [
            _t(["Item", "2027 SUES international master's"], [
                ["Programmes", "Bachelor's · master's (September 2027 entry)"],
                ["Master's majors", "23 — 22 Chinese-taught · 1 English-taught"],
                ["Duration", "Master's 2–3 years"],
                ["Eligibility", "Non-Chinese nationality · good health · bachelor's degree or above"],
                ["Age", "Master's 22–35 (undergraduate 18–25)"],
                ["Language", "Chinese-taught HSK Level 4 180+ · English-taught IELTS 6.0 / TOEFL iBT 70+"],
                ["Application period", "1 January – 15 June 2027 (self-funded) · SUES Scholarship 1 January – 20 May 2027"],
                ["Tuition", "Master's 25,000 RMB a year — MBA 168,000 total · Engineering Management professional master's 98,000 total"],
                ["Location", "Songjiang · Changning · Hongkou, Shanghai"],
            ]),
            _t(["School", "2027 master's majors"], [
                ["Mechanical and Automotive Engineering", "Mechanical Engineering · Mechanical Engineering (professional master's) · Energy and Power (professional master's)"],
                ["Electronic and Electrical Engineering", "Control Science and Engineering · Intelligent Science and Technology · Electronic Information (professional master's) · Integrated Circuit Science and Engineering · Energy and Power (Electrical Engineering direction) (professional master's)"],
                ["Management", "Business Administration · Public Administration"],
                ["Chemistry and Chemical Engineering", "Chemical Engineering and Technology · Pharmacy · Resources and Environment (professional master's) · Biology and Medicine (professional master's)"],
                ["Materials Science and Engineering", "Materials Science and Engineering"],
                ["Design", "Design Studies · Design (professional master's) · Design (Product Design) (professional master's, English-taught)"],
                ["Aviation Transportation", "Transportation (professional master's)"],
                ["Textiles and Fashion", "Textile Science and Engineering · Design (Apparel and Costume Design) (professional master's)"],
                ["Urban Rail Transit", "Transportation Engineering · Transportation (professional master's)"],
            ]),
            _n("Only one English-taught major: the Design School's professional master's in Design (Product Design), which requires a design portfolio. Professional master's programmes run 2 or 3 years; academic master's mostly 3 years."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Non-Chinese nationality · bachelor's or above · aged 22–35 · Chinese-taught HSK Level 4 180 / English-taught IELTS 6.0 · good health", "body": [
            _t(["Item", "2027 standard"], [
                ["Nationality", "Foreign national of non-Chinese nationality — complying with the Ministry of Education's regulations on international students"],
                ["Age", "Master's 22–35 · undergraduate 18–25 (16–18 with guardian's guarantee)"],
                ["Education", "Master's: bachelor's degree or above · undergraduate: high-school diploma or above"],
                ["Language — Chinese-taught", "HSK Level 4 180 or above — waived for a Chinese-taught bachelor's in China"],
                ["Language — English-taught", "Native English speaker · IELTS 6.0 · TOEFL iBT 70 · SUES English test · English-taught bachelor's — one of these"],
                ["Health", "Good health — originals verified at registration after admission"],
            ]),
            _p("Master's applicants submit the bachelor's degree certificate, graduation certificate and undergraduate transcripts. Chinese-taught master's applicants need HSK Level 4 180 or above; English-taught master's applicants meet one of: native English speaker, IELTS 6.0, TOEFL iBT 70, SUES English test, or an English-taught bachelor's degree."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "13 items — degree, graduation certificate and transcripts · language certificate · study plan 500 words · passport (valid after 28 February 2028) · photo · 2 recommendation letters (associate professor+) · Application Commitment Letter · financial guarantee · non-criminal record · birth/family proof · portfolio (English-taught) · medical form", "body": [
            _p("Documents are uploaded in the school's online application system. The basic master's documents are the bachelor's degree certificate, graduation certificate and undergraduate transcripts; language certificate; a study plan of 500+ words in the language of instruction; passport copy (valid after 28 February 2028); a photo within 6 months; and 2 recommendation letters from associate professors or above."),
            _t(["No.", "Documents (master's)"], [
                ["1", "Bachelor's degree certificate · graduation certificate · undergraduate transcripts"],
                ["2", "Language certificate — HSK Level 4 or above, or IELTS·TOEFL and other English scores"],
                ["3", "Study plan — 500+ words in the language of instruction"],
                ["4", "Passport copy — valid after 28 February 2028"],
                ["5", "Photo taken within 6 months (digital)"],
                ["6", "2 recommendation letters — associate professor or above"],
                ["7", "Application Commitment Letter"],
                ["8", "Financial guarantee certificate or pledge"],
                ["9", "Non-criminal record certificate or pledge"],
                ["10", "Birth certificate or proof of family relationship"],
                ["11", "Previous design portfolio — English-taught master's only"],
                ["12", "Foreigner Physical Examination Form — designated format"],
                ["13", "Supplementary documents — when requested by the school"],
            ]),
            _p("After document review the applicant takes the programme admission assessment; extra documents may be requested during review; after admission originals are verified and registration is in September."),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition 25,000 RMB a year · MBA 168,000 total · Engineering Management professional master's 98,000 total · registration fee 400 RMB (non-refundable) · comprehensive insurance 800 RMB a year · quadruple dormitory 1,200 RMB a year", "body": [
            _t(["Item", "2027 standard"], [
                ["Tuition — other master's majors", "25,000 RMB / academic year"],
                ["Tuition — MBA", "168,000 RMB / whole programme"],
                ["Tuition — Engineering Management professional master's", "98,000 RMB / whole programme"],
                ["Registration fee", "400 RMB (non-refundable)"],
                ["Comprehensive insurance", "800 RMB / academic year"],
                ["Dormitory", "1,200 RMB / academic year (quadruple room)"],
            ]),
            _p("Most master's majors cost 25,000 RMB a year; the MBA is 168,000 RMB in total and the Engineering Management professional master's 98,000 RMB in total. The registration fee is 400 RMB and non-refundable; comprehensive insurance is 800 RMB a year and the quadruple dormitory 1,200 RMB a year, paid separately from tuition."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "SUES Scholarship — tuition and comprehensive insurance covered in full · apply 1 January – 20 May 2027 · annual review", "body": [
            _p("The SUES Scholarship covers tuition and comprehensive insurance in full. Applicants must be eligible for admission and meet the school and programme requirements, with strong academic and overall results; holders of Chinese government or other institutional scholarships may not apply. Renewal for the next year requires passing the annual review. Applications run from 1 January to 20 May 2027."),
            _t(["Scholarship", "2027 notes"], [
                ["Benefit", "SUES Scholarship — tuition and comprehensive insurance covered in full"],
                ["Eligibility", "Admission eligibility and school/programme requirements, strong academic and overall results"],
                ["Restriction", "Holders of Chinese government or other institutional scholarships may not apply"],
                ["Renewal", "Annual review each year for the next academic year"],
                ["Application period", "1 January – 20 May 2027"],
            ]),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "From the 1978 Jiaotong University electrical branch · founded 1985 · Shanghai public university · first pilot of the Excellent Engineer Education and Training Programme · engineering × management × design", "body": [
            _t(["Item", "Shanghai University of Engineering Science (SUES)"], [
                ["Location", "Shanghai — main campus 333 Longteng Road, Songjiang · 350 Xianxia Road, Changning · 88 Yixian Road, Hongkou"],
                ["Predecessors", "1978 Shanghai Jiaotong University electrical branch · branch of the East China Textile Engineering Institute"],
                ["Founded", "1985 by Ministry of Education approval as SUES · Shanghai Higher Technical School merged in 2003"],
                ["Affiliation", "Public university of the Shanghai Municipal Government — first pilot of the Ministry of Education's Excellent Engineer Education and Training Programme · pilot of Shanghai high-level local application-oriented universities"],
                ["Scale", "19 teaching units · 1 first-level doctoral discipline · 15 first-level master's disciplines · 12 professional master's degrees · 64 undergraduate majors"],
                ["Students and staff", "26,500+ full-time students (6,000+ postgraduate) · 2,000+ staff (1,560+ full-time teachers)"],
                ["Features", "Engineering × management × design integration — 5 disciplines listed in the 2025 ShanghaiRanking Best Chinese Disciplines: design, mechanical engineering, business administration, statistics, Marxist theory"],
            ]),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/228", "label_zh": "다음 카페 요강 글 (V6Iw/228)", "label_en": "Cafe post (V6Iw/228)", "kind": "cafe"},
    ],
}


PAGES = [SHUTCM, SUES]
