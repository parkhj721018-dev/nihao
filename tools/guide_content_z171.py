# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-31 21:00 동기화분 (학부 1편)

- 中山大学 2027 年国际学生本科 — 카페 V6Iw/303 (undergrad, 2027-02-28)

원문(카페 공개 글)에 있는 값만 실었고, 학교 직통 연락처(전화·메일)와 지원 URL 은 넣지 않았다.
"""


def _t(head, rows):
    return ["table", {"head": head, "rows": rows}]


def _p(s):
    return ["p", s]


def _n(s):
    return ["note", s]


def _l(items):
    return ["list", items]


# ────────────────────────────────────────────────────────────── 中山大学 2027 本科
SYSU_UG = {
    "slug": "sysu-undergrad-2027",
    "cat": "undergrad",
    "order": 183,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/303",
    "checked": "2026. 12. 31",
    "title_zh": "中山大学 2027 年国际学生本科招生简章 — 第一批 2 月 28 日、第二批 4 月 30 日截止，HSK 5 级 180，学费 2.6 万元起，985·双一流",
    "title_en": "Sun Yat-sen University 2027 undergraduate admissions for international students — round 1 closes 28 February, round 2 on 30 April, HSK Level 5 at 180, tuition from 26,000 RMB, 985 and Double First-Class",
    "crumb_zh": "中山大学 2027 国际学生本科",
    "crumb_en": "Sun Yat-sen University — 2027 International Undergraduate",
    "eyebrow_zh": "广州·珠海·深圳 · 中山大学 · 1924 年孙中山先生创办 · 985 工程·211 工程·国家双一流 · 三校区五校园 / 2027 国际学生本科（2027 年 8 月底~9 月初入学）· 中文·英文授课 / 第一批 2027-02-28 截止 · 第二批 2027-04-30 截止 / 69 个专业 — 中文授课 64 个 · 英文授课 5 个（均在珠海校区） / 学费 文科 26,000 · 理工农 33,800 · 医学 48,000 元/年 · 报名费 400 元（不退） / 中文授课 HSK 5 级 180（2025-01-01 之后成绩）· 英文 IELTS 6.0 / TOEFL iBT 80 / 全体 CSCA（来华留学本科入学学业水平测试）必交 / 材料 11 项 · 985·211·双一流 · 双一流学科 11 个 · 附属医院 10 所 · 院士 21 名",
    "eyebrow_en": "GUANGZHOU · ZHUHAI · SHENZHEN · SUN YAT-SEN UNIVERSITY · FOUNDED BY DR SUN YAT-SEN IN 1924 · PROJECT 985 · PROJECT 211 · NATIONAL DOUBLE FIRST-CLASS · FIVE CAMPUSES IN THREE CITIES / 2027 INTERNATIONAL UNDERGRADUATE (ENTRY LATE AUGUST TO EARLY SEPTEMBER 2027) · CHINESE AND ENGLISH / ROUND 1 CLOSES 28 FEBRUARY 2027 · ROUND 2 CLOSES 30 APRIL 2027 / 69 MAJORS — 64 TAUGHT IN CHINESE, 5 IN ENGLISH (ALL AT ZHUHAI CAMPUS) / TUITION HUMANITIES 26,000 · SCIENCE, ENGINEERING AND AGRICULTURE 33,800 · MEDICINE 48,000 RMB A YEAR · 400 RMB APPLICATION FEE (NON-REFUNDABLE) / CHINESE-TAUGHT HSK LEVEL 5 AT 180 (SCORE AFTER 1 JANUARY 2025) · ENGLISH IELTS 6.0 / TOEFL iBT 80 / CSCA REQUIRED FROM ALL / 11 DOCUMENTS · 985 · 211 · DOUBLE FIRST-CLASS · 11 DOUBLE FIRST-CLASS DISCIPLINES · 10 AFFILIATED HOSPITALS · 21 ACADEMICIANS",
    "h1_zh": "中山大学 2027 年国际学生本科招生简章",
    "h1_en": "Sun Yat-sen University: 2027 International Undergraduate Admissions",
    "sub_zh": "广州·珠海·深圳 · 985·211·双一流 · 第一批 2027-02-28、第二批 2027-04-30 截止 · 69 个专业 · 学费 26,000 / 33,800 / 48,000 元/年 · 报名费 400 元不退 · HSK 5 级 180 · 全体 CSCA 必交",
    "sub_en": "Guangzhou · Zhuhai · Shenzhen · 985 · 211 · Double First-Class · round 1 closes 28 February 2027, round 2 on 30 April 2027 · 69 majors · tuition 26,000 / 33,800 / 48,000 RMB a year · 400 RMB non-refundable application fee · HSK Level 5 at 180 · CSCA required from all",
    "desc_zh": "中山大学 2027 年 9 月入学国际学生本科招生简章：第一批 2027 年 2 月 28 日、第二批 2027 年 4 月 30 日截止，报名费 400 元不退。69 个专业，中文授课 64 个、英文授课 5 个（均在珠海校区）。学费文科 26,000 元、理工农 33,800 元、医学 48,000 元/年。中文授课 HSK 5 级 180（2025 年 1 月 1 日之后成绩），英文授课 IELTS 6.0 或 TOEFL iBT 80；全体申请者须交 CSCA 成绩。材料 11 项，中国政府奖学金 TYPE A·B（机构代码 10558）·广东省政府来粤留学生奖学金。",
    "desc_en": "Sun Yat-sen University's 2027 international undergraduate admissions for entry in August–September 2027: round 1 closes on 28 February 2027 and round 2 on 30 April 2027, with a 400 RMB non-refundable fee. 69 majors, 64 taught in Chinese and 5 in English (all at the Zhuhai campus). Tuition is 26,000 RMB (humanities), 33,800 (science, engineering and agriculture) and 48,000 (medicine) a year. Chinese-taught: HSK Level 5 at 180 (score after 1 January 2025); English-taught: IELTS 6.0 or TOEFL iBT 80; every applicant submits a CSCA score. 11 documents, with Chinese Government Scholarship Type A and B (agency code 10558) and the Guangdong Provincial Government Scholarship for international students.",
    "lead_zh": "**中山大学（Sun Yat-sen University, SYSU）2027 年国际学生本科**于 2027 年 8 月底~9 月初入学，广州·珠海·深圳**三校区五校园**办学，是 **985 工程·211 工程·国家双一流** 大学。申请分两批：**第一批 2027 年 2 月 28 日、第二批 2027 年 4 月 30 日截止**，报名费 **400 元（不退）**。2027 年招 **69 个专业**，其中中文授课 64 个、**英文授课 5 个（均在珠海校区）**。**中文授课 HSK 5 级 180 分以上（2025 年 1 月 1 日之后成绩，汉语言专业 HSK 4 级 180）**，**英文授课 IELTS Academic 6.0（单项 5.5）或 TOEFL iBT 80（单项 15）**。**全体申请者须提交 CSCA 成绩**，按专业考中文（文科或理科）、数学及物理或化学。学费文科 **26,000 元**、理工农 **33,800 元**、医学 **48,000 元/年**。",
    "lead_en": "**Sun Yat-sen University (SYSU) opens its 2027 international undergraduate admissions** for entry in late August to early September 2027, across **five campuses in three cities — Guangzhou, Zhuhai and Shenzhen** — as a **Project 985 · Project 211 · national Double First-Class** university. There are two rounds: **round 1 closes on 28 February 2027 and round 2 on 30 April 2027**, with a **400 RMB non-refundable application fee**. The 2027 intake offers **69 majors**, 64 taught in Chinese and **5 taught in English, all at the Zhuhai campus**. The bar is **HSK Level 5 at 180 or above for Chinese-taught majors (score after 1 January 2025; HSK Level 4 at 180 for the Chinese language major)** and **IELTS Academic 6.0 with 5.5 in each band or TOEFL iBT 80 with 15 in each section for English-taught majors**. **Every applicant submits a CSCA score**, testing Chinese (humanities or science), mathematics and, by major, physics or chemistry. Tuition is **26,000 RMB for humanities, 33,800 for science, engineering and agriculture, and 48,000 for medicine a year**.",
    "tags_zh": [
        "2027 年 8 月底~9 月初入学 · 4 年制（医学类 5 年）· 中文·英文授课 · 第一批 2027-02-28 截止 · 第二批 2027-04-30 截止",
        "69 个专业 — 中文授课 64 个 · 英文授课 5 个（均在珠海校区）· 报名费 400 元（不退）",
        "学费 文科 26,000 · 理工农 33,800 · 医学 48,000 元/年 · 临床·基础·口腔·预防医学 5 年制",
        "中文授课 HSK 5 级 180（2025-01-01 之后成绩）· 汉语言专业 HSK 4 级 180 · 英文授课 IELTS Academic 6.0（单项 5.5）或 TOEFL iBT 80（单项 15）",
        "全体 CSCA 必交 — 文科 文科中文+数学 · 理工 理科中文+数学+物理 · 医学 理科中文+数学+化学 · 汉语言专业 HSK 4 级 180 可免中文科目",
        "材料 11 项 — 护照（2027-12-01 之后有效）· 高中毕业以上学历 · 成绩单 · CSCA 成绩报告 · 语言成绩 · 《外国人体格检查表》6 个月 · 出生证明 · 父母国籍·户籍证明（适用者）· 监护人保证书公证（未满 18 周岁）· 辅助证明 · 无犯罪记录证明（6 个月内）",
        "奖学金 中国政府奖学金 TYPE A · 丝绸之路 TYPE B（机构代码 10558）· 广东省政府来粤留学生奖学金（本科新生 10,000 元）· 中大国际学生校级奖学金 · 年度评审",
        "1924 年孙中山先生创办 · 985·211·双一流 · 双一流学科 11 个 · ESI 前 1% 21 个·前 1‰ 16 个 · 院士 21 名 · 附属医院 10 所 · 校内宿舍有限·自费生自行租房 · 保险每年 800 元以上强制",
    ],
    "tags_en": [
        "Entry late August to early September 2027 · four years (five for medicine) · Chinese or English · round 1 closes 28 February 2027 · round 2 closes 30 April 2027",
        "69 majors — 64 in Chinese · 5 in English (all at the Zhuhai campus) · 400 RMB non-refundable application fee",
        "Tuition humanities 26,000 · science, engineering and agriculture 33,800 · medicine 48,000 RMB a year · clinical, basic, dental and preventive medicine take five years",
        "Chinese-taught HSK Level 5 at 180 (score after 2025-01-01) · HSK Level 4 at 180 for the Chinese language major · English-taught IELTS Academic 6.0 (5.5 each band) or TOEFL iBT 80 (15 each section)",
        "CSCA required from all — humanities: Chinese (humanities) plus mathematics · science and engineering: Chinese (science), mathematics and physics · medicine: Chinese (science), mathematics and chemistry · Chinese language major exempt from the Chinese paper with HSK Level 4 at 180",
        "11 documents — passport (valid beyond 2027-12-01) · senior high school graduation or above · transcripts · CSCA score report · language score · Foreigner Physical Examination Form (six months) · birth certificate · parents' nationality and household proof (where applicable) · notarised guardianship (under 18) · supporting proof · police record (within six months)",
        "Scholarships: Chinese Government Scholarship Type A · Silk Road Type B (agency code 10558) · Guangdong Provincial Government Scholarship for international students (10,000 RMB once for new bachelor's students) · SYSU international student scholarship · annual review",
        "Founded by Dr Sun Yat-sen in 1924 · 985 · 211 · Double First-Class · 11 Double First-Class disciplines · 21 ESI top 1% and 16 top 1‰ fields · 21 academicians · 10 affiliated hospitals · limited on-campus rooms, self-funded students rent off campus · insurance from 800 RMB a year, mandatory",
    ],
    "facts_zh": [
        ["学校", "**中山大学（Sun Yat-sen University, SYSU）** · 广州·珠海·深圳 3 个城市「三校区五校园」· 1924 年**孙中山先生亲自创办** · **985 工程 · 211 工程 · 国家「双一流」** · 直属附属医院 10 所 · 第二轮「双一流」建设学科 11 个 · ESI 全球前 1% 学科 21 个、前 1‰ 16 个 · 国家级科研创新平台 39 个、省部级 284 个 · 中国科学院·中国工程院院士 21 名，国家级高层次人才 600 余人"],
        ["项目", "**2027 年国际学生本科** · 2027 年 8 月底~9 月初入学 · 学制 4 年（临床医学·基础医学·口腔医学·预防医学 5 年）· 中文·英文授课 · **69 个专业**：中文授课 64 个、英文授课 5 个（均在珠海校区）"],
        ["时间", "**第一批 2027 年 2 月 28 日截止** · **第二批 2027 年 4 月 30 日截止** · 入学 2027 年 8 月底~9 月初（以录取通知书为准）"],
        ["申请资格", "**非中国国籍** · 有效外国护照 · 符合教育部《国际学生相关规定》（教外函 2020 年 12 号）· 身心健康，通过中国留学签证·居留许可签发标准的健康检查 · **高中毕业以上或同等学力** · 对华友好、成绩优秀、品行端正，无违反校规·治安处罚·犯罪记录 · **2027 年 9 月 1 日基准未满 18 周岁**须提交监护人保证书及公证书（监护人须为**居住在广东的成年人**）· 以奖学金申请者另须符合各奖学金项目的年龄要求"],
        ["语言要求", "**中文授课** — **HSK 5 级 180 分以上**（2025 年 1 月 1 日之后成绩）· **汉语言专业 HSK 4 级 180 分以上** · 高中以上阶段以中文授课的，提交学校颁发的「中文授课证明」经认定可免交 HSK · **英文授课** — 非英语母语者 **IELTS Academic 6.0（单项 5.5）以上或 TOEFL iBT 80（单项 15）以上**（2025 年 1 月 1 日之后成绩）· 认可其他英语能力证明，英文授课学历可提交「英文授课证明」免交"],
        ["CSCA", "**全体申请者须提交** CSCA（来华留学本科入学学业水平测试）成绩 · 科目按专业：文科 文科中文（或理科中文）+ 数学 · 理工 理科中文 + 数学 + 物理 · 医学 理科中文 + 数学 + 化学 · 英文授课 5 个专业考数学，或数学 + 物理（见专业表）· 汉语言专业持有效 HSK 4 级 180 可免中文科目"],
        ["学费（元/年）", "**文科类 26,000** · **理工·工·农类 33,800** · **医学类 48,000**（临床医学·口腔医学·预防医学·基础医学·药学等）· **报名费 400 元（不退）**"],
        ["奖学金", "**中国政府奖学金 TYPE A（国别项目）** — 本国留学生派遣部门或中国驻外使领馆教育处申请 · **丝绸之路 TYPE B** — 中国政府奖学金系统，中山大学机构代码 **10558** · **广东省政府来粤留学生奖学金** — 本科新生 10,000 元一次性发放 · **中山大学国际学生校级奖学金** — 在国际学生申请系统申请，一等奖须有推荐 · 各类奖学金每年须通过年度评审"],
        ["宿舍·保险", "**校内宿舍座位有限**，中国政府奖学金及中大国际学生校级奖学金获奖者优先，**自费生须自行租房** · **国际学生全员须投保，保费标准为每人每年 800 元以上**，自行选择保险公司，**未投保不予注册**"],
        ["申请材料", "**11 项** — ① 有效普通护照与照片（有效期至 **2027-12-01** 之后；在华人员附签证页·居留许可页·入境章页）② 高中毕业以上学历证明或同等学力证明（应届生用预毕业证明）③ 高中以上学历阶段全部成绩单 ④ **CSCA 成绩报告** ⑤ 语言成绩 ⑥ 《外国人体格检查表》及胸片·心电图·血液检查等原始报告复印件（医院盖章，6 个月有效）⑦ 出生证明 ⑧ 父母国籍·户籍证明（适用者）⑨ 监护人保证书及公证（未满 18 周岁）⑩ 辅助证明（获奖·经历等，如有）⑪ 无犯罪记录证明（提交日前 6 个月内）。中文或英文原件，其他语言须附公证译文；只通过申请系统提交，邮寄·邮件不受理；一次交齐，原则上不接受补交"],
    ],
    "facts_en": [
        ["University", "**Sun Yat-sen University (SYSU)** · five campuses in three cities: Guangzhou, Zhuhai and Shenzhen · **founded by Dr Sun Yat-sen himself in 1924** · **Project 985 · Project 211 · national Double First-Class** · 10 directly affiliated hospitals · 11 Double First-Class disciplines in the second round · 21 ESI top 1% and 16 top 1‰ fields · 39 national and 284 provincial and ministerial research platforms · 21 academicians of the Chinese Academy of Sciences and Chinese Academy of Engineering, 600+ national-level high-calibre talents"],
        ["Programme", "**2027 international undergraduate** · entry late August to early September 2027 · four years (five for clinical medicine, basic medicine, stomatology and preventive medicine) · Chinese and English · **69 majors**: 64 taught in Chinese, 5 in English (all at the Zhuhai campus)"],
        ["Timeline", "**Round 1 closes 28 February 2027** · **round 2 closes 30 April 2027** · entry late August to early September 2027 (per the admission letter)"],
        ["Eligibility", "**Non-Chinese national** · valid foreign passport · meets the MOE regulations on international students (Jiaowaihan No. 12 of 2020) · physically and mentally healthy, passing the health check required for a Chinese student visa and residence permit · **senior high school graduation or above, or equivalent** · friendly to China, good grades and conduct, no school violations, public security penalties or criminal record · **under 18 on 1 September 2027** must submit a guardian's guarantee and notarisation (the guardian must be an **adult living in Guangdong**) · scholarship applicants also meet each scheme's age rules"],
        ["Language", "**Chinese-taught** — **HSK Level 5 at 180 or above** (score after 1 January 2025) · **HSK Level 4 at 180 or above for the Chinese language major** · those taught in Chinese at senior high school or above submit a school-issued 'Chinese-medium certificate' for exemption · **English-taught** — non-native speakers need **IELTS Academic 6.0 (5.5 each band) or TOEFL iBT 80 (15 each section) or above** (score after 1 January 2025) · other English proof accepted; an English-medium degree certificate serves as exemption"],
        ["CSCA", "**Required from every applicant** — the China Scholastic Competency Assessment for undergraduate entry · subjects by major: humanities, Chinese (humanities or science) plus mathematics · science and engineering, Chinese (science) plus mathematics and physics · medicine, Chinese (science) plus mathematics and chemistry · the 5 English-taught majors test mathematics, or mathematics and physics (see the table) · the Chinese language major is exempt from the Chinese paper with a valid HSK Level 4 at 180"],
        ["Tuition (RMB/year)", "**Humanities 26,000** · **science, engineering and agriculture 33,800** · **medicine 48,000** (clinical medicine, stomatology, preventive medicine, basic medicine, pharmacy and so on) · **application fee 400 RMB (non-refundable)**"],
        ["Scholarships", "**Chinese Government Scholarship Type A (bilateral)** — through the home study-abroad dispatching body or the education office of the Chinese embassy or consulate · **Silk Road Type B** — in the Chinese Government Scholarship system with SYSU **agency code 10558** · **Guangdong Provincial Government Scholarship for international students** — 10,000 RMB paid once to new bachelor's students · **SYSU international student scholarship** — applied for in the international student application system, first prize needs a recommendation · every scholarship is subject to an annual review"],
        ["Housing and insurance", "**On-campus rooms are limited**, with Chinese Government Scholarship and SYSU scholarship holders given priority; **self-funded students find their own housing** · **every international student must be insured at a standard premium of 800 RMB or more a year** with an insurer of their choice; **students without insurance are not registered**"],
        ["Documents", "**11 items** — (1) valid ordinary passport and photo (valid beyond **2027-12-01**; visa, residence permit and entry stamp pages for those in China) (2) senior high school graduation certificate or equivalent (pre-graduation certificate for graduating students) (3) full transcripts for senior high school and above (4) **CSCA score report** (5) language score (6) Foreigner Physical Examination Form with copies of original chest X-ray, ECG and blood test reports (hospital stamp, valid six months) (7) birth certificate (8) parents' nationality and household proof (where applicable) (9) guardian's guarantee and notarisation (under 18) (10) supporting proof (awards, experience, if any) (11) police record (issued within six months). Chinese or English originals; other languages need a notarised translation; submitted only through the application system, not by post or email; all at once, supplements in principle not accepted"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "第一批 2027-02-28 · 第二批 2027-04-30 截止 · 2027 年 8 月底~9 月初入学", "body": [
            _p("**中山大学** 2027 年国际学生本科招 2027 年 8 月底~9 月初入学，**学制 4 年**（医学类 5 年），中文·英文授课。网上申请分两批：**第一批 2027 年 2 月 28 日、第二批 2027 年 4 月 30 日截止**，报名费 **400 元（不退）**。"),
            _t(["项目", "2027 年标准"], [
                ["入学", "**2027 年 8 月底~9 月初**"],
                ["学制", "本科 4 年 — 临床医学·基础医学·口腔医学·预防医学 5 年"],
                ["第一批截止", "**2027 年 2 月 28 日**"],
                ["第二批截止", "**2027 年 4 月 30 日**"],
                ["授课语言", "中文（64 个专业）· 英文（5 个专业，均在珠海校区）"],
                ["招生专业", "**69 个**"],
                ["报名费", "**400 元**（不退）"],
                ["学费", "文科 26,000 · 理工农 33,800 · 医学 48,000 元/年"],
            ]),
            _n("以上日期以中山大学公告为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "非中国国籍 · 高中毕业以上 · HSK 5 级 180 · 全体 CSCA", "body": [
            _p("申请者须为**非中国国籍**的外国人，持有效外国护照，符合教育部《国际学生相关规定》（教外函 2020 年 12 号）。身心健康，须通过中国留学签证或居留许可签发标准的健康检查；**高中毕业以上或同等学力**。"),
            _p("品行方面须对华友好、成绩优秀、品行端正，没有违反校规、治安处罚或犯罪记录。**2027 年 9 月 1 日基准未满 18 周岁**的申请者，须提交监护人保证书和公证书，监护人须为**居住在广东的成年人**。以奖学金申请者还须满足各个奖学金项目的年龄规定。"),
            _t(["项目", "2027 年标准"], [
                ["国籍", "非中国国籍 — 有效外国护照，教外函 2020 年 12 号"],
                ["健康", "身心健康 — 通过中国留学签证·居留许可签发标准的健康检查"],
                ["学历", "高中毕业以上或同等学力"],
                ["品行", "对华友好、成绩优秀、品行端正 — 无违反校规·治安处罚·犯罪记录"],
                ["年龄", "2027-09-01 基准未满 18 周岁 — 监护人保证书及公证（监护人须为广东常住成年人）"],
                ["奖学金申请者", "另须符合各奖学金项目的年龄要求"],
            ]),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "69 个专业 — 中文授课 64 个 · 英文授课 5 个（珠海校区）· 学费 2.6 万~4.8 万元/年", "body": [
            _p("2027 年国际学生本科开设 **69 个专业**，其中 **中文授课 64 个**、**英文授课 5 个**，英文授课专业全部设于**珠海校区**。文科·理工·医学各科类均有，学费按三档：**文科类 26,000 元、理工·工·农类 33,800 元、医学类 48,000 元/年**。"),
            _p("医学类含临床医学（广州·深圳）·基础医学·口腔医学·预防医学·药学等，其中临床医学·基础医学·口腔医学·预防医学为 **5 年制**，其余专业为 4 年制。"),
            _p("**英文授课 5 个专业也须提交 CSCA**：考数学，或数学 + 物理，考试语言和具体科目见招生专业目录；英文授课申请者同时须达到 IELTS 6.0（单项 5.5）或 TOEFL iBT 80（单项 15）。"),
            _t(["编号", "2027 英文授课专业（5 个）", "学费（元/年）", "CSCA"], [
                ["1", "金融学+人工智能 双学士学位项目", "33,800", "数学·物理"],
                ["2", "国际政治", "26,000", "数学"],
                ["3", "旅游管理类", "26,000", "数学"],
                ["4", "土木、水利与海洋工程", "33,800", "数学·物理"],
                ["5", "核工程与核技术", "33,800", "数学·物理"],
            ]),
            _n("中文授课 64 个专业的具体名单及 CSCA 科目以中山大学 2027 年招生专业目录为准。"),
        ]},
        {"id": "csca", "label": "CSCA", "h": "全体申请者须提交 CSCA — 文科中文/理科中文 + 数学 + 物理或化学", "body": [
            _p("第一步是 **CSCA**：须参加中国教育部国家留学基金管理委员会主办的「**来华留学本科入学学业水平测试**」（China Scholastic Competency Assessment），取得有效成绩。**各专业要求的考试科目和考试语言不同，须在 2027 年招生专业目录中确认。**"),
            _p("**中文授课**：文科类考 **文科中文（或理科中文）+ 数学**，理工类考 **理科中文 + 数学 + 物理**，医学类考 **理科中文 + 数学 + 化学**。**汉语言专业**持有效 **HSK 4 级 180** 成绩可免中文科目。"),
            _p("**英文授课**：5 个专业考数学，或数学 + 物理，见上表。"),
            _t(["专业类别", "CSCA 科目"], [
                ["中文授课 — 文科类", "文科中文（或理科中文）+ 数学"],
                ["中文授课 — 理工类", "理科中文 + 数学 + 物理"],
                ["中文授课 — 医学类", "理科中文 + 数学 + 化学"],
                ["中文授课 — 汉语言专业", "有效 HSK 4 级 180 可免中文科目"],
                ["英文授课 — 国际政治·旅游管理类", "数学"],
                ["英文授课 — 金融学+人工智能·土木水利海洋·核工程与核技术", "数学 + 物理"],
            ]),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK 5 级 180（2025-01-01 之后）· IELTS 6.0 / TOEFL iBT 80", "body": [
            _p("**中文授课**申请者须有 **2025 年 1 月 1 日之后**考的 HSK 成绩，**HSK 5 级 180 分以上**；**汉语言专业**只要求 **HSK 4 级 180 分以上**。高中以上阶段以中文授课的，提交学校颁发的「中文授课证明」经认定可代替 HSK 成绩。"),
            _p("**英文授课**申请者母语非英语的，须有 **2025 年 1 月 1 日之后**的成绩：**IELTS Academic 6.0（单项 5.5 以上）或 TOEFL iBT 80（单项 15 以上）**。也认可其他能证明英语水平的材料；有英文授课经历的，可提交「英文授课证明」申请免交。"),
            _t(["项目", "2027 年标准"], [
                ["中文授课", "**HSK 5 级 180 分以上** — 2025 年 1 月 1 日之后成绩"],
                ["汉语言专业", "**HSK 4 级 180 分以上**"],
                ["中文免交", "高中以上中文授课经历 — 提交学校「中文授课证明」"],
                ["英文授课 — IELTS", "**IELTS Academic 6.0 以上（单项 5.5 以上）** — 2025-01-01 之后成绩"],
                ["英文授课 — TOEFL", "**TOEFL iBT 80 以上（单项 15 以上）** — 2025-01-01 之后成绩"],
                ["英文免交", "英文授课经历 — 提交「英文授课证明」"],
            ]),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 文科 26,000 · 理工农 33,800 · 医学 48,000 元/年 · 报名费 400 元不退", "body": [
            _p("学费按科类分三档：**文科类 26,000 元/年，理工·工·农类 33,800 元/年，医学类 48,000 元/年**。报名费 **400 元**，缴纳后不退。学费按当年《中山大学教育收费公示》标准，以人民币缴纳。"),
            _p("**校内宿舍座位有限**，是中国政府各部委奖学金（一次性奖学金除外）和中山大学国际学生校级奖学金获奖者的优先保障对象；**自费学生须自行解决住宿**。国际学生全员须投保，**保费标准为每人每年 800 元以上**，自行选择保险公司；**未投保不予注册**。"),
            _t(["项目", "2027 年标准（元/年）", "备注"], [
                ["本科 — 文科类", "26,000", "语言·经济·管理·法学·新闻·国际政治等"],
                ["本科 — 理科·工科·农科类", "33,800", "数学·物理·化学·计算机·电子·材料等"],
                ["本科 — 医学类", "48,000", "临床医学·口腔医学·预防医学·基础医学·药学等"],
                ["报名费", "400", "不退"],
                ["保险", "800 以上", "国际学生全员强制，未投保不予注册"],
                ["宿舍", "校内座位有限", "奖学金生优先，自费生自行租房"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金 TYPE A · 丝绸之路 TYPE B（机构代码 10558）· 广东省政府·校级奖学金", "body": [
            _p("奖学金分国家级、省级、校级三类。**中国政府奖学金国别项目（TYPE A）** 先向本国留学生派遣部门或中国驻外使领馆教育处申请，取得受理机构代码；**丝绸之路中国政府奖学金（TYPE B）** 在中国政府奖学金系统申请时填写中山大学机构代码 **10558**。"),
            _p("**广东省政府来粤留学生奖学金** 面向非政府奖学金生的新入本科学生，综合评估成绩后推荐，**本科新生奖学金 10,000 元，一次性发放**。**中山大学国际学生校级奖学金** 在国际学生申请系统申请，一等奖学金须有生源国奖学金推荐机构或国际学生招生大使推荐。任何奖学金获得者每学年须通过奖学金年度评审。"),
            _t(["奖学金", "2027 年内容"], [
                ["中国政府奖学金 国别（TYPE A）", "向本国留学生派遣部门或中国驻外使领馆教育处申请，取得受理机构代码"],
                ["丝绸之路 中国政府奖学金（TYPE B）", "中国政府奖学金系统申请 — 中山大学机构代码 **10558**"],
                ["广东省政府 来粤留学生奖学金", "非政府奖学金生新入本科生综合评估后推荐 — 本科新生 10,000 元，一次性发放"],
                ["中山大学 国际学生校级奖学金", "国际学生申请系统申请 — 一等奖须生源国奖学金推荐机构或国际学生招生大使推荐"],
                ["年度评审", "获奖学生每学年须通过奖学金年度评审，方可继续享受或领取"],
            ]),
            _n("奖学金项目可能调整，以中山大学外国留学生事务办公室网站最新公告为准。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "CSCA → 网上申请 → 缴费 400 元 → 材料审核·面试 → 15 天后查预录取 → 录取通知书", "body": [
            _p("在**国际学生网上申请系统**注册账号，填写信息并上传材料。系统生成**申请信息表**（含承诺书与个人经济担保证明），打印后**亲笔签名**再上传。**缴纳 400 元报名费**后申请方有效，报名费不退。"),
            _p("材料审核通过者参加**面试**，考核学术潜力、综合素质、文化适应与语言能力，时间与方式由申请系统或邮件通知。**面试结束 15 天后**可在申请系统查看预录取结果，**录取通知书**也在申请系统自行下载。"),
            _p("凭录取通知书和《外国留学人员来华确认表》向中国驻外使领馆申请 **X1 签证**，按录取通知书所载日期与地点报到；入境后 **30 日内**须将 X1 签证换为学习类居留许可，逾期视为放弃入学；**非学习类签证不予注册**。"),
            _t(["顺序", "流程 — 2027 国际学生本科"], [
                ["1", "CSCA 考试 — 取得有效成绩；专业对应科目与考试语言见 2027 年招生专业目录"],
                ["2", "网上申请 — 国际学生网上申请系统注册，填写个人信息并提交材料"],
                ["3", "签署材料上传 — 申请信息表（含承诺书、个人经济担保证明）打印，亲笔签名后重新上传"],
                ["4", "缴纳报名费 — 网上缴纳 400 元；不缴纳申请无效，报名费不退"],
                ["5", "资格审核·面试 — 材料审核通过者参加面试，考核学术潜力·综合素质·文化适应·语言能力，时间与方式由系统或邮件通知"],
                ["6", "预录取查询 — 面试结束 15 天后在申请系统查看预录取结果"],
                ["7", "录取通知书 — 在申请系统自行下载"],
            ]),
            _t(["序号", "提交材料 11 项 — 2027 年国际学生本科"], [
                ["1", "有效普通护照与照片 — 有效期至 2027 年 12 月 1 日之后；中国大陆境内者附有效签证页·居留许可页·入境章页"],
                ["2", "高中毕业以上学历证明或同等学力证明 — 应届生用预毕业证明"],
                ["3", "高中以上学历阶段全部成绩单"],
                ["4", "**CSCA 成绩报告** — 有效期内"],
                ["5", "语言成绩 — 中文授课 HSK，英文授课 IELTS·TOEFL 或学校证明"],
                ["6", "《外国人体格检查表》及胸片·心电图·血液检查等原始报告复印件 — 医院盖章，6 个月有效"],
                ["7", "出生证明"],
                ["8", "父母国籍·户籍证明（适用者）— 中国国籍背景者及中国国籍父母子女等"],
                ["9", "监护人保证书及公证（2027 年 9 月 1 日基准未满 18 周岁）"],
                ["10", "辅助证明 — 获奖证书·经历证明等（如有）"],
                ["11", "无犯罪记录证明 — 出境·居留国警察机关签发，提交日前 6 个月内"],
            ]),
            _n("所有材料须为中文或英文原件，其他语言附公证译文。只通过申请系统审核，邮寄或邮件提交的材料不予审理；须一次交齐，提交后原则上不接受补充材料。中国大陆境内、年满 18 周岁且持有效「外国人居留许可」或「外国人永久居留身份证」者，可用该证件代替体检表。"),
        ]},
        {"id": "about", "label": "ABOUT", "h": "1924 年孙中山先生创办 · 985·211·双一流 · ESI 前 1‰ 16 个 · 院士 21 名", "body": [
            _p("**中山大学** 1924 年由**孙中山先生亲自创办**，是文·理·医·工·农·艺术齐全的综合性·研究型·开放式大学，在广州·珠海·深圳三个核心城市布局，实行「三校区五校园」体制，直属附属医院 10 所。"),
            _p("第二轮「双一流」建设学科 **11 个**；ESI 全球前 1% 学科 **21 个**、前 1‰ 学科 **16 个**。国家级科研创新平台 39 个、省部级平台 284 个。有中国科学院·中国工程院院士 21 名，国家级高层次人才 600 余名。"),
            _t(["项目", "中山大学"], [
                ["创建", "1924 年孙中山先生亲自创办 — 综合性·研究型·开放式大学"],
                ["校区", "广州（南·北·东）·珠海·深圳 — 三校区五校园，直属附属医院 10 所"],
                ["层次", "985 工程 · 211 工程 · 国家「双一流」建设高校 — 第二轮双一流建设学科 11 个"],
                ["学科", "文·理·医·工·农·艺术齐全 — ESI 全球前 1% 学科 21 个、前 1‰ 学科 16 个"],
                ["科研", "国家级科研创新平台 39 个、省部级平台 284 个 — 中国科学院·中国工程院院士 21 名，国家级高层次人才 600 余名"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 8 个问题", "body": [
            _p("**Q. 2027 年中山大学国际学生本科什么时候截止？** A. 两批：第一批 2027 年 2 月 28 日，第二批 2027 年 4 月 30 日。需缴报名费 400 元才完成报名，材料审核通过者参加面试。"),
            _p("**Q. HSK 要几级？** A. 中文授课须 2025 年 1 月 1 日之后的 HSK 5 级 180 分以上；汉语言专业 HSK 4 级 180 分以上即可。有中文授课经历的，可用「中文授课证明」代替 HSK。"),
            _p("**Q. CSCA 一定要考吗？** A. 是，国际学生本科申请者全员须提交 CSCA 成绩。按专业考文科中文·理科中文、数学、物理或化学；汉语言专业持有效 HSK 4 级 180 可免中文科目。"),
            _p("**Q. 学费是多少？** A. 文科类 26,000 元/年，理工·工·农类 33,800 元/年，医学类 48,000 元/年。报名费 400 元另缴，不退。"),
            _p("**Q. 可以用英文申请吗？** A. 可以。英文授课专业有金融学+人工智能双学士学位项目、国际政治、旅游管理类、土木水利与海洋工程、核工程与核技术 5 个，均在珠海校区。须 IELTS Academic 6.0（单项 5.5）或 TOEFL iBT 80（单项 15）以上。"),
            _p("**Q. 有年龄上限吗？** A. 招生简章没有另设一般年龄上限。但 2027 年 9 月 1 日基准未满 18 周岁的，须提交居住在广东的成年监护人的保证书及公证书；以奖学金申请的另须符合该奖学金的年龄要求。"),
            _p("**Q. 要准备哪些材料？** A. 护照与照片、高中毕业以上学历证明、成绩单、CSCA 成绩报告、语言成绩、《外国人体格检查表》及检查报告、出生证明、父母国籍·户籍证明（适用者）、监护人保证书公证（未满 18 周岁）、辅助证明、无犯罪记录证明，共 11 项。"),
            _p("**Q. 学校提供宿舍吗？** A. 校内宿舍座位有限，中国政府奖学金和中大国际学生校级奖学金获奖者优先，自费学生须自行租房。国际学生全员须投保每年 800 元以上的综合保险，未投保不予注册。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Round 1 closes 28 February 2027 · round 2 closes 30 April 2027 · entry late August to early September 2027", "body": [
            _p("**Sun Yat-sen University** admits its 2027 international undergraduates for entry in late August to early September 2027 on a **four-year** programme (five years for medicine), taught in Chinese and English. Online applications come in two rounds: **round 1 closes on 28 February 2027 and round 2 on 30 April 2027**, with a **400 RMB non-refundable application fee**."),
            _t(["Item", "2027 standard"], [
                ["Entry", "**Late August to early September 2027**"],
                ["Length", "Four years — five for clinical medicine, basic medicine, stomatology and preventive medicine"],
                ["Round 1 deadline", "**28 February 2027**"],
                ["Round 2 deadline", "**30 April 2027**"],
                ["Language of teaching", "Chinese (64 majors) · English (5 majors, all at the Zhuhai campus)"],
                ["Majors", "**69**"],
                ["Application fee", "**400 RMB** (non-refundable)"],
                ["Tuition", "Humanities 26,000 · science, engineering and agriculture 33,800 · medicine 48,000 RMB a year"],
            ]),
            _n("Dates follow Sun Yat-sen University notices."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Non-Chinese national · senior high school or above · HSK Level 5 at 180 · CSCA for all", "body": [
            _p("Applicants must be **non-Chinese nationals** with a valid foreign passport, meeting the MOE regulations on international students (Jiaowaihan No. 12 of 2020). They must be physically and mentally healthy, passing the health check required for a Chinese student visa or residence permit, and have **senior high school graduation or above, or equivalent**."),
            _p("They must be friendly to China, with good grades and conduct and no school violations, public security penalties or criminal record. Applicants **under 18 on 1 September 2027** submit a guardian's guarantee and notarisation; the guardian must be **an adult living in Guangdong**. Scholarship applicants also meet each scheme's age rules."),
            _t(["Item", "2027 standard"], [
                ["Nationality", "Non-Chinese national — valid foreign passport, Jiaowaihan No. 12 of 2020"],
                ["Health", "Physically and mentally healthy — passes the health check for a Chinese student visa or residence permit"],
                ["Education", "Senior high school graduation or above, or equivalent"],
                ["Conduct", "Friendly to China, good grades and conduct — no school violations, public security penalties or criminal record"],
                ["Age", "Under 18 on 2027-09-01 — guardian's guarantee and notarisation (adult resident of Guangdong)"],
                ["Scholarship applicants", "Also meet each scheme's age requirements"],
            ]),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "69 majors — 64 in Chinese · 5 in English (Zhuhai campus) · tuition 26,000–48,000 RMB a year", "body": [
            _p("The 2027 international undergraduate programme offers **69 majors**, **64 taught in Chinese** and **5 in English**, with all English-taught majors at the **Zhuhai campus**. Subjects span humanities, science and engineering, and medicine, at three tuition levels: **26,000 RMB (humanities), 33,800 (science, engineering and agriculture) and 48,000 (medicine) a year**."),
            _p("Medicine covers clinical medicine (Guangzhou and Shenzhen), basic medicine, stomatology, preventive medicine, pharmacy and more; clinical medicine, basic medicine, stomatology and preventive medicine take **five years**, the others four."),
            _p("**The five English-taught majors also require CSCA**: mathematics, or mathematics and physics, with the test language and subjects set out in the 2027 programme catalogue. English-taught applicants also need IELTS 6.0 (5.5 each band) or TOEFL iBT 80 (15 each section)."),
            _t(["No.", "2027 English-taught majors (5)", "Tuition (RMB/year)", "CSCA"], [
                ["1", "Finance + Artificial Intelligence double bachelor's degree", "33,800", "Maths · Physics"],
                ["2", "International Politics", "26,000", "Maths"],
                ["3", "Tourism Management category", "26,000", "Maths"],
                ["4", "Civil, Hydraulic and Ocean Engineering", "33,800", "Maths · Physics"],
                ["5", "Nuclear Engineering and Nuclear Technology", "33,800", "Maths · Physics"],
            ]),
            _n("The list of the 64 Chinese-taught majors and their CSCA subjects follows SYSU's 2027 programme catalogue."),
        ]},
        {"id": "csca", "label": "CSCA", "h": "CSCA required from all — Chinese (humanities or science), mathematics and physics or chemistry", "body": [
            _p("The first step is **CSCA**, the China Scholastic Competency Assessment for undergraduate entry run by the China Scholarship Council under the Ministry of Education; applicants need a valid score. **Subjects and test language differ by major and must be checked in the 2027 programme catalogue.**"),
            _p("**Chinese-taught**: humanities test **Chinese (humanities or science) plus mathematics**, science and engineering test **Chinese (science), mathematics and physics**, medicine tests **Chinese (science), mathematics and chemistry**. The **Chinese language major** is exempt from the Chinese paper with a valid **HSK Level 4 at 180**."),
            _p("**English-taught**: the five majors test mathematics, or mathematics and physics, as in the table above."),
            _t(["Major group", "CSCA subjects"], [
                ["Chinese-taught — humanities", "Chinese (humanities or science) + mathematics"],
                ["Chinese-taught — science and engineering", "Chinese (science) + mathematics + physics"],
                ["Chinese-taught — medicine", "Chinese (science) + mathematics + chemistry"],
                ["Chinese-taught — Chinese language major", "Exempt from the Chinese paper with a valid HSK Level 4 at 180"],
                ["English-taught — International Politics, Tourism Management category", "Mathematics"],
                ["English-taught — Finance + AI, Civil/Hydraulic/Ocean Engineering, Nuclear Engineering", "Mathematics + physics"],
            ]),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "HSK Level 5 at 180 (after 2025-01-01) · IELTS 6.0 / TOEFL iBT 80", "body": [
            _p("**Chinese-taught** applicants need an HSK score taken **after 1 January 2025**, **Level 5 at 180 or above**; the **Chinese language major** requires only **Level 4 at 180 or above**. Those taught in Chinese at senior high school or above submit a school-issued 'Chinese-medium certificate' in place of HSK."),
            _p("**English-taught** applicants whose first language is not English need a score taken **after 1 January 2025**: **IELTS Academic 6.0 (5.5 each band) or TOEFL iBT 80 (15 each section) or above**. Other proof of English ability is accepted, and an English-medium study record brings exemption on certificate."),
            _t(["Item", "2027 standard"], [
                ["Chinese-taught", "**HSK Level 5 at 180 or above** — score after 1 January 2025"],
                ["Chinese language major", "**HSK Level 4 at 180 or above**"],
                ["Chinese exemption", "Chinese-medium study at senior high school or above — school certificate"],
                ["English-taught — IELTS", "**IELTS Academic 6.0 or above (5.5 each band)** — score after 2025-01-01"],
                ["English-taught — TOEFL", "**TOEFL iBT 80 or above (15 each section)** — score after 2025-01-01"],
                ["English exemption", "English-medium study — submit the certificate"],
            ]),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition 26,000 · 33,800 · 48,000 RMB a year · 400 RMB non-refundable application fee", "body": [
            _p("Tuition has three levels: **26,000 RMB a year for humanities, 33,800 for science, engineering and agriculture, 48,000 for medicine**. The **400 RMB application fee** is not refunded. Tuition follows the year's SYSU fee notice and is paid in RMB."),
            _p("**On-campus rooms are limited** and go first to holders of Chinese government ministry scholarships (one-off awards aside) and the SYSU international student scholarship; **self-funded students arrange their own housing**. Every international student must be insured at **800 RMB or more a year** with an insurer of their choice; **students without insurance are not registered**."),
            _t(["Item", "2027 standard (RMB/year)", "Notes"], [
                ["Bachelor's — humanities", "26,000", "Languages, economics, management, law, journalism, international politics and so on"],
                ["Bachelor's — science, engineering and agriculture", "33,800", "Mathematics, physics, chemistry, computing, electronics, materials and so on"],
                ["Bachelor's — medicine", "48,000", "Clinical medicine, stomatology, preventive medicine, basic medicine, pharmacy and so on"],
                ["Application fee", "400", "Non-refundable"],
                ["Insurance", "800 or more", "Mandatory for all international students; no insurance, no registration"],
                ["Housing", "Limited on-campus rooms", "Scholarship holders first; self-funded students rent off campus"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Chinese Government Scholarship Type A · Silk Road Type B (agency code 10558) · Guangdong provincial and university awards", "body": [
            _p("Scholarships fall into national, provincial and university groups. **Chinese Government Scholarship Type A (bilateral)** is applied for first through the home study-abroad dispatching body or the education office of the Chinese embassy or consulate, which issues the agency code. **Silk Road Type B** applications in the Chinese Government Scholarship system use SYSU **agency code 10558**."),
            _p("The **Guangdong Provincial Government Scholarship for international students** recommends new bachelor's students who are not government scholarship holders after a comprehensive assessment of grades; the **new bachelor's award is 10,000 RMB paid once**. The **SYSU international student scholarship** is applied for in the international student application system, and first prize needs a recommendation from a home-country scholarship body or an international student recruitment ambassador. Every scholarship holder passes an annual review."),
            _t(["Scholarship", "2027 details"], [
                ["Chinese Government Scholarship Type A (bilateral)", "Apply through the home study-abroad dispatching body or the Chinese embassy or consulate education office for an agency code"],
                ["Silk Road Chinese Government Scholarship (Type B)", "Chinese Government Scholarship system — SYSU **agency code 10558**"],
                ["Guangdong Provincial Government Scholarship for international students", "Recommended after assessment of new bachelor's students who are not government scholarship holders — 10,000 RMB paid once"],
                ["SYSU international student scholarship", "Applied for in the international student application system — first prize needs a home-country scholarship body or recruitment ambassador recommendation"],
                ["Annual review", "Holders must pass the annual review each year to keep receiving the award"],
            ]),
            _n("Schemes may change; follow the latest notices of the SYSU Office of International Students."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "CSCA → apply online → 400 RMB fee → review and interview → provisional result after 15 days → admission letter", "body": [
            _p("Register in the **international student online application system**, fill in your details and upload documents. The system generates an **application information form** (with an undertaking and proof of personal financial support) to print, **sign by hand** and upload again. Pay the **400 RMB application fee** to make the application valid; the fee is not refunded."),
            _p("Applicants who pass the document review sit an **interview** assessing academic potential, overall quality, cultural adaptation and language ability; the time and format are notified through the system or by email. **15 days after the interview** the provisional result appears in the system, and the **admission letter** is downloaded there too."),
            _p("With the admission letter and the Confirmation Form for Study in China, students apply for an **X1 visa** at a Chinese embassy or consulate and register at the date and place named in the letter. Within **30 days of arrival** the X1 visa must be converted into a study residence permit; missing the deadline counts as giving up the place. **Non-study visas are not accepted for registration.**"),
            _t(["Step", "Process — 2027 international undergraduate"], [
                ["1", "CSCA test — obtain a valid score; subjects and test language per the 2027 programme catalogue"],
                ["2", "Apply online — register in the international student online application system, fill in personal details and submit documents"],
                ["3", "Upload signed form — print the application information form (undertaking, proof of financial support) and sign it by hand before uploading again"],
                ["4", "Pay the fee — 400 RMB online; without payment the application is void; non-refundable"],
                ["5", "Review and interview — those who pass the document review sit an interview on academic potential, overall quality, cultural adaptation and language ability; time and format by system or email"],
                ["6", "Provisional result — check in the system 15 days after the interview"],
                ["7", "Admission letter — download it in the system"],
            ]),
            _t(["No.", "Documents — 11 items for 2027 international undergraduate"], [
                ["1", "Valid ordinary passport and photo — valid beyond 1 December 2027; visa, residence permit and entry stamp pages for those in mainland China"],
                ["2", "Senior high school graduation or above, or equivalent proof — pre-graduation certificate for graduating students"],
                ["3", "Full transcripts for all of senior high school and above"],
                ["4", "**CSCA score report** — within validity"],
                ["5", "Language score — HSK for Chinese-taught; IELTS, TOEFL or a school certificate for English-taught"],
                ["6", "Foreigner Physical Examination Form with copies of original chest X-ray, ECG and blood test reports — hospital stamp, valid six months"],
                ["7", "Birth certificate"],
                ["8", "Parents' nationality and household proof (where applicable) — applicants with a Chinese nationality background or Chinese-national parents"],
                ["9", "Guardian's guarantee and notarisation (under 18 on 1 September 2027)"],
                ["10", "Supporting proof — awards, experience certificates and so on (if any)"],
                ["11", "Police record — from the police of the country of exit or residence, within six months of submission"],
            ]),
            _n("All documents in Chinese or English originals; other languages need a notarised translation. Review is through the application system only — post or email is not accepted; submit all at once, as supplements are in principle not accepted. Applicants in mainland China aged 18 or over with a valid foreigner's residence permit or permanent residence card may use it in place of the medical form."),
        ]},
        {"id": "about", "label": "ABOUT", "h": "Founded by Dr Sun Yat-sen in 1924 · 985 · 211 · Double First-Class · 16 ESI top 1‰ fields · 21 academicians", "body": [
            _p("**Sun Yat-sen University** was **founded by Dr Sun Yat-sen himself in 1924** as a comprehensive, research-oriented and open university spanning humanities, science, medicine, engineering, agriculture and arts. It is laid out across three core cities — Guangzhou, Zhuhai and Shenzhen — under the three-campus, five-precinct system, with 10 directly affiliated hospitals."),
            _p("It has **11** Double First-Class disciplines in the second round; **21** fields in ESI's global top 1% and **16** in the top 1‰. It runs 39 national and 284 provincial and ministerial research platforms, with 21 academicians of the Chinese Academy of Sciences and Chinese Academy of Engineering and 600+ national-level high-calibre talents."),
            _t(["Item", "Sun Yat-sen University"], [
                ["Founded", "Founded by Dr Sun Yat-sen himself in 1924 — comprehensive, research-oriented and open"],
                ["Campuses", "Guangzhou (south, north, east) · Zhuhai · Shenzhen — three campuses and five precincts; 10 affiliated hospitals"],
                ["Status", "Project 985 · Project 211 · national Double First-Class — 11 Double First-Class disciplines in the second round"],
                ["Disciplines", "Humanities, science, medicine, engineering, agriculture and arts — 21 ESI top 1% and 16 top 1‰ fields"],
                ["Research", "39 national and 284 provincial and ministerial platforms — 21 academicians of the two academies, 600+ national-level high-calibre talents"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The eight questions asked most", "body": [
            _p("**Q. When do SYSU's 2027 international undergraduate applications close?** A. In two rounds: 28 February 2027 and 30 April 2027. The 400 RMB application fee completes the application, and those who pass the document review sit an interview."),
            _p("**Q. Which HSK level do I need?** A. HSK Level 5 at 180 or above with a score after 1 January 2025 for Chinese-taught majors; HSK Level 4 at 180 for the Chinese language major. A school certificate of Chinese-medium study can replace HSK."),
            _p("**Q. Is CSCA compulsory?** A. Yes — every international undergraduate applicant submits a CSCA score. By major it tests Chinese (humanities or science), mathematics and physics or chemistry; the Chinese language major is exempt from the Chinese paper with a valid HSK Level 4 at 180."),
            _p("**Q. How much is tuition?** A. Humanities 26,000 RMB, science, engineering and agriculture 33,800 RMB, medicine 48,000 RMB a year. The 400 RMB application fee is separate and non-refundable."),
            _p("**Q. Can I apply in English?** A. Yes. Five English-taught majors — Finance + AI double bachelor's, International Politics, Tourism Management category, Civil/Hydraulic/Ocean Engineering and Nuclear Engineering and Nuclear Technology — all at the Zhuhai campus. IELTS Academic 6.0 (5.5 each band) or TOEFL iBT 80 (15 each section) is required."),
            _p("**Q. Is there an age cap?** A. The prospectus sets no general age cap. Applicants under 18 on 1 September 2027 submit a guardian's guarantee and notarisation from an adult resident of Guangdong; scholarship applicants also meet that scheme's age rules."),
            _p("**Q. What documents do I prepare?** A. Passport and photo, senior high school graduation or above, transcripts, CSCA report, language score, Foreigner Physical Examination Form with reports, birth certificate, parents' nationality and household proof (where applicable), notarised guardianship (under 18), supporting proof and a police record — 11 items."),
            _p("**Q. Does the university provide housing?** A. On-campus rooms are limited and go first to Chinese Government Scholarship and SYSU international student scholarship holders; self-funded students rent off campus. Every international student needs insurance of 800 RMB or more a year; students without it are not registered."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/303", "label_zh": "다음 카페 요강 글 (V6Iw/303)", "label_en": "Cafe post (V6Iw/303)", "kind": "cafe"},
    ],
}


PAGES = [SYSU_UG]
