# -*- coding: utf-8 -*-
"""요강 상세 페이지 콘텐츠 — 2026-12-30 09:00 동기화분 (석·박사 1편)

- 中国人民大学 丝绸之路学院 2027 「当代中国研究」硕士 — 카페 V6Iw/253 (12-30 08:4x 공개 발행)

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


RUCCCS = {
    "slug": "ruc-ccs-2027",
    "cat": "grad",
    "order": 242,
    "ko_url": "https://cafe.daum.net/nihaoabroad/V6Iw/253",
    "checked": "2026. 12. 30",
    "title_zh": "中国人民大学 丝绸之路学院 2027 年「当代中国研究」硕士 — 4 月 30 日截止，全英文 2 年，学费 8 万元/年",
    "title_en": "Renmin University of China 2027 Master's in Contemporary China Studies (Silk Road School) — closes 30 April, two years taught in English, tuition 80,000 RMB a year",
    "crumb_zh": "中国人民大学 当代中国研究硕士（2027）",
    "crumb_en": "Renmin University — Contemporary China Studies (2027)",
    "eyebrow_zh": "北京中关村 · 中国人民大学 · 1937 年陕北公学起源 · 1950 年 10 月 3 日开学，新中国创办的第一所新型正规大学 · 教育部直属 · 「985」「211」「双一流」 · 以人文社会科学为主的综合性大学 · 第四轮学科评估 9 个 A+ · 「双一流」建设学科 14 个 · 中关村校区 + 2025 年 8 月通州校区启用 / 丝绸之路学院 · 2025 年 5 月并入全球领导力学院框架 · 2027 年招生 · 全日制 2 年 · 全英文授课 · 北京中关村校区 / 2027-04-30 截止 · 2027 年 9 月入学 / 学士学位以上 · IELTS 6.0 以上 · TOEFL 90 以上 · Cambridge C1 180 以上 / 学费 80,000 元/年（2 年共 160,000 元）· 申请费 800 元不退 / 4 个方向：中国政治 · 中国经济 · 中国法律 · 中国文化",
    "eyebrow_en": "ZHONGGUANCUN, BEIJING · RENMIN UNIVERSITY OF CHINA · ROOTS IN SHAANBEI PUBLIC SCHOOL IN 1937 · OPENED 3 OCTOBER 1950 AS NEW CHINA'S FIRST NEW-TYPE REGULAR UNIVERSITY · DIRECTLY UNDER THE MINISTRY OF EDUCATION · 985 · 211 · DOUBLE FIRST-CLASS · COMPREHENSIVE UNIVERSITY FOCUSED ON HUMANITIES AND SOCIAL SCIENCES · 9 A+ DISCIPLINES IN THE FOURTH MINISTRY EVALUATION · 14 DOUBLE FIRST-CLASS DISCIPLINES · ZHONGGUANCUN CAMPUS + TONGZHOU CAMPUS OPENED IN AUGUST 2025 / SILK ROAD SCHOOL · BROUGHT UNDER THE GLOBAL LEADERSHIP ACADEMY FRAMEWORK IN MAY 2025 · 2027 ENTRY · FULL-TIME 2 YEARS · TAUGHT ENTIRELY IN ENGLISH · ZHONGGUANCUN CAMPUS, BEIJING / CLOSES 30 APRIL 2027 · ENTRY SEPTEMBER 2027 / BACHELOR'S DEGREE OR ABOVE · IELTS 6.0 OR ABOVE · TOEFL 90 OR ABOVE · CAMBRIDGE C1 180 OR ABOVE / TUITION 80,000 RMB A YEAR (160,000 RMB FOR TWO YEARS) · APPLICATION FEE 800 RMB, NON-REFUNDABLE / FOUR DIRECTIONS: CHINESE POLITICS · CHINESE ECONOMY · CHINESE LAW · CHINESE CULTURE",
    "h1_zh": "中国人民大学 2027 年「当代中国研究」硕士国际学生招生简章",
    "h1_en": "Renmin University of China: 2027 Master's in Contemporary China Studies for International Students",
    "sub_zh": "北京中关村 · 丝绸之路学院 · 全日制 2 年 · 全英文授课 · 2027 年 4 月 30 日截止 · 2027 年 9 月入学 · 学士学位以上 · IELTS 6.0 · TOEFL 90 · Cambridge C1 180 · 学费 80,000 元/年 · 申请费 800 元",
    "sub_en": "Zhongguancun, Beijing · Silk Road School · full-time 2 years · taught entirely in English · closes 30 April 2027 · entry September 2027 · bachelor's degree or above · IELTS 6.0 · TOEFL 90 · Cambridge C1 180 · tuition 80,000 RMB a year · application fee 800 RMB",
    "desc_zh": "中国人民大学丝绸之路学院 2027 年「当代中国研究」硕士招生：全日制 2 年、全英文授课，北京中关村校区。2027 年 4 月 30 日截止，2027 年 9 月入学。学士学位以上，IELTS 6.0 或 TOEFL 90 或 Cambridge C1 180。学费 80,000 元/年（2 年共 160,000 元），申请费 800 元不退。",
    "desc_en": "Renmin University of China's Silk Road School offers a 2027 Master's in Contemporary China Studies: full-time two years, taught entirely in English, at the Zhongguancun campus in Beijing. Closes 30 April 2027, entry September 2027. Bachelor's degree or above; IELTS 6.0, TOEFL 90 or Cambridge C1 180. Tuition 80,000 RMB a year (160,000 RMB for two years); application fee 800 RMB, non-refundable.",
    "lead_zh": "**中国人民大学（Renmin University of China, RUC）丝绸之路学院 2027 年「当代中国研究」（Contemporary China Studies）硕士**——中国人民大学位于**北京中关村**，是**教育部直属**的「985」「211」「双一流」大学，也是以人文社会科学为主的综合性大学。项目为**全日制 2 年**、**全部课程以英语授课**，围绕**中国政治、中国经济、中国法律、中国文化**4 个方向，把中国的政治、经济、法律与文化放在一起研究。**申请截止 2027 年 4 月 30 日**，**2027 年 9 月**入学，在**北京中关村校区**就读。申请须有**学士学位以上**，英语须达到 **IELTS 6.0 以上、TOEFL 90 以上、Cambridge C1 180 以上**之一。**学费 80,000 元/年（2 年共 160,000 元）**，申请费 800 元不退。",
    "lead_en": "**Renmin University of China (RUC) Silk Road School 2027 Master's in Contemporary China Studies** — Renmin University is in **Zhongguancun, Beijing**, is a **Ministry of Education**-affiliated **985 · 211 · Double First-Class** university and a comprehensive university focused on the humanities and social sciences. The programme is **full-time for 2 years** and **taught entirely in English**, studying China through four directions — **Chinese politics, the Chinese economy, Chinese law and Chinese culture**. **Applications close 30 April 2027** and **entry is in September 2027** at the **Zhongguancun campus in Beijing**. Applicants need a **bachelor's degree or above** and **IELTS 6.0 or above, TOEFL 90 or above, or Cambridge C1 180 or above**. **Tuition is 80,000 RMB a year (160,000 RMB for two years)** and the application fee is 800 RMB, non-refundable.",
    "tags_zh": [
        "2027 年招生 · 全日制 2 年 · 全英文授课 · 丝绸之路学院 · 北京中关村校区 · 2027-04-30 截止 · 2027 年 9 月入学",
        "学士学位以上（应届生 2027-08-31 前取得毕业证）· IELTS 6.0 以上 · TOEFL 90 以上 · Cambridge C1 180 以上 · 英语授课学位可凭学校证明原件代替 · 英语母语者免交",
        "原中国内地·香港·澳门·台湾居民后取得外国国籍者：须持有有效外国护照或国籍证明 4 年以上",
        "学费 80,000 元/年（2 年共 160,000 元）· 申请费 800 元不退 · 每学年开学注册时缴纳 · 经济证明：本人或担保人银行存款 3 万元以上",
        "4 个方向：中国政治 · 中国经济 · 中国法律 · 中国文化 · 核心课程：中国发展概况·当代中国政治·中国经济研究·中国研究专题·「一带一路」专题·当代中国外交·社会科学研究方法·当代中国社会·基础汉语",
        "申请材料 12 项：最高学位证明及认证·成绩单·护照（2028-03-31 后有效）·推荐信 2 封·英文个人陈述与学习计划·《外国人体格检查记录》6 个月·英语成绩·经济能力证明·担保书·无犯罪记录证明·国籍证明材料·辅助材料",
    ],
    "tags_en": [
        "2027 entry · full-time 2 years · taught entirely in English · Silk Road School · Zhongguancun campus, Beijing · closes 30 April 2027 · entry September 2027",
        "Bachelor's degree or above (final-year students: degree by 31 August 2027) · IELTS 6.0 or above · TOEFL 90 or above · Cambridge C1 180 or above · an English-taught degree may be replaced by the university's certificate of English-medium instruction · native English speakers exempt",
        "Former residents of mainland China, Hong Kong, Macao or Taiwan who have acquired foreign nationality: valid foreign passport or nationality certificate held for 4 years or more",
        "Tuition 80,000 RMB a year (160,000 RMB for two years) · application fee 800 RMB, non-refundable · paid at registration at the start of each academic year · financial proof: the applicant's or guarantor's bank deposit of 30,000 RMB or more",
        "Four directions: Chinese politics · Chinese economy · Chinese law · Chinese culture · core courses: Introduction to China's Development · Contemporary Chinese Politics · Research on the Chinese Economy · Special Topics in China Studies · Belt and Road Special Topics · Contemporary Chinese Diplomacy · Social Science Research Methods · Contemporary Chinese Society · Basic Chinese",
        "12 documents: highest degree certificate and verification · transcript · passport (valid beyond 31 March 2028) · two recommendation letters · personal statement and study plan in English · Foreigner Physical Examination Record (6 months) · English score · proof of financial capacity · statement of guarantee · non-criminal record certificate · nationality documents · supporting documents",
    ],
    "facts_zh": [
        ["学校", "**中国人民大学（Renmin University of China, RUC）** · 北京中关村 · 1937 年陕北公学起步 — 1950 年 10 月 3 日开学，新中国创办的第一所新型正规大学 · **教育部直属** · 「985」「211」「双一流」 · 以人文社会科学为主的综合性大学 · 第四轮教育部学科评估 9 个 A+（理论经济学·应用经济学·法学·社会学·马克思主义理论·新闻传播学·统计学·工商管理·公共管理）· 「双一流」建设学科 14 个（哲学·理论经济学·应用经济学·法学·政治学·社会学·马克思主义理论·新闻传播学·中国史·统计学·工商管理·农林经济管理·公共管理·图书情报与档案管理）· 中关村校区 + 2025 年 8 月通州校区启用"],
        ["学院", "**丝绸之路学院（Silk Road School）** · 2025 年 5 月并入全球领导力学院框架 · 与连续多年入选「全球智库 150」的重阳金融研究院联动 · 67 个国家参与的合作网络 · 通州全球发展论坛（40 余国 1,000 余名嘉宾参加的高层对话平台）· 明德战略对话 · 大使讲坛"],
        ["项目", "**2027 年「当代中国研究」（Contemporary China Studies）硕士** · 全日制 2 年 · 全英文授课 · 北京中关村校区 · 2027 年 9 月入学 · 毕业授予中国人民大学硕士学位"],
        ["申请时间", "**2027-04-30 截止** · 中国人民大学国际学生申请系统（创建账号 → 填写申请信息 → 上传申请材料 → 缴纳申请费）· 申请费 800 元（不退）"],
        ["申请资格", "持外国普通护照的非中国国籍者 · 原中国内地·香港·澳门·台湾居民后取得外国国籍者，须持有有效外国护照或国籍证明 **4 年以上** · 身心健康，对华友好，无犯罪记录 · **学士学位以上**；应届生须在 2027-08-31 前取得毕业证 · 英语 **IELTS 6.0 以上 · TOEFL 90 以上 · Cambridge C1 180 以上** 之一（英语授课学位者提交学校签发的英语授课证明原件可代替；英语为母语者免交）· 经济能力：本人银行存款 3 万元以上，或本人·担保人的在职证明·存款证明"],
        ["方向与课程", "**4 个方向** — 中国政治 · 中国经济 · 中国法律 · 中国文化 · 核心课程：中国发展概况·当代中国政治·中国经济研究·中国研究专题 · 另设「一带一路」专题·当代中国外交·社会科学研究方法·当代中国社会·基础汉语 · 与通州全球发展论坛·明德战略对话·大使讲坛等高层对话平台联动"],
        ["申请材料", "12 项 — ①最高学位证明（毕业者：教育部留学服务中心 CSCSE 认证或海牙认证；应届生：预毕业证明，2027-08-31 前毕业）②最高学位课程全程成绩单原件或公证本（非百分制附评分标准说明）③护照封面·信息页·签证页复印件（护照 2028-03-31 后有效）④推荐信 2 封（教授或副教授，推荐人单位信纸，含姓名·职称·单位·联系方式并签名）⑤英文个人陈述与学习计划（学业·工作经历、研究成果、研究计划、毕业后去向）⑥《外国人体格检查记录》原件（6 个月有效；缺照片·医院公章·医师签名则无效）⑦英语能力证明 ⑧经济能力证明（银行存款 3 万元以上，或本人·担保人在职证明·存款证明）⑨担保书（亲属或经济担保人签名）⑩无犯罪记录证明（原件或公证本）⑪国籍证明材料（按教育部教外函〔2020〕12 号）⑫其他辅助材料（公开发表论文·获奖·研究成果等，可选）"],
        ["费用", "**学费 80,000 元/年（2 年共 160,000 元）** · 每学年开学注册时缴纳 · **申请费 800 元（不退）** · 经济担保：本人或担保人银行存款 3 万元以上"],
        ["奖学金", "入学后可申请国家、地方政府、学校和学院提供的多种奖学金 · 丝绸之路学院 2025 年 5 月并入全球领导力学院框架，奖学金信息一并介绍"],
        ["毕业去向", "国际组织·政府部门·企业·研究机构工作，或继续攻读研究生"],
    ],
    "facts_en": [
        ["University", "**Renmin University of China (RUC)** · Zhongguancun, Beijing · roots in Shaanbei Public School in 1937 — opened on 3 October 1950 as New China's first new-type regular university · **directly under the Ministry of Education** · **985 · 211 · Double First-Class** · comprehensive university focused on the humanities and social sciences · 9 A+ disciplines in the Fourth Ministry of Education discipline evaluation (Theoretical Economics · Applied Economics · Law · Sociology · Marxist Theory · Journalism and Communication · Statistics · Business Administration · Public Administration) · 14 Double First-Class disciplines (Philosophy · Theoretical Economics · Applied Economics · Law · Political Science · Sociology · Marxist Theory · Journalism and Communication · Chinese History · Statistics · Business Administration · Agricultural and Forestry Economic Management · Public Administration · Library, Information and Archives Management) · Zhongguancun campus + Tongzhou campus opened in August 2025"],
        ["School", "**Silk Road School** · brought under the Global Leadership Academy framework in May 2025 · linked with the Chongyang Institute for Financial Studies, named among the Global Think Tanks 150 for several years · a cooperation network of 67 countries · Tongzhou Global Development Forum (a high-level dialogue platform with over 1,000 guests from more than 40 countries) · Mingde Strategic Dialogue · Ambassadors' Forum"],
        ["Programme", "**2027 Master's in Contemporary China Studies** · full-time 2 years · taught entirely in English · Zhongguancun campus, Beijing · entry September 2027 · awards a Renmin University of China master's degree"],
        ["Timeline", "**Closes 30 April 2027** · Renmin University of China international student application system (create an account → fill in the application → upload documents → pay the application fee) · application fee 800 RMB, non-refundable"],
        ["Eligibility", "Non-Chinese national with an ordinary foreign passport · former residents of mainland China, Hong Kong, Macao or Taiwan who have acquired foreign nationality must have held a valid foreign passport or nationality certificate for **4 years or more** · physically and mentally healthy, friendly to China and without a criminal record · **bachelor's degree or above**; final-year students must obtain their graduation certificate by 31 August 2027 · English: one of **IELTS 6.0 or above · TOEFL 90 or above · Cambridge C1 180 or above** (an English-taught degree may be replaced by the university's original certificate of English-medium instruction; native English speakers are exempt) · financial capacity: the applicant's own bank deposit of 30,000 RMB or more, or the applicant's or guarantor's employment and bank deposit certificate"],
        ["Directions and courses", "**Four directions** — Chinese politics · Chinese economy · Chinese law · Chinese culture · core courses: Introduction to China's Development · Contemporary Chinese Politics · Research on the Chinese Economy · Special Topics in China Studies · plus Belt and Road Special Topics · Contemporary Chinese Diplomacy · Social Science Research Methods · Contemporary Chinese Society · Basic Chinese · linked with high-level dialogue platforms such as the Tongzhou Global Development Forum, the Mingde Strategic Dialogue and the Ambassadors' Forum"],
        ["Documents", "12 items — 1) highest degree certificate (graduates: CSCSE verification or Apostille; final-year students: provisional graduation certificate showing graduation by 31 August 2027) 2) complete transcript of the highest degree programme, original or notarised copy (with a grading explanation if not out of 100) 3) copies of the passport cover, information page and visa pages (passport valid beyond 31 March 2028) 4) two recommendation letters (professor or associate professor, on the referee's institutional letterhead, with name, title, institution and contact details, signed) 5) personal statement and study plan in English (study and work history, research results, research plan, plans after graduation) 6) original Foreigner Physical Examination Record (valid 6 months; void without a photograph, hospital stamp or doctor's signature) 7) proof of English ability 8) proof of financial capacity (bank deposit of 30,000 RMB or more, or the applicant's or guarantor's employment and deposit certificate) 9) statement of guarantee (signed by a relative or financial guarantor) 10) non-criminal record certificate (original or notarised copy) 11) nationality documents (under Ministry of Education document Jiaowaihan [2020] No. 12) 12) other supporting documents (published papers, awards, research results; optional)"],
        ["Costs", "**Tuition 80,000 RMB a year (160,000 RMB for two years)** · paid at registration at the start of each academic year · **application fee 800 RMB, non-refundable** · financial guarantee: the applicant's or guarantor's bank deposit of 30,000 RMB or more"],
        ["Scholarship", "After enrolment, students may apply for various scholarships provided by the state, local governments, the university and the school · the Silk Road School was brought under the Global Leadership Academy framework in May 2025, which presents scholarship information together"],
        ["After graduation", "Work in international organisations, government departments, companies or research institutions, or continue to postgraduate study"],
    ],
    "secs_zh": [
        {"id": "programs", "label": "PROGRAMME", "h": "2027 年招生 · 全日制 2 年 · 全英文授课 · 4 月 30 日截止", "body": [
            _p("中国人民大学**丝绸之路学院** 2027 学年招收**「当代中国研究」（Contemporary China Studies）硕士**国际学生。项目为**全日制 2 年**，**全部课程以英语授课**，在北京**中关村校区**就读，毕业授予**中国人民大学硕士学位**。"),
            _p("课程围绕**中国政治、中国经济、中国法律、中国文化**4 个方向，把中国的发展过程与全球治理一起学习。适合想用英语研究中国、准备中国相关方向深造的本科毕业生。"),
            _p("**申请截止 2027 年 4 月 30 日**，**2027 年 9 月**入学。申请人在**中国人民大学国际学生申请系统**创建账号、填写申请信息、上传申请材料并缴纳申请费。"),
            _t(["项目", "2027 学年标准"], [
                ["招生项目", "硕士 — 「当代中国研究」专业，全日制 2 年"],
                ["运营", "中国人民大学丝绸之路学院 — 2025 年 5 月并入全球领导力学院框架"],
                ["授课语言", "英语（全科目）"],
                ["校区", "北京中关村校区"],
                ["申请截止", "2027 年 4 月 30 日"],
                ["入学", "2027 年 9 月"],
                ["学费", "80,000 元 / 年"],
                ["申请费", "800 元 — 不退"],
                ["英语要求", "IELTS 6.0 · TOEFL 90 · Cambridge C1 180"],
            ]),
            _n("以上日期以中国人民大学 2027 年「当代中国研究」硕士招生简章为准。"),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "中国政治 · 中国经济 · 中国法律 · 中国文化 4 个方向", "body": [
            _p("课程按**中国政治、中国经济、中国法律、中国文化**4 个方向设置。**核心课程**包括**中国发展概况、当代中国政治、中国经济研究、中国研究专题**。"),
            _p("还学习**「一带一路」专题、当代中国外交、社会科学研究方法、当代中国社会、基础汉语**。课程把理论与现场经验放在一起，帮助学生理解中国的发展与世界秩序。"),
            _p("项目依托中国人民大学人文社会科学的优势办学。与**连续多年入选「全球智库 150」的重阳金融研究院**联动，把**通州全球发展论坛、明德战略对话、大使讲坛**等高层对话平台与课堂结合起来。"),
            _t(["项目", "内容"], [
                ["教育方向", "中国政治 · 中国经济 · 中国法律 · 中国文化 — 4 个方向"],
                ["核心课程", "中国发展概况 · 当代中国政治 · 中国经济研究 · 中国研究专题 · 「一带一路」专题 · 当代中国外交 · 社会科学研究方法 · 当代中国社会 · 基础汉语"],
                ["课堂之外", "通州全球发展论坛 · 明德战略对话 · 大使讲坛 — 高层对话平台与课程联动"],
                ["授课语言", "英语"],
                ["学制", "全日制 2 年"],
                ["学位", "中国人民大学硕士学位"],
            ]),
            _n("课程与方向以中国人民大学 2027 年招生简章为准。"),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "学士学位以上 · IELTS 6.0 / TOEFL 90 / Cambridge C1 180", "body": [
            _p("申请人须为**持有外国普通护照的非中国国籍者**。原中国内地、香港、澳门、台湾居民后来取得外国国籍者，须持有有效的**外国护照或国籍证明 4 年以上**。"),
            _p("须有**学士学位以上**，应届毕业生须在 **2027 年 8 月 31 日**前取得毕业证。申请人须身心健康、对华友好、无犯罪记录。"),
            _p("英语能力须达到 **IELTS 6.0 以上、TOEFL 90 以上、Cambridge C1 180 以上**之一。以英语获得学位者，可提交学校签发的**英语授课证明原件**代替；英语为母语者免交。"),
            _p("还须证明经济能力：**本人银行存款 3 万元以上**，或本人·担保人的**在职证明·存款证明**之一。"),
            _t(["项目", "标准"], [
                ["国籍", "持外国普通护照的非中国国籍者；原中国内地·香港·澳门·台湾居民须持有外国护照·国籍证明 4 年以上"],
                ["学历", "学士学位以上；应届生须在 2027-08-31 前取得毕业证"],
                ["健康·品行", "身心健康，对华友好，无犯罪记录"],
                ["英语", "IELTS 6.0 以上 · TOEFL 90 以上 · Cambridge C1 180 以上（英语授课学位者凭学校证明原件代替；英语母语者免交）"],
                ["经济", "本人或担保人银行存款 3 万元以上，或相应的经济能力证明"],
            ]),
            _n("英语授课证明须为学校签发的原件。"),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "推荐信 2 封 · 英文个人陈述与学习计划 · 12 项材料", "body": [
            _p("最高学位证明：已毕业者须提交中国教育部留学服务中心（CSCSE）的认证或**海牙认证**；应届生可先交写明 **2027 年 8 月 31 日**前毕业的**预毕业证明**。"),
            _p("成绩单为最高学位课程的全课程成绩单原件或公证本。非百分制成绩单须附评分标准说明。护照须提交封面、信息页、签证页复印件，且**有效期至 2028 年 3 月 31 日之后**。"),
            _p("推荐信 **2 封**，由**教授或副教授**在推荐人所属单位信纸上撰写，写明推荐人姓名、职称、单位、联系方式并签名。"),
            _p("**个人陈述与学习计划**须用**英文**撰写，内容包含学业与工作经历、研究成果、研究计划、毕业后去向。"),
            _p("《**外国人体格检查记录**》提交原件，**6 个月内有效**；缺照片、缺医院公章或缺医师签名则无效。**无犯罪记录证明**提交原件或公证本。"),
            _p("所有材料须为**中文或英文**原件，其他语言的材料须附经**公证**的中文或英文译文。材料一经提交**不予退还**。"),
            _t(["序号", "提交材料"], [
                ["1", "最高学位证明 — 毕业者：教育部留学服务中心（CSCSE）认证或海牙认证；应届生：预毕业证明（2027 年 8 月 31 日前毕业）"],
                ["2", "成绩单 — 最高学位课程全程成绩单原件或公证本；非百分制成绩单附评分标准说明"],
                ["3", "护照封面·信息页·签证页复印件 — 护照有效期至 2028 年 3 月 31 日之后"],
                ["4", "推荐信 2 封 — 教授或副教授在单位信纸上撰写并签名，含推荐人姓名·职称·单位·联系方式"],
                ["5", "个人陈述与学习计划 — 英文撰写；学业·工作经历、研究成果、研究计划、毕业后去向"],
                ["6", "《外国人体格检查记录》原件 — 6 个月有效；缺照片·医院公章·医师签名则无效"],
                ["7", "英语能力证明 — IELTS 6.0 以上、TOEFL 90 以上、Cambridge C1 180 以上，或英语授课学位证明"],
                ["8", "经济能力证明 — 银行存款 3 万元以上，或申请人·担保人的在职证明·存款证明"],
                ["9", "担保书 — 亲属或经济担保人签名"],
                ["10", "无犯罪记录证明 — 原件或公证本"],
                ["11", "国籍证明材料 — 按教育部教外函〔2020〕12 号规定，符合情形者提交"],
                ["12", "其他辅助材料 — 公开发表论文、获奖、研究成果等（可选）"],
            ]),
            _n("材料一经提交不予退还。"),
        ]},
        {"id": "apply", "label": "APPLY", "h": "国际学生申请系统在线申请 → 申请费 800 元 → 2027 年 9 月入学", "body": [
            _p("申请在**中国人民大学国际学生申请系统**提交：创建账号，填写申请信息，上传申请材料，并缴纳**申请费 800 元**。"),
            _p("**申请截止 2027 年 4 月 30 日**，入学时间为 **2027 年 9 月**，校区为**北京中关村校区**。"),
            _t(["步骤", "内容"], [
                ["① 创建账号", "中国人民大学国际学生申请系统 — 创建账号"],
                ["② 填写信息", "填写申请信息"],
                ["③ 上传材料", "上传申请材料（12 项）并缴纳申请费 800 元（不退）"],
                ["④ 截止", "2027 年 4 月 30 日"],
                ["⑤ 入学", "2027 年 9 月 — 北京中关村校区"],
            ]),
            _n("申请与录取安排以中国人民大学丝绸之路学院通知为准。"),
        ]},
        {"id": "fees", "label": "COST", "h": "学费 80,000 元/年（2 年共 160,000 元）· 申请费 800 元", "body": [
            _p("学费为**每年 80,000 元**，2 年课程学费共 **160,000 元**。学费在每学年开始注册时缴纳。"),
            _p("**申请费 800 元**，一次缴纳后**不予退还**。经济担保以本人或担保人的**银行存款 3 万元以上**证明。"),
            _t(["项目", "金额"], [
                ["学费", "80,000 元 / 年 — 2 年共 160,000 元"],
                ["缴纳", "每学年开学注册时缴纳"],
                ["申请费", "800 元 — 不退"],
                ["经济证明", "银行存款 3 万元以上或担保人在职·存款证明"],
                ["学制", "全日制 2 年 · 英语授课"],
            ]),
            _n("费用以中国人民大学 2027 年「当代中国研究」硕士招生简章为准。"),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "国家·地方政府·学校·学院提供的多种奖学金", "body": [
            _p("入学后可申请**国家、地方政府、学校和学院**提供的多种奖学金。丝绸之路学院于 2025 年 5 月并入全球领导力学院框架，**奖学金信息一并介绍**。"),
            _n("奖学金项目与金额以学校公布为准。"),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "1937 年陕北公学起源 · 教育部直属 · 985·211·双一流 · 北京中关村", "body": [
            _p("中国人民大学从 **1937 年**抗日战争时期在陕西成立的**陕北公学**起步。**1950 年 10 月 3 日**中国人民大学正式开学，是**新中国创办的第一所新型正规大学**。"),
            _p("学校是**教育部直属**的「**985**」「**211**」「**双一流**」大学，以人文社会科学为主的综合性大学。第四轮教育部学科评估中，理论经济学、应用经济学、法学、社会学、马克思主义理论、新闻传播学、统计学、工商管理、公共管理 9 个学科获评 **A+**；哲学、理论经济学、应用经济学、法学、政治学、社会学、马克思主义理论、新闻传播学、中国史、统计学、工商管理、农林经济管理、公共管理、图书情报与档案管理 14 个学科入选「双一流」建设学科。"),
            _p("除北京中关村校区外，**2025 年 8 月**启用**通州校区**。**丝绸之路学院**拥有 67 个国家参与的合作网络，把通州全球发展论坛（40 余国 1,000 余名嘉宾参加的高层对话平台）、明德战略对话、大使讲坛与教育结合起来。"),
            _t(["项目", "中国人民大学（Renmin University of China）"], [
                ["创办", "1937 年陕北公学起步 — 1950 年 10 月 3 日中国人民大学开学"],
                ["地位", "教育部直属 · 985·211·「双一流」"],
                ["特点", "以人文社会科学为主的综合性大学；第四轮学科评估 9 个 A+"],
                ["「双一流」学科", "哲学·理论经济学·应用经济学·法学·政治学·社会学·马克思主义理论·新闻传播学·中国史·统计学·工商管理·农林经济管理·公共管理·图书情报与档案管理 14 个"],
                ["校区", "北京中关村校区 · 2025 年 8 月通州校区启用"],
                ["丝绸之路学院", "2025 年 5 月并入全球领导力学院框架 — 与重阳金融研究院联动，67 国合作网络"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "最常问的 8 个问题", "body": [
            _p("**Q. 2027 年申请截止是什么时候？** A. 2027 年 4 月 30 日。"),
            _p("**Q. 用什么语言上课？** A. 全部课程以英语授课，学制为全日制 2 年，在北京中关村校区学习。"),
            _p("**Q. 学费和申请费是多少？** A. 学费每年 80,000 元，2 年共 160,000 元。申请费 800 元，一次缴纳后不予退还。"),
            _p("**Q. 需要什么英语成绩？** A. IELTS 6.0 以上、TOEFL 90 以上、Cambridge C1 180 以上。可凭英语授课学位证明代替，英语为母语者免交。"),
            _p("**Q. 要交哪些材料？** A. 最高学位证明与认证、成绩单、护照复印件、推荐信 2 封、英文个人陈述与学习计划、《外国人体格检查记录》、英语成绩、经济能力证明、担保书、无犯罪记录证明、国籍证明材料。"),
            _p("**Q. 推荐信怎么准备？** A. 由教授或副教授在推荐人所属单位信纸上写明姓名、职称、单位、联系方式并签名，共 2 封。"),
            _p("**Q. 应届毕业生可以申请吗？** A. 可以。只要能在 2027 年 8 月 31 日前取得毕业证，即可用预毕业证明申请。"),
            _p("**Q. 能申请奖学金吗？** A. 入学后可申请国家、地方政府、学校和学院提供的多种奖学金。丝绸之路学院于 2025 年 5 月并入全球领导力学院框架，奖学金信息一并介绍。"),
        ]},
    ],
    "secs_en": [
        {"id": "programs", "label": "PROGRAMME", "h": "2027 entry · full-time 2 years · taught in English · closes 30 April", "body": [
            _p("The **Silk Road School** of Renmin University of China admits international students to the **Master's in Contemporary China Studies** for the 2027 academic year. The programme is **full-time for 2 years**, **taught entirely in English** at the **Zhongguancun campus** in Beijing, and awards a **Renmin University of China master's degree**."),
            _p("The curriculum is organised around four directions — **Chinese politics, the Chinese economy, Chinese law and Chinese culture** — studying China's development together with global governance. It suits graduates who want to study China in English and go on to China-related work or further study."),
            _p("**Applications close 30 April 2027** and **entry is in September 2027**. Applicants create an account in the **Renmin University of China international student application system**, fill in the application, upload documents and pay the application fee."),
            _t(["Item", "2027 standard"], [
                ["Programme", "Master's — Contemporary China Studies, full-time 2 years"],
                ["Run by", "Silk Road School, Renmin University of China — brought under the Global Leadership Academy framework in May 2025"],
                ["Language", "English (all courses)"],
                ["Campus", "Zhongguancun campus, Beijing"],
                ["Deadline", "30 April 2027"],
                ["Entry", "September 2027"],
                ["Tuition", "80,000 RMB a year"],
                ["Application fee", "800 RMB — non-refundable"],
                ["English requirement", "IELTS 6.0 · TOEFL 90 · Cambridge C1 180"],
            ]),
            _n("Dates follow Renmin University's 2027 Master's in Contemporary China Studies admissions guide."),
        ]},
        {"id": "curriculum", "label": "CURRICULUM", "h": "Four directions · Chinese politics, Chinese economy, Chinese law and Chinese culture", "body": [
            _p("The curriculum is built on **four directions: Chinese politics, the Chinese economy, Chinese law and Chinese culture**. The **core courses** include **Introduction to China's Development, Contemporary Chinese Politics, Research on the Chinese Economy and Special Topics in China Studies**."),
            _p("Students also take **Belt and Road Special Topics, Contemporary Chinese Diplomacy, Social Science Research Methods, Contemporary Chinese Society and Basic Chinese**. The programme combines theory with on-the-ground experience so students understand China's development and world order."),
            _p("The programme draws on Renmin University's strength in the humanities and social sciences. It is linked with the **Chongyang Institute for Financial Studies**, named among the **Global Think Tanks 150 for several years**, and connects the classroom with high-level dialogue platforms such as the **Tongzhou Global Development Forum, the Mingde Strategic Dialogue and the Ambassadors' Forum**."),
            _t(["Item", "Content"], [
                ["Directions", "Chinese politics · Chinese economy · Chinese law · Chinese culture — four directions"],
                ["Core courses", "Introduction to China's Development · Contemporary Chinese Politics · Research on the Chinese Economy · Special Topics in China Studies · Belt and Road Special Topics · Contemporary Chinese Diplomacy · Social Science Research Methods · Contemporary Chinese Society · Basic Chinese"],
                ["Beyond class", "Tongzhou Global Development Forum · Mingde Strategic Dialogue · Ambassadors' Forum — high-level dialogue platforms linked with the courses"],
                ["Language", "English"],
                ["Duration", "Full-time 2 years"],
                ["Degree", "Renmin University of China master's degree"],
            ]),
            _n("Courses and directions follow Renmin University's 2027 admissions guide."),
        ]},
        {"id": "eligibility", "label": "ELIGIBILITY", "h": "Bachelor's degree or above · IELTS 6.0 / TOEFL 90 / Cambridge C1 180", "body": [
            _p("Applicants must be **non-Chinese nationals holding an ordinary foreign passport**. Former residents of mainland China, Hong Kong, Macao or Taiwan who later acquired foreign nationality must have held a valid **foreign passport or nationality certificate for 4 years or more**."),
            _p("A **bachelor's degree or above** is required, and final-year students must obtain their graduation certificate by **31 August 2027**. Applicants must be physically and mentally healthy, friendly to China and have no criminal record."),
            _p("English ability must meet one of **IELTS 6.0 or above, TOEFL 90 or above, or Cambridge C1 180 or above**. Those who earned a degree in English may submit the university's **original certificate of English-medium instruction** instead; native English speakers are exempt."),
            _p("Financial capacity must also be shown: **the applicant's own bank deposit of 30,000 RMB or more**, or the applicant's or guarantor's **employment certificate or bank deposit certificate**."),
            _t(["Item", "Standard"], [
                ["Nationality", "Non-Chinese national with an ordinary foreign passport; former residents of mainland China, Hong Kong, Macao or Taiwan must hold a foreign passport or nationality certificate for 4+ years"],
                ["Education", "Bachelor's degree or above; final-year students must graduate by 31 August 2027"],
                ["Health and conduct", "Physically and mentally healthy, friendly to China, no criminal record"],
                ["English", "IELTS 6.0 or above · TOEFL 90 or above · Cambridge C1 180 or above (replaced by the university's certificate of English-medium instruction for English-taught degrees; native English speakers exempt)"],
                ["Finances", "The applicant's or guarantor's bank deposit of 30,000 RMB or more, or equivalent proof of financial capacity"],
            ]),
            _n("The certificate of English-medium instruction must be the original issued by the university."),
        ]},
        {"id": "documents", "label": "DOCUMENTS", "h": "Two recommendation letters · personal statement and study plan in English · 12 documents", "body": [
            _p("Highest degree: graduates submit **CSCSE** verification from the Chinese Ministry of Education's service centre for study abroad, or an **Apostille**; final-year students may first submit a **provisional graduation certificate** stating graduation by **31 August 2027**."),
            _p("The transcript is the original or a notarised copy covering the whole of the highest degree programme; transcripts not out of 100 must include a grading explanation. The passport must show the cover, information page and visa pages, and be **valid beyond 31 March 2028**."),
            _p("**Two recommendation letters** from a **professor or associate professor**, on the referee's institutional letterhead, stating the referee's name, title, institution and contact details and signed."),
            _p("The **personal statement and study plan** are written **in English** and cover study and work history, research results, the research plan and plans after graduation."),
            _p("The **Foreigner Physical Examination Record** is submitted as the original and is **valid for 6 months**; it is void without a photograph, hospital stamp or doctor's signature. The **non-criminal record certificate** is submitted as the original or a notarised copy."),
            _p("All documents must be originals **in Chinese or English**; other languages require **notarised** Chinese or English translations. Submitted documents are **not returned**."),
            _t(["No.", "Document"], [
                ["1", "Highest degree — graduates: CSCSE verification or Apostille; final-year students: provisional graduation certificate (graduation by 31 August 2027)"],
                ["2", "Transcript — original or notarised copy covering the whole of the highest degree programme; grading explanation if not out of 100"],
                ["3", "Copies of the passport cover, information page and visa pages — passport valid beyond 31 March 2028"],
                ["4", "Two recommendation letters — professor or associate professor, on letterhead and signed, with name, title, institution and contact details"],
                ["5", "Personal statement and study plan — in English: study and work history, research results, research plan, plans after graduation"],
                ["6", "Original Foreigner Physical Examination Record — valid 6 months; void without a photograph, hospital stamp or doctor's signature"],
                ["7", "Proof of English ability — IELTS 6.0 or above, TOEFL 90 or above, Cambridge C1 180 or above, or a certificate of English-medium instruction"],
                ["8", "Proof of financial capacity — bank deposit of 30,000 RMB or more, or the applicant's or guarantor's employment and deposit certificate"],
                ["9", "Statement of guarantee — signed by a relative or financial guarantor"],
                ["10", "Non-criminal record certificate — original or notarised copy"],
                ["11", "Nationality documents — submitted where applicable under Ministry of Education document Jiaowaihan [2020] No. 12"],
                ["12", "Other supporting documents — published papers, awards, research results and more (optional)"],
            ]),
            _n("Submitted documents are not returned."),
        ]},
        {"id": "apply", "label": "APPLY", "h": "Apply online in the international student system → 800 RMB fee → entry September 2027", "body": [
            _p("Apply in the **Renmin University of China international student application system**: create an account, fill in the application, upload the documents and pay the **800 RMB application fee**."),
            _p("**Applications close 30 April 2027**; entry is in **September 2027** at the **Zhongguancun campus in Beijing**."),
            _t(["Step", "Content"], [
                ["1 Create an account", "Renmin University of China international student application system — create an account"],
                ["2 Fill in the application", "Complete the application information"],
                ["3 Upload documents", "Upload the 12 documents and pay the 800 RMB application fee (non-refundable)"],
                ["4 Deadline", "30 April 2027"],
                ["5 Entry", "September 2027 — Zhongguancun campus, Beijing"],
            ]),
            _n("Application and admission arrangements follow notices from the Silk Road School."),
        ]},
        {"id": "fees", "label": "COST", "h": "Tuition 80,000 RMB a year (160,000 RMB for two years) · application fee 800 RMB", "body": [
            _p("Tuition is **80,000 RMB a year**, or **160,000 RMB** for the two-year programme, paid at registration at the start of each academic year."),
            _p("The **800 RMB application fee** is **non-refundable** once paid. Financial guarantee is shown by **a bank deposit of 30,000 RMB or more** in the applicant's or guarantor's name."),
            _t(["Item", "Amount"], [
                ["Tuition", "80,000 RMB a year — 160,000 RMB for two years"],
                ["Payment", "At registration at the start of each academic year"],
                ["Application fee", "800 RMB — non-refundable"],
                ["Financial proof", "Bank deposit of 30,000 RMB or more, or the guarantor's employment and deposit certificate"],
                ["Duration", "Full-time 2 years · taught in English"],
            ]),
            _n("Fees follow Renmin University's 2027 Master's in Contemporary China Studies admissions guide."),
        ]},
        {"id": "scholarship", "label": "SCHOLARSHIP", "h": "Various scholarships from the state, local governments, the university and the school", "body": [
            _p("After enrolment, students may apply for various scholarships provided by the **state, local governments, the university and the school**. The Silk Road School was brought under the Global Leadership Academy framework in May 2025, and **scholarship information is presented together**."),
            _n("Scholarship programmes and amounts follow university notices."),
        ]},
        {"id": "school", "label": "SCHOOL", "h": "Roots in Shaanbei Public School in 1937 · MOE-affiliated · 985 · 211 · Double First-Class · Zhongguancun, Beijing", "body": [
            _p("Renmin University of China began with **Shaanbei Public School**, founded in Shaanxi in **1937** during the War of Resistance. On **3 October 1950** Renmin University of China officially opened as **the first new-type regular university established by New China**."),
            _p("The university is a **Ministry of Education**-affiliated **985 · 211 · Double First-Class** comprehensive university focused on the humanities and social sciences. In the Fourth Ministry of Education discipline evaluation, nine disciplines — Theoretical Economics, Applied Economics, Law, Sociology, Marxist Theory, Journalism and Communication, Statistics, Business Administration and Public Administration — were rated **A+**; fourteen disciplines — Philosophy, Theoretical Economics, Applied Economics, Law, Political Science, Sociology, Marxist Theory, Journalism and Communication, Chinese History, Statistics, Business Administration, Agricultural and Forestry Economic Management, Public Administration and Library, Information and Archives Management — were selected as Double First-Class disciplines."),
            _p("Besides the Zhongguancun campus in Beijing, the university opened the **Tongzhou campus** in **August 2025**. The **Silk Road School** has a cooperation network of 67 countries and links education with the Tongzhou Global Development Forum (a high-level dialogue platform with over 1,000 guests from more than 40 countries), the Mingde Strategic Dialogue and the Ambassadors' Forum."),
            _t(["Item", "Renmin University of China"], [
                ["Founded", "Roots in Shaanbei Public School in 1937 — opened 3 October 1950"],
                ["Status", "Directly under the Ministry of Education · 985 · 211 · Double First-Class"],
                ["Profile", "Comprehensive university focused on the humanities and social sciences; 9 A+ disciplines in the fourth evaluation"],
                ["Double First-Class disciplines", "Philosophy · Theoretical Economics · Applied Economics · Law · Political Science · Sociology · Marxist Theory · Journalism and Communication · Chinese History · Statistics · Business Administration · Agricultural and Forestry Economic Management · Public Administration · Library, Information and Archives Management — 14"],
                ["Campuses", "Zhongguancun campus, Beijing · Tongzhou campus opened August 2025"],
                ["Silk Road School", "Brought under the Global Leadership Academy framework in May 2025 — linked with the Chongyang Institute for Financial Studies, a 67-country network"],
            ]),
        ]},
        {"id": "faq", "label": "FAQ", "h": "The eight questions asked most", "body": [
            _p("**Q. When is the 2027 deadline?** A. 30 April 2027."),
            _p("**Q. What language is the programme taught in?** A. All courses are taught in English; it is full-time for 2 years at the Zhongguancun campus in Beijing."),
            _p("**Q. How much is tuition and the application fee?** A. Tuition is 80,000 RMB a year, 160,000 RMB for two years. The application fee is 800 RMB and is non-refundable once paid."),
            _p("**Q. Which English score do I need?** A. IELTS 6.0 or above, TOEFL 90 or above, or Cambridge C1 180 or above. A certificate of English-medium instruction is accepted instead, and native English speakers are exempt."),
            _p("**Q. Which documents do I submit?** A. Highest degree certificate and verification, transcript, passport copies, two recommendation letters, personal statement and study plan in English, Foreigner Physical Examination Record, English score, proof of financial capacity, statement of guarantee, non-criminal record certificate and nationality documents."),
            _p("**Q. How should recommendation letters be prepared?** A. Two letters from a professor or associate professor, on the referee's institutional letterhead, with name, title, institution and contact details and a signature."),
            _p("**Q. Can final-year students apply?** A. Yes. A provisional graduation certificate is accepted if the graduation certificate can be obtained by 31 August 2027."),
            _p("**Q. Can I apply for a scholarship?** A. After enrolment, students may apply for various scholarships provided by the state, local governments, the university and the school. The Silk Road School was brought under the Global Leadership Academy framework in May 2025, which presents scholarship information together."),
        ]},
    ],
    "sources": [
        {"url": "https://cafe.daum.net/nihaoabroad/V6Iw/253", "label_zh": "다음 카페 요강 글 (V6Iw/253)", "label_en": "Cafe post (V6Iw/253)", "kind": "cafe"},
    ],
}


PAGES = [RUCCCS]
