# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2027-01-01 13:00 동기화분 (학부 1편)

- 北京航空航天大学 2027 年国际学生本科 — 카페 V6Iw/310 (undergrad, 2027-05-30)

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


# ────────────────────────────────────────────── 北京航空航天大学 2027 国际学生本科
BUAA_UNDERG = {
    "slug": "buaa-undergrad-2027",
    "cat": "undergrad",
    "order": 185,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/310",
    "checked": "2027. 01. 01",
    "title_zh": "北京航空航天大学 2027 年国际学生本科招生简章 — 5 月 30 日截止，HSK 5 级 180，学费 2.5 万元/年，985·双一流",
    "title_en": "Beihang University 2027 bachelor's admissions for international students — closes 30 May, HSK Level 5 at 180, tuition 25,000 RMB a year, 985 · Double First-Class",
    "crumb_zh": "北京航空航天大学 2027 本科",
    "crumb_en": "Beihang University — 2027 Bachelor's",
    "eyebrow_zh": "北京 · 北京航空航天大学（北航）· 工业和信息化部直属 · 985 工程 · 211 工程 · 国家双一流 · 1952 年北京航空学院 / 2027 国际学生本科（2027 年 9 月入学）· 学制 4 年 · 中文授课 49 个专业·英文授课 17 个专业·法文授课 13 个专业 / 2027-05-30 截止 · 网上申请 → 材料审核 → 综合评价面试 → 奖学金评审 → 录取 / 学费 中文 25,000 元/年（生物与医学工程学院·艺术类 30,000）· 英文 30,000 元/年（中西智能学院 80,000）· 法文另告 · 报名费 400 元不退 · 保险费 4 年 3,200 元 · 宿舍 学院路 2 人间 30 元/床/天·杭州 2 人间 2,000 元/床/学年 / HSK 5 级 180（中文）· IELTS 6.0 或 TOEFL 90（英文）· CSCA 必考 · 18~22 岁 · 材料 14 项（个人陈述 · 经济证明 4 年学费总额以上） / 航空航天工程软科世界一流学科排名 9 年世界第 1 · 工程学 ESI 前万分之一 · 双一流学科 8 个 · 两院院士 30 人 · 在校生 45,639 人",
    "eyebrow_en": "BEIJING · BEIHANG UNIVERSITY · DIRECTLY UNDER THE MINISTRY OF INDUSTRY AND INFORMATION TECHNOLOGY · 985 PROJECT · 211 PROJECT · NATIONAL DOUBLE FIRST-CLASS · BEIJING AVIATION COLLEGE 1952 / 2027 INTERNATIONAL BACHELOR'S (SEPTEMBER 2027 ENTRY) · FOUR YEARS · 49 CHINESE-TAUGHT, 17 ENGLISH-TAUGHT AND 13 FRENCH-TAUGHT MAJORS / CLOSES 30 MAY 2027 · APPLY ONLINE → DOCUMENT REVIEW → COMPREHENSIVE ASSESSMENT INTERVIEW → SCHOLARSHIP REVIEW → ADMISSION / TUITION CHINESE-TAUGHT 25,000 RMB A YEAR (SCHOOL OF BIOLOGICAL SCIENCE AND MEDICAL ENGINEERING AND ARTS 30,000) · ENGLISH-TAUGHT 30,000 RMB A YEAR (SINO-SPANISH INTELLIGENCE COLLEGE 80,000) · FRENCH-TAUGHT ANNOUNCED SEPARATELY · 400 RMB NON-REFUNDABLE FEE · INSURANCE 3,200 RMB FOR FOUR YEARS · DORMITORY XUEYUAN ROAD CAMPUS TWIN 30 RMB PER BED PER DAY, HANGZHOU CAMPUS TWIN 2,000 RMB PER BED A YEAR / HSK LEVEL 5 AT 180 (CHINESE) · IELTS 6.0 OR TOEFL 90 (ENGLISH) · CSCA REQUIRED · AGED 18–22 · 14 DOCUMENTS (PERSONAL STATEMENT · FINANCIAL PROOF OF FOUR YEARS' TUITION OR MORE) / AEROSPACE ENGINEERING RANKED WORLD NO. 1 IN SHANGHAI RANKING'S GLOBAL SUBJECT RANKING FOR NINE YEARS RUNNING · ENGINEERING IN ESI'S TOP 0.01% · 8 DOUBLE FIRST-CLASS DISCIPLINES · 30 ACADEMICIANS OF THE TWO ACADEMIES · 45,639 STUDENTS",
    "h1_zh": "北京航空航天大学 2027 年国际学生本科招生简章",
    "h1_en": "Beihang University: 2027 Bachelor's Admissions for International Students",
    "sub_zh": "北京 · 985·211·国家双一流 · 2027-05-30 截止 · 2027 年 9 月入学 · 学制 4 年 · 中文 49 个·英文 17 个·法文 13 个专业 · 学费 中文 25,000 元/年·英文 30,000 元/年 · 报名费 400 元 · HSK 5 级 180 / IELTS 6.0 · CSCA 必考 · 18~22 岁 · 材料 14 项",
    "sub_en": "Beijing · 985 · 211 · national Double First-Class · closes 30 May 2027 · September 2027 entry · four years · 49 Chinese-taught, 17 English-taught and 13 French-taught majors · tuition 25,000 RMB a year Chinese-taught, 30,000 English-taught · 400 RMB application fee · HSK Level 5 at 180 / IELTS 6.0 · CSCA required · aged 18–22 · 14 documents",
    "desc_zh": "北京航空航天大学 2027 年 9 月入学国际学生本科招生简章：2027 年 5 月 30 日截止，学制 4 年。中文授课 21 个学院 49 个专业、英文授课 11 个学院 17 个专业、法文授课 3 个学院 13 个专业。学费中文授课 25,000 元/年（生物与医学工程学院·艺术类 30,000 元），英文授课 30,000 元/年（中西智能学院 80,000 元），报名费 400 元不退，保险费 4 年 3,200 元。中文授课 HSK 5 级 180，英文授课 IELTS 6.0 或 TOEFL 90，所有申请者 CSCA 必考，原则上 18~22 岁。材料 14 项。奖学金含中国政府奖学金 A 类、北航「优才计划」等，除 A 类外均 4 月 30 日截止。",
    "desc_en": "Beihang University's 2027 international bachelor's admissions for September 2027 entry close on 30 May 2027; the programme lasts four years. 49 Chinese-taught majors in 21 schools, 17 English-taught majors in 11 schools and 13 French-taught majors in 3 schools. Tuition is 25,000 RMB a year Chinese-taught (30,000 for the School of Biological Science and Medical Engineering and the arts), 30,000 English-taught (80,000 for the Sino-Spanish Intelligence College); the application fee is 400 RMB non-refundable and insurance 3,200 RMB for four years. Chinese-taught applicants need HSK Level 5 at 180, English-taught IELTS 6.0 or TOEFL 90, CSCA is required of all, and applicants are normally aged 18–22. 14 documents. Scholarships include Chinese Government Scholarship Type A and Beihang's Outstanding Talent Plan, all but Type A closing on 30 April.",
    "lead_zh": "**北京航空航天大学（Beihang University，简称北航）2027 年国际学生本科** 2027 年 9 月入学，**申请截止 2027 年 5 月 30 日**，学制 **4 年**。学校是**新中国第一所航空航天高等学府**，隶属于**工业和信息化部**，是 **985 工程·211 工程·国家「双一流」建设高校**。2027 年招 **中文授课 21 个学院 49 个专业、英文授课 11 个学院 17 个专业、法文授课 3 个学院 13 个专业**。**学费**中文授课 25,000 元/年（生物与医学工程学院·艺术类 30,000 元），英文授课 30,000 元/年（中西智能学院 80,000 元），报名费 **400 元不退**，保险费 **4 年 3,200 元**一次交清。**中文授课 HSK 5 级 180 分以上，英文授课 IELTS 6.0 或 TOEFL 90 以上**，所有申请者 **CSCA 必考**。原则上 **18~22 岁**，材料 **14 项**。",
    "lead_en": "**Beihang University (北京航空航天大学) opens its 2027 international bachelor's admissions** for September 2027 entry, **closing 30 May 2027**, a **four-year** programme. The university was **New China's first higher institution of aeronautics and astronautics**, is directly under the **Ministry of Industry and Information Technology**, and is a **985 Project, 211 Project and national Double First-Class** university. The 2027 intake offers **49 Chinese-taught majors in 21 schools, 17 English-taught majors in 11 schools and 13 French-taught majors in 3 schools**. **Tuition** is 25,000 RMB a year for Chinese-taught programmes (30,000 for the School of Biological Science and Medical Engineering and the arts) and 30,000 RMB a year for English-taught programmes (80,000 for the Sino-Spanish Intelligence College), the application fee **400 RMB non-refundable**, and insurance **3,200 RMB for four years** paid in one go. **Chinese-taught: HSK Level 5 at 180 or above; English-taught: IELTS 6.0 or TOEFL 90 or above**; **CSCA is required of all applicants**. Applicants are normally **aged 18–22**, with **14 documents**.",
    "tags_zh": [
        "2027 年 9 月入学 · 本科 · 学制 4 年 · 2027-05-30 截止",
        "中文授课 21 个学院 49 个专业 · 英文授课 11 个学院 17 个专业 · 法文授课 3 个学院 13 个专业",
        "学费 中文 25,000 元/年（生物与医学工程学院·艺术类 30,000 元）· 英文 30,000 元/年（中西智能学院 80,000 元）· 法文另告 · 报名费 400 元不退 · 保险费 4 年 3,200 元",
        "宿舍 学院路校区 2 人间 30 元/床/天 · 杭州国际校区 2 人间 2,000 元/床/学年 · 水电暖另计",
        "HSK 5 级 180（中文授课·2 年内）· IELTS 6.0 或 TOEFL 90（英文授课·2 年内）· 英文授课学历可凭英语授课证明替代 · 法文授课按学院要求",
        "CSCA 必考 — 各专业考试科目见学校 CSCA 科目要求 · 原则上 18~22 岁 · 高中毕业及以上学历",
        "材料 14 项 — 护照（2028-03-01 之后）· 高中毕业证 · 3 年成绩单 · CSCA 成绩 · 语言证明 · 体检表及验血 6 个月 · 经济担保书 · 经济担保人存款证明（4 年学费总额以上）· 出生证明 · 父母双方国籍证明 · 无犯罪记录 6 个月 · 诚信承诺书 · 监护人保证书公证（未满 18 岁）· 其他补充材料（艺术类作品集）",
        "奖学金 中国政府奖学金 A 类（国别·中文授课专业）· 北航「优才计划」· 北航外国留学生专项合作奖学金 · 北京市外国留学生政府奖学金 · 北航外国留学生奖学金（新生）— 除 A 类外均 2027-04-30 截止",
        "1952 年北京航空学院 · 1988 年现名 · 工信部直属 · 985·211·双一流 · 双一流学科 8 个 · 航空航天工程软科世界一流学科 9 年世界第 1 · 工程学 ESI 前万分之一 · 在校生 45,639 人",
    ],
    "tags_en": [
        "September 2027 entry · bachelor's · four years · closes 30 May 2027",
        "Chinese-taught: 49 majors in 21 schools · English-taught: 17 majors in 11 schools · French-taught: 13 majors in 3 schools",
        "Tuition Chinese-taught 25,000 RMB a year (School of Biological Science and Medical Engineering and arts 30,000) · English-taught 30,000 RMB a year (Sino-Spanish Intelligence College 80,000) · French-taught announced separately · 400 RMB non-refundable fee · insurance 3,200 RMB for four years",
        "Dormitory: Xueyuan Road campus twin 30 RMB per bed per day · Hangzhou International Campus twin 2,000 RMB per bed a year · utilities extra",
        "HSK Level 5 at 180 (Chinese-taught, within two years) · IELTS 6.0 or TOEFL 90 (English-taught, within two years) · English-medium schooling certificate accepted · French-taught per school requirements",
        "CSCA required — subjects per the university's CSCA subject requirements · normally aged 18–22 · senior high school or above",
        "14 documents — passport (valid beyond 2028-03-01) · high school diploma · three years of transcripts · CSCA results · language proof · medical form and blood test six months · financial sponsor letter · sponsor's bank deposit certificate (four years' tuition or more) · birth certificate · both parents' nationality proof · police record six months · integrity undertaking · guardian guarantee notarised (under 18) · other supporting materials (portfolio for arts)",
        "Scholarships: Chinese Government Scholarship Type A (bilateral, Chinese-taught majors only) · Beihang Outstanding Talent Plan · Beihang Special Cooperation Scholarship · Beijing Municipal Government Scholarship · Beihang International Student Scholarship (new entrants) — all but Type A close 30 April 2027",
        "Beijing Aviation College 1952 · present name 1988 · under the Ministry of Industry and Information Technology · 985 · 211 · Double First-Class · 8 Double First-Class disciplines · Aerospace Engineering world No. 1 for nine years in Shanghai Ranking · Engineering in ESI's top 0.01% · 45,639 students",
    ],
    "facts_zh": [
        ["学校", "**北京航空航天大学（Beihang University，简称北航）** · 北京 · 1952 年全国高校院系调整，北京工业学院航空系·清华大学航空工程学院·四川大学航空系合并成立**北京航空学院**，1988 年改为现名 · **新中国第一所航空航天高等学府** · **工业和信息化部直属** · 全国首批 16 所重点大学之一 · 1995 年 211 工程 · 2001 年 985 工程 · 2017 年国家「双一流」建设大学 · 校区：学院路校区（海淀区）·沙河校区（昌平区）·杭州国际校园（浙江省杭州市）·雄安校区（建设中），北京与杭州校区面积合计 4,000 余亩"],
        ["项目", "**2027 年国际学生本科** · 2027 年 9 月入学 · **学制 4 年** · **中文授课 21 个学院 49 个专业 · 英文授课 11 个学院 17 个专业 · 法文授课 3 个学院 13 个专业** · 网上申请系统「北京航空航天大学国际学生在线申请系统」"],
        ["时间", "**申请截止 2027 年 5 月 30 日**（当天前完成网上申请与材料提交，审核未通过的材料也须在当天前补齐）· 入学 **2027 年 9 月** · 奖学金（除中国政府奖学金 A 类外）均 **2027 年 4 月 30 日**截止"],
        ["申请资格", "**持有效外国护照的非中国籍公民**，符合《国籍法》和教育部《教外函〔2020〕12 号》规定的国籍·申请资格 · 身心健康、品行端正、对华友好 · **原则上 18~22 岁** · **高中毕业及以上学历** · 2027-09-01 基准未满 18 岁者须提交居住在北京或杭州的、有经济能力的成年监护人的《监护人保证书》公证书"],
        ["语言要求", "**中文授课** — HSK 5 级及以上，180 分以上（2 年以内有效）· **英文授课** — 母语非英语者 IELTS 6.0 以上或 TOEFL 90 分以上（2 年以内有效）；高中全阶段英语授课者可提交学校出具的英语授课证明经学校认定后替代 · **法文授课** — 按申请学院规定的该专业语言要求"],
        ["CSCA", "**所有申请者必考** — 国家留学基金管理委员会主办的来华留学本科入学学业水平测试（CSCA）成绩 · 各专业考试科目见《北京航空航天大学国际学生本科 CSCA 测试科目要求》"],
        ["学费（元/年）", "**中文授课** 理工类（生物与医学工程学院除外）·经管类·文法类 **25,000 元/学年**；**生物与医学工程学院专业·艺术类 30,000 元/学年** · **英文授课 30,000 元/学年**（中西智能学院专业 80,000 元/学年）· **法文授课** 学费标准另行通知 · **报名费 400 元**（银行汇款，一经缴纳不退）· **保险费 3,200 元**（4 个学年合计，注册时须一次购买 4 年综合医疗保险）· **宿舍** 北京学院路校区 2 人间 30 元/床/天；杭州国际校园 2 人间 2,000 元/床/学年（留学生公寓须提前预约，预约办法正式录取后通知；住宿费按实际入住宿舍标准，水电·暖气费另计）"],
        ["专业", "**中文授课 49 个专业（21 个学院）** — 材料·电子信息·自动化·能源动力·航空科学·计算机·机械·生物医学·交通科学·宇航·仪器光电·软件·集成电路·物理·空间地球科学·人工智能·经济管理·人文社会·外语·法学·新媒体艺术设计；**授课地点均为北京学院路校区** · **英文授课 17 个专业（11 个学院）** — 通信工程·飞行器设计与工程·低空技术与工程·计算机科学与技术·机械工程·机器人工程·安全工程·飞行器质量与可靠性·人工智能·软件工程·信息安全·生物医学工程·中西智能学院 4 个专业·国际经济与贸易；其中通信工程·计算机科学与技术·人工智能·生物医学工程·国际经济与贸易·中西智能学院 4 个专业在**杭州国际校园**，其余在学院路校区 · **法文授课 13 个专业（3 个学院）** — 中法未来科技学院（材料科学与工程·计算机科学与技术·微电子科学与工程·航空航天工程·生物医学工程）·中法工程师学院（数学与应用数学·信息与计算科学·应用物理·人工智能）·中法航空学院（交通运输·飞行器适航技术·测控技术与仪器·电子信息工程），分属杭州国际校园与学院路校区"],
        ["奖学金", "**中国政府奖学金 A 类（国别双边）** — 仅限中文授课专业，经本国留学生派遣部门确认申请时间与机构代码，在 CSC 系统按 Type A 填报，第一志愿为北京航空航天大学，全额或部分奖学金 · **北航国际学生本科新生「优才计划」奖学金** — 高三应届毕业生、成绩优秀、入学考试综合成绩优秀、学校推荐；有专业相关特长·获奖·专利，省（市）级三等以上文体特长者优先；**2027-04-30 截止** — 学费 100% 免除·生活费·校内住宿 · **北航外国留学生专项合作奖学金** — 与学校有合作关系的国内外机构推荐的应届高三毕业生；2027-04-30 — 学费 100%·80%·50%·20% 免除 · **北京市外国留学生政府奖学金** — 仅限北京校区专业；2027-04-30 — 全额奖学金或学费 100%·保险费免除 · **北航外国留学生奖学金（新生）** — 应届高三毕业生、成绩优秀、入学考试综合成绩优秀；2027-04-30 — 学费 100%·80%·50%·20% 免除 · 除 A 类外，奖学金材料须与入学申请材料一起上传到在线申请系统，未上传者视为未申请奖学金"],
        ["申请流程", "① 参加 CSCA 取得成绩 → ② 在北京航空航天大学国际学生在线申请系统用个人邮箱注册账号并填报（邮箱在提交至入学期间不能更改）→ ③ 上传 14 项材料原件扫描件（非中英文材料附公证译文）→ ④ 按系统提示以银行汇款缴纳报名费 400 元并上传缴费凭证（凭证须写申请者护照英文姓名和护照号）→ ⑤ 报名费审核通过后在系统正式提交 → ⑥ 材料审核·综合评价面试·奖学金评审 → 正式录取"],
        ["申请材料", "**14 项** — ① 护照信息页（有效期至 **2028-03-01** 之后；中国大陆境内者附有效签证页或居留许可页；提交至入学期间不能更换护照）② 高中毕业证书（应届生先交预毕业证明，正式录取前交正式毕业证，入学时验原件）③ 高中全阶段成绩单 ④ **CSCA 成绩单** ⑤ 语言能力证明（HSK 5 级 180 / IELTS 6.0·TOEFL 90 等）⑥ 《外国人体格检查表》及验血结果（正规医疗机构逐项检查，中英文填写，医生签名·机构盖章，检查日起 6 个月有效）⑦ 经济担保人保证书（学校指定格式）⑧ **经济担保人财力证明 — 4 年学费总额以上的银行存款证明** ⑨ 申请者出生证明 ⑩ 出生时父母双方的国籍证明文件 ⑪ 无犯罪记录证明（签发日起 6 个月有效；在中国累计停留 180 天以上者提交居住地公安机关出入境管理部门出具的；不足 180 天者提交前任居住国·地区证明及在陆停留说明）⑫ 诚信承诺书（学校指定格式）⑬ 《监护人保证书》公证书（2027-09-01 基准未满 18 岁者；监护人须为北京或杭州居住的有经济能力成年人）⑭ 其他补充材料（获奖证书、自我介绍、作品集等；艺术类申请者提交绘画作品集）"],
    ],
    "facts_en": [
        ["University", "**Beihang University (北京航空航天大学, BUAA)** · Beijing · in the 1952 national readjustment of university departments, the aviation department of Beijing Institute of Technology, the School of Aeronautical Engineering of Tsinghua University and the aviation department of Sichuan University merged into **Beijing Aviation College**, renamed in 1988 · **New China's first higher institution of aeronautics and astronautics** · **directly under the Ministry of Industry and Information Technology** · one of the first 16 national key universities · 211 Project 1995 · 985 Project 2001 · national Double First-Class university 2017 · campuses: Xueyuan Road (Haidian District), Shahe (Changping District), Hangzhou International Campus (Hangzhou, Zhejiang) and the Xiong'an campus (under construction), with the Beijing and Hangzhou campuses covering more than 4,000 mu"],
        ["Programme", "**2027 international bachelor's** · September 2027 entry · **four years** · **49 Chinese-taught majors in 21 schools · 17 English-taught majors in 11 schools · 13 French-taught majors in 3 schools** · apply in the Beihang online application system for international students"],
        ["Timeline", "**Applications close 30 May 2027** (online application and documents by that day, and any documents failing review completed by that day too) · entry **September 2027** · scholarships (other than Chinese Government Scholarship Type A) all close **30 April 2027**"],
        ["Eligibility", "**Non-Chinese citizens with a valid foreign passport**, meeting the nationality and eligibility rules of the Nationality Law and the Ministry of Education's Jiaowaihan [2020] No. 12 · physically and mentally healthy, good conduct, friendly to China · **normally aged 18–22** · **senior high school graduation or above** · under 18 on 1 September 2027 requires a notarised guardian guarantee from a financially capable adult living in Beijing or Hangzhou"],
        ["Language", "**Chinese-taught** — HSK Level 5 or above, at 180 or more (valid two years) · **English-taught** — non-native English speakers IELTS 6.0 or above or TOEFL 90 or above (valid two years); those who studied the whole of high school in English may submit a school certificate of English-medium instruction for recognition instead · **French-taught** — the language requirement of the applying school for that major"],
        ["CSCA", "**Required of every applicant** — CSCA results (the college scholastic competence test for international students organised by the China Scholarship Council) · subjects per Beihang's CSCA subject requirements for international undergraduate applicants"],
        ["Tuition (RMB/year)", "**Chinese-taught** science and engineering (except the School of Biological Science and Medical Engineering), economics and management, humanities and law **25,000 RMB a year**; **School of Biological Science and Medical Engineering and arts 30,000 RMB a year** · **English-taught 30,000 RMB a year** (Sino-Spanish Intelligence College 80,000 RMB a year) · **French-taught** tuition announced separately · **application fee 400 RMB** (bank transfer, non-refundable) · **insurance 3,200 RMB** (four academic years in all; four years of comprehensive medical insurance bought at registration) · **dormitory** Xueyuan Road campus twin 30 RMB per bed per day; Hangzhou International Campus twin 2,000 RMB per bed a year (international student apartments must be reserved in advance; the method is notified after formal admission; charged per the room actually occupied, utilities and heating extra)"],
        ["Majors", "**Chinese-taught: 49 majors in 21 schools** — materials, electronic information, automation, energy and power, aeronautical science, computer, mechanical, biomedical, transportation science, astronautics, instrumentation and optoelectronics, software, integrated circuits, physics, space and earth science, artificial intelligence, economics and management, humanities and social sciences, foreign languages, law, new media art and design; **all taught at the Xueyuan Road campus in Beijing** · **English-taught: 17 majors in 11 schools** — communication engineering, aircraft design and engineering, low-altitude technology and engineering, computer science and technology, mechanical engineering, robotics engineering, safety engineering, aircraft quality and reliability, artificial intelligence, software engineering, information security, biomedical engineering, the four majors of the Sino-Spanish Intelligence College and international economics and trade; communication engineering, computer science and technology, artificial intelligence, biomedical engineering, international economics and trade and the four Sino-Spanish Intelligence College majors are at the **Hangzhou International Campus**, the rest at Xueyuan Road · **French-taught: 13 majors in 3 schools** — Sino-French Future Technology School (materials science and engineering, computer science and technology, microelectronics science and engineering, aerospace engineering, biomedical engineering), Sino-French Engineer School (mathematics and applied mathematics, information and computing science, applied physics, artificial intelligence) and Sino-French Aviation School (transportation, aircraft airworthiness technology, measurement and control technology and instruments, electronic information engineering), split between the Hangzhou International Campus and Xueyuan Road"],
        ["Scholarships", "**Chinese Government Scholarship Type A (bilateral)** — Chinese-taught majors only, with dates and agency code from the home study-abroad dispatching body, entered in the CSC system as Type A with Beihang as first choice, full or partial award · **Beihang Outstanding Talent Plan for new international undergraduates** — final-year high school students with strong results, strong comprehensive entrance assessment results and school recommendation; relevant special skills, awards or patents and provincial or municipal level-three arts or sports skills preferred; **closes 30 April 2027** — 100% tuition waiver, stipend and on-campus housing · **Beihang Special Cooperation Scholarship for international students** — final-year high school students recommended by partner institutions in China or abroad; 30 April 2027 — tuition waived 100%, 80%, 50% or 20% · **Beijing Municipal Government Scholarship for international students** — Beijing campus majors only; 30 April 2027 — full scholarship or 100% tuition and insurance waiver · **Beihang International Student Scholarship (new entrants)** — final-year high school students with strong results and strong comprehensive entrance assessment results; 30 April 2027 — tuition waived 100%, 80%, 50% or 20% · except Type A, scholarship documents go into the online application system together with the admission documents; without them no scholarship application is counted"],
        ["Application process", "(1) Sit the CSCA and obtain results → (2) open an account with a personal email in the Beihang online application system and fill in the form (the email cannot change from submission to entry) → (3) upload scans of the 14 documents (notarised translation for languages other than Chinese or English) → (4) pay the 400 RMB application fee by bank transfer as instructed and upload the receipt (with the passport's English name and passport number) → (5) submit formally in the system once the fee is reviewed → (6) document review, comprehensive assessment interview and scholarship review → formal admission"],
        ["Documents", "**14 items** — (1) passport information page (valid beyond **2028-03-01**; visa or residence permit page for those in mainland China; the passport cannot be replaced from submission to entry) (2) high school diploma (graduating students submit a pre-graduation certificate first, the formal diploma before formal admission, original checked at entry) (3) full high school transcripts (4) **CSCA results** (5) language proof (HSK Level 5 at 180, IELTS 6.0, TOEFL 90 and so on) (6) Foreigner Physical Examination Form with blood test results (regular medical institution, item by item, in Chinese or English, signed and stamped, valid six months from the test date) (7) financial sponsor's letter of guarantee (university form) (8) **sponsor's proof of funds — bank deposit certificate of four years' tuition or more** (9) applicant's birth certificate (10) nationality proof of both parents at the applicant's birth (11) police record (valid six months from issue; those who stayed in China 180 days or more submit one from the exit-entry department of the public security bureau where they live, those under 180 days submit the previous country's record and an explanation of their stay) (12) integrity undertaking (university form) (13) notarised guardian guarantee (under 18 on 1 September 2027; guardian a financially capable adult living in Beijing or Hangzhou) (14) other supporting materials (awards, self-introduction, portfolio and so on; arts applicants submit an art portfolio)"],
    ],
    "secs_zh": [
        {"id": "dates", "label": "DATES", "h": "2027-05-30 截止 · 2027 年 9 月入学 · 学制 4 年 · 中文 49·英文 17·法文 13 个专业", "body": [
            _p("**北京航空航天大学** 2027 年国际学生本科招 2027 年 9 月入学，学制 **4 年**。**申请截止 2027 年 5 月 30 日** — 当天前完成网上申请和材料提交，审核未通过的材料也须在当天前补齐。"),
            _t(["项目", "2027 年标准"], [
                ["入学", "**2027 年 9 月**"],
                ["学制", "4 年"],
                ["申请截止", "**2027 年 5 月 30 日**"],
                ["招生专业", "中文授课 49 个（21 个学院）· 英文授课 17 个（11 个学院）· 法文授课 13 个（3 个学院）"],
                ["申请系统", "北京航空航天大学国际学生在线申请系统"],
                ["选拔", "材料审核 → 综合评价面试 → 奖学金评审 → 录取"],
                ["学费", "中文 25,000 元/年（生物与医学工程学院·艺术类 30,000）· 英文 30,000 元/年（中西智能学院 80,000）· 法文另告"],
                ["报名费", "400 元 — 银行汇款，不退"],
                ["奖学金截止", "除中国政府奖学金 A 类外均 **2027 年 4 月 30 日**"],
            ]),
            _n("日期以北京航空航天大学公告为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "非中国籍 · 原则上 18~22 岁 · 高中毕业 · HSK 5 级 180 / IELTS 6.0 · CSCA 必考", "body": [
            _p("申请者须为**持有效外国护照的非中国籍公民**，符合《中华人民共和国国籍法》和教育部《教外函〔2020〕12 号》规定的国籍·申请资格。须身心健康、品行端正、对华友好。"),
            _p("年龄**原则上 18~22 岁**，**高中毕业及以上学历**。2027 年 9 月 1 日基准未满 18 岁者，须提交居住在北京或杭州的、有经济能力的成年监护人的《监护人保证书》公证书。"),
            _t(["项目", "2027 年标准"], [
                ["国籍", "有效外国护照的非中国籍公民 — 符合《国籍法》和《教外函〔2020〕12 号》"],
                ["年龄", "**原则上 18~22 岁** — 2027-09-01 基准未满 18 岁提交北京或杭州居住的成年监护人《监护人保证书》公证书"],
                ["学历", "高中毕业及以上学历"],
                ["健康·品行", "身心健康、品行端正、对华友好"],
                ["中文授课", "HSK 5 级及以上，180 分以上（2 年以内有效）"],
                ["英文授课", "母语非英语者 IELTS 6.0 以上或 TOEFL 90 分以上（2 年以内有效）；高中全阶段英语授课者可用学校英语授课证明替代"],
                ["法文授课", "按申请学院规定的该专业语言要求"],
                ["CSCA", "**必考** — 各专业考试科目见学校《国际学生本科 CSCA 测试科目要求》"],
            ]),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "中文授课 49 个（21 个学院）· 英文授课 17 个（11 个学院）· 法文授课 13 个（3 个学院）", "body": [
            _p("2027 年国际学生本科招 **中文授课 21 个学院 49 个专业、英文授课 11 个学院 17 个专业、法文授课 3 个学院 13 个专业**。中文授课专业的学习地点**均为北京学院路校区**；先选授课语言，再在对应语言内选择专业。"),
            _p("英文授课中，**通信工程、计算机科学与技术、人工智能、生物医学工程、国际经济与贸易**和中西智能学院的 4 个专业在**杭州国际校园**学习，**飞行器设计与工程、低空技术与工程、机械工程、机器人工程、安全工程、飞行器质量与可靠性、软件工程、信息安全**在北京学院路校区。法文授课 13 个专业分属杭州国际校园与学院路校区。"),
            _t(["授课语言", "2027 年招生专业"], [
                ["中文授课", "49 个专业 · 21 个学院 — 材料·电子信息·自动化·能源动力·航空科学·计算机·机械·生物医学·交通科学·宇航·仪器光电·软件·集成电路·物理·空间地球科学·人工智能·经济管理·人文社会·外语·法学·新媒体艺术设计。授课地点为北京学院路校区"],
                ["英文授课", "17 个专业 · 11 个学院 — 通信工程·飞行器设计与工程·低空技术与工程·计算机科学与技术·机械工程·机器人工程·安全工程·飞行器质量与可靠性·人工智能·软件工程·信息安全·生物医学工程·中西智能学院 4 个专业·国际经济与贸易。杭州国际校园：通信工程·计算机科学与技术·人工智能·生物医学工程·国际经济与贸易·中西智能学院 4 个专业 / 学院路校区：其余"],
                ["法文授课", "13 个专业 · 3 个学院 — 中法未来科技学院（材料科学与工程·计算机科学与技术·微电子科学与工程·航空航天工程·生物医学工程）·中法工程师学院（数学与应用数学·信息与计算科学·应用物理·人工智能）·中法航空学院（交通运输·飞行器适航技术·测控技术与仪器·电子信息工程）。分属杭州国际校园 / 学院路校区"],
            ]),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "中文授课 HSK 5 级 180 · 英文授课 IELTS 6.0 或 TOEFL 90 · 2 年内有效", "body": [
            _p("**中文授课**申请者提交 2 年以内有效的 **HSK 5 级及以上成绩（180 分以上）**。**英文授课**申请者，母语非英语的，提交 2 年以内有效的 **IELTS 6.0 以上或 TOEFL 90 分以上**成绩；高中全阶段以英语授课的，可提交学校出具的英语授课证明，经学校认定后替代语言成绩。**法文授课**按申请学院规定的该专业语言要求。"),
            _t(["授课语言", "2027 年语言要求"], [
                ["中文授课", "**HSK 5 级及以上，180 分以上** — 2 年以内有效"],
                ["英文授课", "母语非英语者 **IELTS 6.0 以上或 TOEFL 90 分以上** — 2 年以内有效；高中全阶段英语授课者提交学校英语授课证明，经学校认定后替代"],
                ["法文授课", "按申请学院规定的该专业语言要求"],
            ]),
        ]},
        {"id": "csca", "label": "CSCA", "h": "所有申请者必考 CSCA · 各专业考试科目见学校 CSCA 科目要求", "body": [
            _p("所有申请者都须参加国家留学基金管理委员会主办的 **来华留学本科入学学业水平测试（CSCA）** 并提交成绩。各专业考试科目见《北京航空航天大学国际学生本科 CSCA 测试科目要求》。"),
            _t(["项目", "2027 年标准"], [
                ["是否必考", "**所有申请者必考**"],
                ["考试科目", "各专业科目见《北京航空航天大学国际学生本科 CSCA 测试科目要求》"],
                ["提交", "CSCA 成绩单 — 申请材料第 4 项"],
            ]),
        ]},
        {"id": "fees", "label": "FEES", "h": "学费 中文 25,000·英文 30,000 元/年 · 报名费 400 元 · 保险费 4 年 3,200 元 · 宿舍 30 元/床/天", "body": [
            _p("学制 4 年，**报名费 400 元**，银行汇款，一旦缴纳不退。**中文授课**学费：理工类（生物与医学工程学院除外）·经管类·文法类 **25,000 元/学年**，生物与医学工程学院专业和艺术类 **30,000 元/学年**。**英文授课 30,000 元/学年**，中西智能学院专业 **80,000 元/学年**。**法文授课**学费另行通知。"),
            _p("**保险费 3,200 元**，是 4 个学年合计金额，所有学生注册时须一次购买 4 年综合医疗保险。宿舍：北京学院路校区 2 人间 **30 元/床/天**，杭州国际校园 2 人间 **2,000 元/床/学年**。留学生公寓须提前预约，预约办法正式录取后通知；住宿费按实际入住宿舍标准，水电·暖气费另计。"),
            _t(["项目", "2027 年金额"], [
                ["学费 — 中文授课", "理工类（生物与医学工程学院除外）·经管类·文法类 25,000 元/学年 · 生物与医学工程学院专业·艺术类 30,000 元/学年"],
                ["学费 — 英文授课", "30,000 元/学年（中西智能学院除外）· 中西智能学院专业 80,000 元/学年"],
                ["学费 — 法文授课", "学费标准另行通知"],
                ["报名费", "400 元 — 银行汇款，一经缴纳不退"],
                ["保险费", "3,200 元 — 4 个学年合计；注册时一次购买 4 年综合医疗保险"],
                ["宿舍 — 北京学院路校区", "2 人间，30 元/床/天"],
                ["宿舍 — 杭州国际校园", "2 人间，2,000 元/床/学年"],
                ["宿舍预约·其他", "留学生公寓须提前预约，预约办法正式录取后通知；住宿费按实际入住宿舍标准，水电·暖气费另计"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "中国政府奖学金 A 类·北航「优才计划」·专项合作·北京市政府·北航新生奖学金 — 除 A 类外 4 月 30 日截止", "body": [
            _p("国际学生本科新生奖学金分**中国政府奖学金 A 类**和**北京航空航天大学直接设立的奖学金**。**中国政府奖学金 A 类**仅限中文授课专业，须向本国留学生派遣部门确认申请时间和机构代码。"),
            _p("**北航「优才计划」奖学金**提供学费 100% 免除·生活费·校内住宿；**北航外国留学生专项合作奖学金**、**北京市外国留学生政府奖学金**、**北航外国留学生奖学金（新生）** 按 100%~20% 分档免除学费。除中国政府奖学金 A 类外，这 4 项均 **2027 年 4 月 30 日**截止，奖学金材料须与入学申请材料一起上传到在线申请系统；未上传者视为未申请奖学金。"),
            _t(["奖学金", "2027 年内容"], [
                ["中国政府奖学金 A 类（国别双边）", "仅限中文授课专业。向本国留学生派遣部门确认申请时间·机构代码，在 CSC 系统按 Type A 填报，第一志愿为北京航空航天大学。全额或部分奖学金"],
                ["北航国际学生本科新生「优才计划」奖学金", "高三应届毕业生、成绩优秀、入学考试综合成绩优秀、学校推荐。有专业相关特长·获奖·专利，省（市）级三等以上文体特长者优先。截止 2027-04-30 — 学费 100% 免除·生活费·校内住宿"],
                ["北航外国留学生专项合作奖学金", "与学校有合作关系的国内外机构推荐的应届高三毕业生。截止 2027-04-30 — 学费 100%·80%·50%·20% 免除"],
                ["北京市外国留学生政府奖学金", "仅限北京校区专业。截止 2027-04-30 — 全额奖学金或学费 100%·保险费免除"],
                ["北航外国留学生奖学金（新生）", "应届高三毕业生、成绩优秀、入学考试综合成绩优秀。截止 2027-04-30 — 学费 100%·80%·50%·20% 免除"],
                ["申请方法", "除中国政府奖学金 A 类外，把相应奖学金材料与入学申请材料一起上传到在线申请系统。未上传者视为未申请奖学金"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "CSCA 应试 → 在线申请·报名费 400 元 → 材料审核·综合评价面试 → 录取", "body": [
            _p("申请顺序是先参加 **CSCA** 取得成绩，然后在**北京航空航天大学国际学生在线申请系统**用个人邮箱注册账号并填报。个人邮箱是申请和录取通知的重要渠道，**提交至入学期间不能更改**。"),
            _p("上传全部材料后，按系统提示以银行汇款缴纳**报名费 400 元**并上传缴费凭证，凭证须写申请者护照英文姓名和护照号。报名费审核通过后在系统**正式提交**，再经材料审核·综合评价面试（奖学金申请者另经奖学金评审）确定正式录取。"),
            _t(["顺序", "2027 年申请流程"], [
                ["1", "CSCA 考试 — 参加国家留学基金管理委员会主办的来华留学本科入学学业水平测试（CSCA），取得成绩"],
                ["2", "在线注册 — 在北京航空航天大学国际学生在线申请系统用个人邮箱注册账号并填报。提交至入学期间邮箱不能更改"],
                ["3", "上传材料 — 14 项材料的原件扫描件在线上传。非中英文材料附公证译文"],
                ["4", "缴纳报名费 — 按系统提示以银行汇款缴纳 400 元并上传缴费凭证。凭证写护照英文姓名和护照号"],
                ["5", "正式提交 — 报名费审核通过后在系统正式提交申请，留意申请状态和个人邮箱通知"],
                ["6", "审核·面试·录取 — 材料审核和综合评价面试；奖学金申请者经奖学金评审后确定正式录取"],
            ]),
            _t(["序号", "提交材料 14 项 — 2027 年国际学生本科"], [
                ["1", "护照信息页 — 有效期至 2028 年 3 月 1 日之后。在中国大陆境内者附有效签证页或居留许可页。提交至入学期间不能更换护照（更换时须告知学校并提交新护照和旧护照信息页）"],
                ["2", "高中毕业证书 — 应届生先交学校预毕业证明，正式录取前交正式毕业证。入学时验原件"],
                ["3", "高中全阶段成绩单"],
                ["4", "**CSCA 成绩单** — 教育部来华留学本科入学学业水平测试成绩"],
                ["5", "**语言能力证明** — 符合申请专业授课语言要求的 HSK 5 级 180 / IELTS 6.0·TOEFL 90 等"],
                ["6", "《外国人体格检查表》及验血结果 — 正规医疗机构逐项检查，中英文填写，医生签名·机构盖章，检查日起 6 个月有效"],
                ["7", "经济担保人保证书 — 学校指定格式"],
                ["8", "**经济担保人财力证明** — 4 年学费总额以上的银行存款证明"],
                ["9", "申请者出生证明"],
                ["10", "出生时父母双方的国籍证明文件 — 护照·身份证·已取得的外国永居证明等"],
                ["11", "无犯罪记录证明 — 签发日起 6 个月有效，申请者所在地公安机关出具。在中国累计停留 180 天以上者在居住地公安机关出入境管理部门办理；不足 180 天者提交前任居住国·地区证明及在陆停留说明"],
                ["12", "诚信承诺书 — 学校指定格式。材料失实即取消申请资格"],
                ["13", "《监护人保证书》公证书 — 2027 年 9 月 1 日基准未满 18 岁者提交。监护人为校区城市（北京或杭州）居住的有经济能力成年人"],
                ["14", "其他补充材料 — 获奖证书、自我介绍、作品集等。艺术类申请者提交绘画作品集"],
            ]),
            _n("材料须为中文或英文，其他语言附公证译文；所有材料只在在线申请系统上传原件扫描件，不交纸质材料。材料失实即取消申请资格。"),
        ]},
        {"id": "campuses", "label": "CAMPUSES", "h": "学院路校区 · 沙河校区 · 杭州国际校园 · 雄安校区（建设中）", "body": [
            _p("**学院路校区**在北京市海淀区学院路 37 号。校区东南门外是地铁 10 号线西土城站，南门外是地铁 10 号线和 13 号线知春路站。"),
            _p("**沙河校区**在北京市昌平区沙河高教园南三街 9 号。据国际学生生活指南，最近的地铁站是昌平线沙河站和沙河高教园站，距校区约 1.2 公里，在校区东门公交站乘昌 66 路或学校班车约 5 分钟到沙河站。"),
            _p("**杭州国际校园**在浙江省杭州市。中文授课专业全部在学院路校区；英文·法文授课中在杭州国际校园学习的专业以申请时专业旁的标注区分。"),
            _t(["校区", "地址·交通"], [
                ["学院路校区", "北京市海淀区学院路 37 号 — 东南门外地铁 10 号线西土城站，南门外地铁 10 号线·13 号线知春路站"],
                ["沙河校区", "北京市昌平区沙河高教园南三街 9 号 — 昌平线沙河站·沙河高教园站约 1.2 公里，昌 66 路或学校班车约 5 分钟"],
                ["杭州国际校园", "浙江省杭州市 — 部分英文·法文授课专业"],
                ["雄安校区", "建设中"],
            ]),
        ]},
        {"id": "about", "label": "ABOUT", "h": "1952 年北京航空学院 · 工信部直属 · 985·211·双一流 · 双一流学科 8 个 · 在校生 45,639 人", "body": [
            _p("**北京航空航天大学** 1952 年全国高校院系调整时，由北京工业学院航空系、清华大学航空工程学院、四川大学航空系合并成立**北京航空学院**，1988 年改为现名，是**新中国第一所航空航天高等学府**。现为**工业和信息化部直属**大学，全国首批 16 所重点大学之一，1995 年进入 211 工程，2001 年进入 985 工程，2017 年入选国家「双一流」建设大学。"),
            _p("有 10 个学科门类、38 个一级学科、36 个博士学位授权点、32 个博士后科研流动站、**8 个国家「双一流」建设学科**、4 个一流学科培育行动。**航空航天工程在软科世界一流学科排名连续 9 年世界第 1**，仪器科学、交通运输工程等 5 个学科进入 2026 年世界前 10，**工程学进入 ESI 全球前万分之一**。"),
            _p("设本科专业 81 个，国家级一流本科专业建设点 48 个，国家级一流本科课程 97 门。在校本科生 17,611 人、硕士研究生 16,446 人、博士研究生 11,582 人（合计 45,639 人）；教职工 6,304 人，专任教师 3,082 人，在职两院院士 30 人，国家级人才 719 人。已培养两院院士 100 余名和 29 万余名毕业生，参与了航空发动机、大型客机、天宫、北斗、探月、探火等国家重大工程，国产大型客机 C919 首飞也有学校团队参与。"),
            _t(["项目", "北京航空航天大学"], [
                ["沿革", "1952 年全国高校院系调整，北京工业学院航空系·清华大学航空工程学院·四川大学航空系合并成立北京航空学院，1988 年改为现名。新中国第一所航空航天高等学府"],
                ["层次", "工业和信息化部直属 · 全国首批 16 所重点大学 · 1995 年 211 工程 · 2001 年 985 工程 · 2017 年国家「双一流」建设大学"],
                ["校区", "北京学院路校区（海淀区学院路 37 号）· 北京沙河校区（昌平区沙河高教园南三街 9 号）· 杭州国际校园 · 雄安校区（建设中）。北京·杭州校区合计面积 4,000 余亩"],
                ["学科", "10 个学科门类 · 一级学科 38 个 · 博士学位授权点 36 个 · 博士后流动站 32 个 · 国家「双一流」建设学科 8 个 · 一流学科培育行动 4 个。航空航天工程软科世界一流学科排名连续 9 年世界第 1，仪器科学·交通运输工程等 5 个学科 2026 年世界前 10，工程学 ESI 全球前万分之一"],
                ["本科·研究生", "本科专业 81 个，国家级一流本科专业建设点 48 个，国家级一流本科课程 97 门。国家级教学名师 11 名，国家级教学团队 5 个"],
                ["规模", "本科生 17,611 人 · 硕士研究生 16,446 人 · 博士研究生 11,582 人 — 专任教师 3,082 人，教职工 6,304 人，在职两院院士 30 人，国家级人才 719 人"],
                ["成果", "培养两院院士 100 余名和 29 万余名毕业生。参与航空发动机·大型客机·天宫·北斗·探月·探火等国家重大工程，国产大型客机 C919 首飞有学校团队参与"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 8 个问题", "body": [
            _p("**Q. 2027 年北京航空航天大学国际学生本科什么时候截止？** A. 2027 年 5 月 30 日。当天前完成网上申请和材料提交，审核未通过的材料也须在当天前补齐。奖学金截止另见各奖学金说明。"),
            _p("**Q. 语言要求是什么？** A. 中文授课 HSK 5 级及以上 180 分以上（2 年以内有效），英文授课 IELTS 6.0 以上或 TOEFL 90 分以上（2 年以内有效）。高中全阶段英语授课者可提交学校英语授课证明替代。"),
            _p("**Q. 年龄有限制吗？** A. 原则上 18~22 岁。2027 年 9 月 1 日基准未满 18 岁者，须提交居住在北京或杭州的成年监护人的《监护人保证书》公证书。"),
            _p("**Q. CSCA 一定要考吗？** A. 是。所有申请者都须提交 CSCA 成绩，各专业考试科目见《北京航空航天大学国际学生本科 CSCA 测试科目要求》。"),
            _p("**Q. 学费和宿舍费是多少？** A. 中文授课 25,000 元/学年（生物与医学工程学院·艺术类 30,000 元），英文授课 30,000 元/学年（中西智能学院 80,000 元），法文授课另告。宿舍北京学院路校区 2 人间 30 元/床/天，杭州国际校园 2 人间 2,000 元/床/学年。保险费 3,200 元为 4 年合计，注册时一次交清。"),
            _p("**Q. 有哪些奖学金？** A. 中国政府奖学金 A 类（国别双边，仅中文授课专业）、北航「优才计划」奖学金、北航外国留学生专项合作奖学金、北京市外国留学生政府奖学金、北航外国留学生奖学金（新生）。除 A 类外均 2027 年 4 月 30 日截止，奖学金材料须在入学申请时一并上传。"),
            _p("**Q. 要准备哪些材料？** A. 护照信息页、高中毕业证书、高中全阶段成绩单、CSCA 成绩单、语言能力证明、《外国人体格检查表》及验血结果、经济担保人保证书、4 年学费总额以上的经济能力证明、出生证明、父母双方国籍证明、无犯罪记录证明、诚信承诺书、监护人公证书（2027-09-01 基准未满 18 岁者）、其他补充材料，共 14 项。"),
            _p("**Q. 有几个专业，在哪里上课？** A. 中文授课 21 个学院 49 个专业，英文授课 11 个学院 17 个专业，法文授课 3 个学院 13 个专业。中文授课专业全部在北京学院路校区，英文·法文授课中部分专业在杭州国际校园。"),
        ]},
    ],
    "secs_en": [
        {"id": "dates", "label": "DATES", "h": "Closes 30 May 2027 · September 2027 entry · four years · 49 Chinese, 17 English, 13 French majors", "body": [
            _p("**Beihang University** admits its 2027 international bachelor's students for September 2027 entry on a **four-year** programme. **Applications close 30 May 2027** — online application and documents by that day, and any documents failing review completed by that day too."),
            _t(["Item", "2027 standard"], [
                ["Entry", "**September 2027**"],
                ["Length", "4 years"],
                ["Application deadline", "**30 May 2027**"],
                ["Majors", "Chinese-taught 49 (21 schools) · English-taught 17 (11 schools) · French-taught 13 (3 schools)"],
                ["Application system", "Beihang online application system for international students"],
                ["Selection", "Document review → comprehensive assessment interview → scholarship review → admission"],
                ["Tuition", "Chinese-taught 25,000 RMB a year (Biological Science and Medical Engineering, arts 30,000) · English-taught 30,000 (Sino-Spanish Intelligence College 80,000) · French-taught announced separately"],
                ["Application fee", "400 RMB — bank transfer, non-refundable"],
                ["Scholarship deadline", "All but Chinese Government Scholarship Type A: **30 April 2027**"],
            ]),
            _n("Dates follow Beihang University notices."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Non-Chinese national · normally 18–22 · senior high school · HSK Level 5 at 180 / IELTS 6.0 · CSCA required", "body": [
            _p("Applicants must be **non-Chinese citizens with a valid foreign passport**, meeting the nationality and eligibility rules of the Nationality Law of the People's Republic of China and the Ministry of Education's Jiaowaihan [2020] No. 12. They must be physically and mentally healthy, of good conduct and friendly to China."),
            _p("The age is **normally 18–22**, with **senior high school graduation or above**. Those under 18 on 1 September 2027 must submit a notarised guardian guarantee from a financially capable adult living in Beijing or Hangzhou."),
            _t(["Item", "2027 standard"], [
                ["Nationality", "Non-Chinese citizen with a valid foreign passport — Nationality Law and Jiaowaihan [2020] No. 12"],
                ["Age", "**Normally 18–22** — under 18 on 1 September 2027 requires a notarised guardian guarantee from an adult living in Beijing or Hangzhou"],
                ["Education", "Senior high school graduation or above"],
                ["Health and conduct", "Physically and mentally healthy, good conduct, friendly to China"],
                ["Chinese-taught", "HSK Level 5 or above at 180 or more (valid two years)"],
                ["English-taught", "Non-native English speakers IELTS 6.0 or above or TOEFL 90 or above (valid two years); English-medium high school certificate accepted instead"],
                ["French-taught", "The applying school's language requirement for that major"],
                ["CSCA", "**Required** — subjects per the university's CSCA subject requirements for international undergraduates"],
            ]),
        ]},
        {"id": "majors", "label": "MAJORS", "h": "Chinese-taught 49 (21 schools) · English-taught 17 (11 schools) · French-taught 13 (3 schools)", "body": [
            _p("The 2027 international bachelor's intake offers **49 Chinese-taught majors in 21 schools, 17 English-taught majors in 11 schools and 13 French-taught majors in 3 schools**. All Chinese-taught majors are studied at the **Xueyuan Road campus in Beijing**; applicants choose the teaching language first and then a major within it."),
            _p("Among English-taught majors, **communication engineering, computer science and technology, artificial intelligence, biomedical engineering, international economics and trade** and the four Sino-Spanish Intelligence College majors are at the **Hangzhou International Campus**; **aircraft design and engineering, low-altitude technology and engineering, mechanical engineering, robotics engineering, safety engineering, aircraft quality and reliability, software engineering and information security** are at Xueyuan Road. The 13 French-taught majors are split between the Hangzhou International Campus and Xueyuan Road."),
            _t(["Teaching language", "2027 majors"], [
                ["Chinese-taught", "49 majors · 21 schools — materials, electronic information, automation, energy and power, aeronautical science, computer, mechanical, biomedical, transportation science, astronautics, instrumentation and optoelectronics, software, integrated circuits, physics, space and earth science, artificial intelligence, economics and management, humanities and social sciences, foreign languages, law, new media art and design. Taught at the Xueyuan Road campus, Beijing"],
                ["English-taught", "17 majors · 11 schools — communication engineering, aircraft design and engineering, low-altitude technology and engineering, computer science and technology, mechanical engineering, robotics engineering, safety engineering, aircraft quality and reliability, artificial intelligence, software engineering, information security, biomedical engineering, the four Sino-Spanish Intelligence College majors, international economics and trade. Hangzhou International Campus: communication engineering, computer science and technology, artificial intelligence, biomedical engineering, international economics and trade, the four Sino-Spanish Intelligence College majors / Xueyuan Road campus: the rest"],
                ["French-taught", "13 majors · 3 schools — Sino-French Future Technology School (materials science and engineering, computer science and technology, microelectronics science and engineering, aerospace engineering, biomedical engineering) · Sino-French Engineer School (mathematics and applied mathematics, information and computing science, applied physics, artificial intelligence) · Sino-French Aviation School (transportation, aircraft airworthiness technology, measurement and control technology and instruments, electronic information engineering). Split between the Hangzhou International Campus and Xueyuan Road"],
            ]),
        ]},
        {"id": "language", "label": "LANGUAGE", "h": "Chinese-taught HSK Level 5 at 180 · English-taught IELTS 6.0 or TOEFL 90 · valid two years", "body": [
            _p("**Chinese-taught** applicants submit **HSK Level 5 or above at 180 or more**, valid within two years. **English-taught** applicants whose first language is not English submit **IELTS 6.0 or above or TOEFL 90 or above**, valid within two years; those who studied the whole of high school in English may submit the school's English-medium instruction certificate for recognition instead. **French-taught** applicants follow the applying school's language requirement for the major."),
            _t(["Teaching language", "2027 language requirement"], [
                ["Chinese-taught", "**HSK Level 5 or above at 180 or more** — valid within two years"],
                ["English-taught", "Non-native English speakers **IELTS 6.0 or above or TOEFL 90 or above** — valid within two years; English-medium high school certificate for recognition instead"],
                ["French-taught", "The applying school's language requirement for that major"],
            ]),
        ]},
        {"id": "csca", "label": "CSCA", "h": "CSCA required of all applicants · subjects per the university's CSCA subject requirements", "body": [
            _p("Every applicant must sit the **CSCA (College Scholastic Competence Test for International Students)** organised by the China Scholarship Council and submit the results. The subjects per major are set out in Beihang's CSCA subject requirements for international undergraduate applicants."),
            _t(["Item", "2027 standard"], [
                ["Required?", "**Required of all applicants**"],
                ["Subjects", "Per Beihang's CSCA subject requirements for international undergraduate applicants"],
                ["Submission", "CSCA results — document 4 of the application"],
            ]),
        ]},
        {"id": "fees", "label": "FEES", "h": "Tuition Chinese 25,000 · English 30,000 RMB a year · 400 RMB fee · insurance 3,200 RMB for four years · dormitory 30 RMB per bed per day", "body": [
            _p("The programme lasts four years. The **application fee is 400 RMB**, by bank transfer, non-refundable. **Chinese-taught** tuition: science and engineering (except the School of Biological Science and Medical Engineering), economics and management, and humanities and law **25,000 RMB a year**; the School of Biological Science and Medical Engineering and the arts **30,000 RMB a year**. **English-taught 30,000 RMB a year**, the Sino-Spanish Intelligence College **80,000 RMB a year**. **French-taught** tuition is announced separately."),
            _p("**Insurance is 3,200 RMB**, the total for four academic years, and every student buys four years of comprehensive medical insurance at registration. Dormitory: Xueyuan Road campus in Beijing, twin **30 RMB per bed per day**; Hangzhou International Campus, twin **2,000 RMB per bed a year**. International student apartments must be reserved in advance, with the method notified after formal admission; the charge follows the room actually occupied, and utilities and heating are extra."),
            _t(["Item", "2027 amount"], [
                ["Tuition — Chinese-taught", "Science and engineering (except Biological Science and Medical Engineering), economics and management, humanities and law 25,000 RMB a year · Biological Science and Medical Engineering and arts 30,000 RMB a year"],
                ["Tuition — English-taught", "30,000 RMB a year (except the Sino-Spanish Intelligence College) · Sino-Spanish Intelligence College 80,000 RMB a year"],
                ["Tuition — French-taught", "Announced separately"],
                ["Application fee", "400 RMB — bank transfer, non-refundable"],
                ["Insurance", "3,200 RMB — four academic years in all; four years of comprehensive medical insurance bought at registration"],
                ["Dormitory — Xueyuan Road campus, Beijing", "Twin, 30 RMB per bed per day"],
                ["Dormitory — Hangzhou International Campus", "Twin, 2,000 RMB per bed a year"],
                ["Reservation and extras", "International student apartments reserved in advance, method notified after formal admission; charge per the room occupied, utilities and heating extra"],
            ]),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "CSC Type A · Beihang Outstanding Talent Plan · Cooperation · Beijing municipal · Beihang new-entrant — all but Type A close 30 April", "body": [
            _p("Scholarships for new international undergraduates fall into **Chinese Government Scholarship Type A** and **scholarships set up directly by Beihang University**. **Type A** is for Chinese-taught majors only, with dates and agency code from the home study-abroad dispatching body."),
            _p("The **Beihang Outstanding Talent Plan** offers a 100% tuition waiver, stipend and on-campus housing; the **Special Cooperation Scholarship**, the **Beijing Municipal Government Scholarship** and the **Beihang International Student Scholarship (new entrants)** waive 100% to 20% of tuition by tier. All four except Type A close on **30 April 2027**, and scholarship documents go into the online application system with the admission documents; without them no scholarship application is counted."),
            _t(["Scholarship", "2027 details"], [
                ["Chinese Government Scholarship Type A (bilateral)", "Chinese-taught majors only. Dates and agency code from the home study-abroad dispatching body; enter Type A in the CSC system with Beihang as first choice. Full or partial award"],
                ["Beihang Outstanding Talent Plan for new international undergraduates", "Final-year high school students with strong results, strong comprehensive entrance assessment results and school recommendation. Relevant skills, awards or patents and provincial or municipal level-three arts or sports skills preferred. Closes 2027-04-30 — 100% tuition waiver, stipend, on-campus housing"],
                ["Beihang Special Cooperation Scholarship for international students", "Final-year high school students recommended by partner institutions in China or abroad. Closes 2027-04-30 — tuition waived 100%, 80%, 50% or 20%"],
                ["Beijing Municipal Government Scholarship for international students", "Beijing campus majors only. Closes 2027-04-30 — full scholarship or 100% tuition and insurance waiver"],
                ["Beihang International Student Scholarship (new entrants)", "Final-year high school students with strong results and strong comprehensive entrance assessment results. Closes 2027-04-30 — tuition waived 100%, 80%, 50% or 20%"],
                ["How to apply", "Except for Type A, upload the scholarship documents into the online application system with the admission documents. Without them no scholarship application is counted"],
            ]),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Sit the CSCA → apply online, 400 RMB fee → document review and interview → admission", "body": [
            _p("The order is to sit the **CSCA** and obtain results, then open an account with a personal email in the **Beihang online application system for international students** and fill in the form. The personal email is the key channel for application and admission notices and **cannot be changed from submission to entry**."),
            _p("After uploading all documents, pay the **400 RMB application fee** by bank transfer as instructed and upload the receipt with the applicant's passport English name and passport number. Once the fee is reviewed, submit formally in the system, then pass document review and a comprehensive assessment interview (scholarship applicants also a scholarship review) for formal admission."),
            _t(["Step", "2027 application process"], [
                ["1", "Sit the CSCA — the college scholastic competence test for international students organised by the China Scholarship Council — and obtain results"],
                ["2", "Register online — open an account with a personal email in the Beihang online application system and fill in the form. The email cannot change from submission to entry"],
                ["3", "Upload documents — scans of the 14 documents, with notarised translations for languages other than Chinese or English"],
                ["4", "Pay the application fee — 400 RMB by bank transfer as instructed and upload the receipt with the passport English name and passport number"],
                ["5", "Submit formally — submit in the system once the fee is reviewed, and follow the application status and email notices"],
                ["6", "Review, interview, admission — document review and comprehensive assessment interview; scholarship applicants also a scholarship review before formal admission"],
            ]),
            _t(["No.", "Documents — 14 items for 2027 international bachelor's"], [
                ["1", "Passport information page — valid beyond 1 March 2028. Visa or residence permit page for those in mainland China. The passport cannot be replaced from submission to entry (if replaced, tell the university and submit the new and old information pages)"],
                ["2", "High school diploma — graduating students submit the school's pre-graduation certificate first, the formal diploma before formal admission. Original checked at entry"],
                ["3", "Full high school transcripts"],
                ["4", "**CSCA results** — the Ministry of Education's college scholastic competence test for international undergraduates"],
                ["5", "**Language proof** — HSK Level 5 at 180, IELTS 6.0, TOEFL 90 and so on, matching the teaching language of the major"],
                ["6", "Foreigner Physical Examination Form with blood test results — regular medical institution, item by item, in Chinese or English, signed and stamped, valid six months from the test date"],
                ["7", "Financial sponsor's letter of guarantee — university form"],
                ["8", "**Sponsor's proof of funds** — bank deposit certificate of four years' tuition or more"],
                ["9", "Applicant's birth certificate"],
                ["10", "Nationality proof of both parents at the applicant's birth — passports, ID cards, foreign permanent residence proof and so on"],
                ["11", "Police record — valid six months from issue, from the public security authority where the applicant lives. Those who stayed in China 180 days or more obtain one from the exit-entry department where they live; those under 180 days submit the previous country's record and an explanation of their stay"],
                ["12", "Integrity undertaking — university form. False documents cancel the application"],
                ["13", "Notarised guardian guarantee — for those under 18 on 1 September 2027. Guardian a financially capable adult living in the campus city (Beijing or Hangzhou)"],
                ["14", "Other supporting materials — awards, self-introduction, portfolio and so on. Arts applicants submit an art portfolio"],
            ]),
            _n("Documents in Chinese or English; other languages need a notarised translation. All documents are uploaded as scans in the online system only; no paper documents. False documents cancel the application."),
        ]},
        {"id": "campuses", "label": "CAMPUSES", "h": "Xueyuan Road campus · Shahe campus · Hangzhou International Campus · Xiong'an campus (under construction)", "body": [
            _p("The **Xueyuan Road campus** is at 37 Xueyuan Road, Haidian District, Beijing. Xitucheng station on metro line 10 is outside the south-east gate, and Zhichunlu station on lines 10 and 13 is outside the south gate."),
            _p("The **Shahe campus** is at 9 Nansan Street, Shahe Higher Education Park, Changping District, Beijing. Per the international student life guide, the nearest metro stations are Shahe and Shahe Gaoyuan on the Changping line, about 1.2 km away; bus Chang 66 or the university shuttle from the east gate stop takes about five minutes to Shahe station."),
            _p("The **Hangzhou International Campus** is in Hangzhou, Zhejiang Province. All Chinese-taught majors are at Xueyuan Road; among English- and French-taught programmes, those studied at Hangzhou are marked beside the major when applying."),
            _t(["Campus", "Address and transport"], [
                ["Xueyuan Road campus", "37 Xueyuan Road, Haidian District, Beijing — Xitucheng station (line 10) outside the south-east gate; Zhichunlu station (lines 10 and 13) outside the south gate"],
                ["Shahe campus", "9 Nansan Street, Shahe Higher Education Park, Changping District, Beijing — Shahe and Shahe Gaoyuan stations (Changping line) about 1.2 km; bus Chang 66 or the shuttle about five minutes"],
                ["Hangzhou International Campus", "Hangzhou, Zhejiang Province — some English- and French-taught majors"],
                ["Xiong'an campus", "Under construction"],
            ]),
        ]},
        {"id": "about", "label": "ABOUT", "h": "Beijing Aviation College 1952 · under the Ministry of Industry and Information Technology · 985 · 211 · Double First-Class · 8 disciplines · 45,639 students", "body": [
            _p("**Beihang University** was founded in 1952, in the national readjustment of university departments, by merging the aviation department of Beijing Institute of Technology, the School of Aeronautical Engineering of Tsinghua University and the aviation department of Sichuan University into **Beijing Aviation College**, taking its present name in 1988. It was **New China's first higher institution of aeronautics and astronautics**. It is now directly under the **Ministry of Industry and Information Technology**, one of the first 16 national key universities, joined the 211 Project in 1995 and the 985 Project in 2001, and became a national Double First-Class university in 2017."),
            _p("It covers 10 fields of study, with 38 first-level disciplines, 36 doctoral authorisation points, 32 post-doctoral stations, **8 national Double First-Class construction disciplines** and 4 first-class discipline cultivation actions. **Aerospace engineering has ranked world No. 1 for nine consecutive years** in the Shanghai Ranking global subject ranking; five disciplines including instrument science and transportation engineering entered the world top 10 in 2026, and **engineering is in ESI's global top 0.01%**."),
            _p("It runs 81 bachelor's programmes, with 48 national first-class undergraduate programme construction points and 97 national first-class undergraduate courses. It has 17,611 bachelor's students, 16,446 master's students and 11,582 doctoral students (45,639 in all); 6,304 staff, 3,082 full-time teachers, 30 academicians of the two academies in service and 719 national-level talents. It has produced more than 100 academicians and over 290,000 graduates, taken part in national projects such as aero engines, large passenger aircraft, Tiangong, BeiDou, lunar and Mars exploration, and joined the maiden flight of the C919."),
            _t(["Item", "Beihang University"], [
                ["History", "In the 1952 national readjustment of university departments, the aviation department of Beijing Institute of Technology, the School of Aeronautical Engineering of Tsinghua University and the aviation department of Sichuan University merged into Beijing Aviation College; present name 1988. New China's first higher institution of aeronautics and astronautics"],
                ["Status", "Directly under the Ministry of Industry and Information Technology · one of the first 16 national key universities · 211 Project 1995 · 985 Project 2001 · national Double First-Class 2017"],
                ["Campuses", "Xueyuan Road campus, Beijing (37 Xueyuan Road, Haidian District) · Shahe campus, Beijing (9 Nansan Street, Shahe Higher Education Park, Changping District) · Hangzhou International Campus · Xiong'an campus (under construction). Beijing and Hangzhou campuses cover more than 4,000 mu in all"],
                ["Disciplines", "10 fields · 38 first-level disciplines · 36 doctoral authorisation points · 32 post-doctoral stations · 8 national Double First-Class disciplines · 4 first-class discipline cultivation actions. Aerospace engineering world No. 1 for nine consecutive years in Shanghai Ranking, five disciplines including instrument science and transportation engineering in the world top 10 in 2026, engineering in ESI's global top 0.01%"],
                ["Undergraduate and graduate", "81 bachelor's programmes, 48 national first-class undergraduate programme construction points, 97 national first-class undergraduate courses. 11 national teaching masters, 5 national teaching teams"],
                ["Scale", "17,611 bachelor's students · 16,446 master's students · 11,582 doctoral students — 3,082 full-time teachers, 6,304 staff, 30 academicians of the two academies in service, 719 national-level talents"],
                ["Achievements", "More than 100 academicians and over 290,000 graduates. Took part in aero engines, large passenger aircraft, Tiangong, BeiDou, lunar and Mars exploration and other national projects, including the maiden flight of the C919"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The eight questions asked most", "body": [
            _p("**Q. When do Beihang's 2027 international bachelor's applications close?** A. 30 May 2027. Online application and documents by that day, and any documents failing review completed by that day too. Scholarship deadlines follow each scholarship's notice."),
            _p("**Q. What are the language requirements?** A. Chinese-taught: HSK Level 5 or above at 180 or more (valid two years). English-taught: IELTS 6.0 or above or TOEFL 90 or above (valid two years). Those who studied high school in English may submit a school certificate instead."),
            _p("**Q. Is there an age limit?** A. Normally 18–22. Those under 18 on 1 September 2027 must submit a notarised guardian guarantee from an adult living in Beijing or Hangzhou."),
            _p("**Q. Is the CSCA compulsory?** A. Yes. Every applicant submits CSCA results; the subjects per major are in Beihang's CSCA subject requirements for international undergraduates."),
            _p("**Q. How much are tuition and the dormitory?** A. Chinese-taught 25,000 RMB a year (Biological Science and Medical Engineering and arts 30,000), English-taught 30,000 RMB a year (Sino-Spanish Intelligence College 80,000), French-taught announced separately. Dormitory: Xueyuan Road campus twin 30 RMB per bed per day, Hangzhou International Campus twin 2,000 RMB per bed a year. Insurance is 3,200 RMB for four years, paid at registration."),
            _p("**Q. What scholarships are there?** A. Chinese Government Scholarship Type A (bilateral, Chinese-taught majors only), the Beihang Outstanding Talent Plan, the Beihang Special Cooperation Scholarship, the Beijing Municipal Government Scholarship and the Beihang International Student Scholarship (new entrants). All but Type A close on 30 April 2027, with the scholarship documents uploaded together with the admission application."),
            _p("**Q. What documents do I prepare?** A. Passport information page, high school diploma, full high school transcripts, CSCA results, language proof, Foreigner Physical Examination Form with blood test results, financial sponsor's letter of guarantee, proof of funds of four years' tuition or more, birth certificate, both parents' nationality proof, police record, integrity undertaking, notarised guardian guarantee (under 18 on 1 September 2027) and other supporting materials — 14 items."),
            _p("**Q. How many majors are there, and where do students study?** A. 49 Chinese-taught majors in 21 schools, 17 English-taught majors in 11 schools and 13 French-taught majors in 3 schools. All Chinese-taught majors are at the Xueyuan Road campus in Beijing; some English- and French-taught majors are at the Hangzhou International Campus."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/310", "label_zh": "다음 카페 요강 글 (V6Iw/310)", "label_en": "Cafe post (V6Iw/310)", "kind": "cafe"},
    ],
}


PAGES = [BUAA_UNDERG]
