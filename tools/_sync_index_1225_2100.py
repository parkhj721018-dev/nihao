# -*- coding: utf-8 -*-
"""2026-12-25 21:00 동기화 — 3개 언어 첫 화면에 신규 6곳(카페 V6Iw/112~117) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(장학금 카드), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="bit-csc-2027", cafe=112, date="2027-02-15",
      ko_rot="북경이공대 2027 CSC 고수평", zh_rot="北京理工大学 2027 CSC 高水平", en_rot="Beijing Institute of Technology 2027 CSC High-Level",
      ko_date="2027년 2월 15일", zh_date="2027年2月15日", en_date="15 February 2027",
      ko="북경이공대 2027 중국정부장학금 고수평(1차 2027-02-15·2차 04-15 마감·기관 10007·B류·apply.isc.bit.edu.cn + CSC 시스템 두 곳·신청비 600위안·석 2년·박 4년·중문 HSK 5급 180 / 영문 TOEFL 85·IELTS 6.0·Duolingo 110·석 35·박 40세 이하·학비·무료 기숙사 또는 보조금·월 3,000/3,500위안·보험 800위안/년·지도교사 추천표 필수·추천서 2통·연구계획 1,000자·자비 2027-06-01)",
      zh="北京理工大学 2027 年中国政府奖学金高水平研究生（第一批 2027-02-15·第二批 04-15 截止·机构代码 10007·B 类·apply.isc.bit.edu.cn + CSC 系统两处·报名费 600 元·硕士 2 年·博士 4 年·中文 HSK 5 级 180 / 英文 TOEFL 85·IELTS 6.0·Duolingo 110·硕士 35·博士 40 周岁以下·学费·免费宿舍或住宿补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年·导师推荐表必交·推荐信 2 封·研究计划 1,000 字·自费 2027-06-01）",
      en="Beijing Institute of Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (round 1 deadline 15 February 2027 · round 2 15 April · agency code 10007 · Type B · apply.isc.bit.edu.cn plus the CSC system · 600 RMB application fee · master's 2 years, PhD 4 years · Chinese HSK Level 5 at 180 / English TOEFL 85, IELTS 6.0, Duolingo 110 · master's under 35, PhD under 40 · tuition, free dormitory or accommodation subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · supervisor recommendation form required · two recommendation letters · study plan 1,000+ characters · self-funded until 1 June 2027)",
      ko_note="CSC 고수평(B) <b>1차 2027-02-15·2차 04-15 截止</b> · 기관 <b>10007</b> · <b>apply.isc.bit.edu.cn + CSC 두 곳</b> · <b>신청비 600위안</b> · 석 2년·박 4년 · HSK 5급 180 / TOEFL 85·IELTS 6.0·Duolingo 110 · <b>지도교사 추천표 필수</b>·추천서 2통·연구계획 1,000자 · 학비·기숙사(또는 보조금)·월 3,000/3,500위안·보험 800 · 자비 2027-06-01",
      zh_note="CSC 高水平（B 类）<b>第一批 2027-02-15·第二批 04-15 截止</b> · 机构 <b>10007</b> · <b>apply.isc.bit.edu.cn + CSC 系统两处</b> · <b>报名费 600 元</b> · 硕士 2 年·博士 4 年 · HSK 5 级 180 / TOEFL 85·IELTS 6.0·Duolingo 110 · <b>导师推荐表必交</b>·推荐信 2 封·研究计划 1,000 字 · 学费·免费宿舍或住宿补贴·硕士 3,000·博士 3,500 元/月·保险 800 元/年 · 自费 2027-06-01",
      en_note="CSC High-Level (Type B) <b>round 1 deadline 15 February 2027, round 2 15 April</b> · agency <b>10007</b> · <b>apply.isc.bit.edu.cn plus the CSC system</b> · <b>600 RMB application fee</b> · master's 2 years, PhD 4 years · HSK Level 5 at 180 / TOEFL 85, IELTS 6.0, Duolingo 110 · <b>supervisor recommendation form required</b>, two recommendation letters, study plan 1,000+ characters · tuition, free dormitory or subsidy, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · self-funded 1 June 2027"),
 dict(slug="ynnu-csc-2027", cafe=113, date="2027-02-28",
      ko_rot="윈난사범대 2027-2028 CSC 고수평", zh_rot="云南师范大学 2027-2028 CSC 高水平", en_rot="Yunnan Normal University 2027-2028 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="윈난사범대 2027-2028 중국정부장학금 고수평(2027-02-28 마감·기관 10681·B류·CSC 시스템 + ynnu.at0086.cn/student 두 곳·석 2~3년·박 4년·중문·HSK 5급 180·석 35·박 40세 이하·학비·무료 기숙사·월 3,000/3,500위안·보험·연구계획 석 2,000·박 4,000자(박사 지도교사 서명)·추천서 2통(교수)·면접 불참=포기)",
      zh="云南师范大学 2027-2028 年中国政府奖学金高水平研究生（2027-02-28 截止·机构代码 10681·B 类·CSC 系统 + ynnu.at0086.cn/student 两处·硕士 2~3 年·博士 4 年·中文·HSK 5 级 180·硕士 35·博士 40 周岁以下·免学费·免费校内住宿·硕士 3,000·博士 3,500 元/月·保险·研究计划 硕士 2,000·博士 4,000 字（博士导师签字）·推荐信 2 封（教授）·不参加面试视为放弃）",
      en="Yunnan Normal University 2027/2028 Chinese Government Scholarship High-Level Postgraduate Programme (deadline 28 February 2027 · agency code 10681 · Type B · CSC system plus ynnu.at0086.cn/student · master's 2-3 years, PhD 4 years · Chinese-taught · HSK Level 5 at 180 · master's under 35, PhD under 40 · tuition waived, free on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · research proposal 2,000 / 4,000 characters (PhD supervisor signature) · two professor recommendation letters · missing the interview counts as withdrawal)",
      ko_note="CSC 고수평(B) <b>2027-02-28 截止</b> · 기관 <b>10681</b> · <b>CSC 시스템 + ynnu.at0086.cn/student 두 곳</b> · 석 2~3년·박 4년 · 중문 HSK 5급 180 · 석 35·박 40세 이하 · 면제 학비·무료 기숙사·월 3,000/3,500위안·보험 · <b>연구계획 석 2,000·박 4,000자</b>·추천서 2통(교수) · <b>면접 불참=포기</b>",
      zh_note="CSC 高水平（B 类）<b>2027-02-28 截止</b> · 机构 <b>10681</b> · <b>CSC 系统 + ynnu.at0086.cn/student 两处</b> · 硕士 2~3 年·博士 4 年 · 中文 HSK 5 级 180 · 硕士 35·博士 40 周岁以下 · 免学费·免费校内住宿·硕士 3,000·博士 3,500 元/月·保险 · <b>研究计划 硕士 2,000·博士 4,000 字</b>·推荐信 2 封（教授） · <b>不参加面试视为放弃</b>",
      en_note="CSC High-Level (Type B) <b>deadline 28 February 2027</b> · agency <b>10681</b> · <b>CSC system plus ynnu.at0086.cn/student</b> · master's 2-3 years, PhD 4 years · Chinese HSK Level 5 at 180 · master's under 35, PhD under 40 · tuition waived, free on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance · <b>research proposal 2,000 / 4,000 characters</b>, two professor recommendation letters · <b>missing the interview counts as withdrawal</b>"),
 dict(slug="synu-csc-2027", cafe=114, date="2027-02-28",
      ko_rot="선양사범대 2027 CSC 고수평", zh_rot="沈阳师范大学 2027 CSC 高水平", en_rot="Shenyang Normal University 2027 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="선양사범대 2027 중국정부장학금 고수평(2027-02-28 마감·기관 10166·B류·국제교육학원 서류 + CSC 시스템 두 곳·석사만 3년·중문 HSK 4급·학사·35세 이하·학비·기숙사·월 3,000위안·보험·연구계획 중문 1,000자·추천서 2통·기출 지원자 중복 불가)",
      zh="沈阳师范大学 2027 年中国政府奖学金高水平研究生（2027-02-28 截止·机构代码 10166·B 类·国际教育学院材料 + CSC 系统两处·仅硕士 3 学年·中文 HSK 4 级·学士·35 周岁以下·学费·住宿费·硕士 3,000 元/月·保险·研究计划 中文 1,000 字·推荐信 2 封·已申报其他高校者不得重复申请）",
      en="Shenyang Normal University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 28 February 2027 · agency code 10166 · Type B · College of International Education documents plus the CSC system · master's only, 3 years · Chinese HSK Level 4 · bachelor's, under 35 · tuition, accommodation, stipend 3,000 RMB a month, insurance · study plan in Chinese 1,000+ characters · two recommendation letters · no second application if already applied elsewhere)",
      ko_note="CSC 고수평(B) <b>2027-02-28 截止</b> · 기관 <b>10166</b> · <b>국제교육학원 서류 + CSC 두 곳</b> · <b>석사만 3학년</b> · HSK 4급 · 학사·35세 이하 · 학비·기숙사·월 3,000위안·보험 · 연구계획 중문 1,000자·추천서 2통 · 기출 지원자 중복 불가",
      zh_note="CSC 高水平（B 类）<b>2027-02-28 截止</b> · 机构 <b>10166</b> · <b>国际教育学院材料 + CSC 系统两处</b> · <b>仅硕士 3 学年</b> · HSK 4 级 · 学士·35 周岁以下 · 学费·住宿费·硕士 3,000 元/月·保险 · 研究计划 中文 1,000 字·推荐信 2 封 · 已申报其他高校者不得重复申请",
      en_note="CSC High-Level (Type B) <b>deadline 28 February 2027</b> · agency <b>10166</b> · <b>College of International Education plus the CSC system</b> · <b>master's only, 3 years</b> · HSK Level 4 · bachelor's, under 35 · tuition, accommodation, stipend 3,000 RMB a month, insurance · study plan in Chinese 1,000+ characters, two recommendation letters · no second application if already applied elsewhere"),
 dict(slug="cmu-csc-2027", cafe=115, date="2027-02-25",
      ko_rot="중국의과대 2027 CSC 고수평", zh_rot="中国医科大学 2027 CSC 高水平", en_rot="China Medical University 2027 CSC High-Level",
      ko_date="2027년 2월 25일", zh_date="2027年2月25日", en_date="25 February 2027",
      ko="중국의과대 2027 중국정부장학금 고수평(2027-02-25 마감·만석 시 조기 마감·기관 10159·B류·CSC 시스템·석 3년·박 4년·임상·구강·기초·공공위생·약학·생물학·전원 HSK 4급 / 영문 IELTS 6.0·TOEFL 70 추가·석 35·박 40세 이하·지도교사 동의서+예비입학통지서 필수·학습계획 1,000자·추천서 2통·1년 1회 B류 신청)",
      zh="中国医科大学 2027 学年中国政府奖学金高水平研究生（2027-02-25 截止·额满即止·机构代码 10159·B 类·CSC 系统·硕士 3 年·博士 4 年·临床·口腔·基础·公共卫生·药学·生物学·全体 HSK 4 级 / 英文 IELTS 6.0·TOEFL 70 另需·硕士 35·博士 40 周岁以下·导师同意指导函 + 预录取通知书必交·学习计划 1,000 字·推荐信 2 封·一学年仅限 1 份 B 类申请）",
      en="China Medical University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 25 February 2027, earlier when full · agency code 10159 · Type B · CSC system · master's 3 years, PhD 4 years · clinical medicine, stomatology, basic medicine, public health, pharmacy, biology · all applicants HSK Level 4 / English IELTS 6.0, TOEFL 70 additionally · master's under 35, PhD under 40 · supervisor acceptance letter and pre-admission notice required · study plan 1,000+ characters · two recommendation letters · one Type B application per academic year)",
      ko_note="CSC 고수평(B) <b>2027-02-25 截止(만석 시 조기 마감)</b> · 기관 <b>10159</b> · <b>CSC 시스템</b> · 석 3년·박 4년 · <b>전원 HSK 4급</b> · 영문 IELTS 6.0·TOEFL 70 추가 · 석 35·박 40세 이하 · <b>지도교사 동의서+예비입학통지서 필수</b>·학습계획 1,000자·추천서 2통 · 1년 1회 B류",
      zh_note="CSC 高水平（B 类）<b>2027-02-25 截止（额满即止）</b> · 机构 <b>10159</b> · <b>CSC 系统</b> · 硕士 3 年·博士 4 年 · <b>全体 HSK 4 级</b> · 英文 IELTS 6.0·TOEFL 70 另需 · 硕士 35·博士 40 周岁以下 · <b>导师同意指导函 + 预录取通知书必交</b>·学习计划 1,000 字·推荐信 2 封 · 一学年仅限 1 份 B 类申请",
      en_note="CSC High-Level (Type B) <b>deadline 25 February 2027 (earlier when full)</b> · agency <b>10159</b> · <b>CSC system</b> · master's 3 years, PhD 4 years · <b>all applicants HSK Level 4</b> · English IELTS 6.0, TOEFL 70 additionally · master's under 35, PhD under 40 · <b>supervisor acceptance letter and pre-admission notice required</b>, study plan 1,000+ characters, two recommendation letters · one Type B application per academic year"),
 dict(slug="cufe-csc-2027", cafe=116, date="2027-02-26",
      ko_rot="중앙재경대 2027 CSC 고수평", zh_rot="中央财经大学 2027 CSC 高水平", en_rot="Central University of Finance and Economics 2027 CSC High-Level",
      ko_date="2027년 2월 26일", zh_date="2027年2月26日", en_date="26 February 2027",
      ko="중앙재경대 2027 중국정부장학금 고수평(2026-11-01~2027-02-26·기관 10034·B류·cufe.17gz.org + CSC 시스템 두 곳·신청비 600위안(온라인만·불환)·석 2~3년·박 4년·중문 HSK 5급 210 / 영문 TOEFL·IELTS·Duolingo·석 35·박 40세 이하·온라인 면접 3/6~16·예비입학 업로드 3/17~20·결과 4월 하순·학습계획 약 1,000자·추천서 2통·영문 석 7·박 2·중문 석 4)",
      zh="中央财经大学 2027 年中国政府奖学金高水平研究生（2026-11-01~2027-02-26·机构代码 10034·B 类·cufe.17gz.org + CSC 系统两处·报名费 600 元（仅在线·不退）·硕士 2~3 年·博士 4 年·中文 HSK 5 级 210 / 英文 TOEFL·IELTS·Duolingo·硕士 35·博士 40 周岁以下·线上面试 3/6~16·预录取上传 3/17~20·结果 4 月下旬·学习计划 约 1,000 字·推荐信 2 封·英文授课硕士 7·博士 2·中文硕士 4）",
      en="Central University of Finance and Economics 2027 Chinese Government Scholarship High-Level Graduate Programme (1 November 2026 to 26 February 2027 · agency code 10034 · Type B · cufe.17gz.org plus the CSC system · 600 RMB application fee, online only, non-refundable · master's 2-3 years, PhD 4 years · Chinese HSK Level 5 at 210 / English TOEFL, IELTS, Duolingo · master's under 35, PhD under 40 · online interviews 6-16 March · pre-admission upload 17-20 March · results late April · study plan about 1,000 characters · two recommendation letters · 7 English-taught master's, 2 PhD, 4 Chinese-taught master's)",
      ko_note="CSC 고수평(B) <b>2026-11-01~2027-02-26</b> · 기관 <b>10034</b> · <b>cufe.17gz.org + CSC 두 곳</b> · <b>신청비 600위안(온라인만·불환)</b> · 석 2~3년·박 4년 · HSK 5급 210 / TOEFL·IELTS·Duolingo · 석 35·박 40세 이하 · 온라인 면접 3/6~16·결과 4월 하순 · 학습계획 약 1,000자·추천서 2통",
      zh_note="CSC 高水平（B 类）<b>2026-11-01~2027-02-26</b> · 机构 <b>10034</b> · <b>cufe.17gz.org + CSC 系统两处</b> · <b>报名费 600 元（仅在线·不退）</b> · 硕士 2~3 年·博士 4 年 · HSK 5 级 210 / TOEFL·IELTS·Duolingo · 硕士 35·博士 40 周岁以下 · 线上面试 3/6~16·结果 4 月下旬 · 学习计划 约 1,000 字·推荐信 2 封",
      en_note="CSC High-Level (Type B) <b>1 November 2026 to 26 February 2027</b> · agency <b>10034</b> · <b>cufe.17gz.org plus the CSC system</b> · <b>600 RMB application fee (online only, non-refundable)</b> · master's 2-3 years, PhD 4 years · HSK Level 5 at 210 / TOEFL, IELTS, Duolingo · master's under 35, PhD under 40 · online interviews 6-16 March, results late April · study plan about 1,000 characters, two recommendation letters"),
 dict(slug="scnu-master-2027", cafe=117, date="2027-06-10",
      ko_rot="화남사범대 2027 국제학생 석사", zh_rot="华南师范大学 2027 国际学生硕士", en_rot="South China Normal University 2027 International Master's",
      ko_date="2027년 6월 10일", zh_date="2027年6月10日", en_date="10 June 2027",
      ko="화남사범대 2027 국제학생 석사(2027-01-01~06-10·istudy.scnu.edu.cn·중문 수업·학제 2~3년·HSK 5급 180·만 18~40세·학사 이상·학습계획 중문 800자·추천서 2통·지원비 420위안(불환)·학비 연 29,000위안(예술 30,000)·기숙사 2인실 월 1,000위안·보험 800~1,200위안/년·CSC Type A·국제중문교사·광둥성 장학금)",
      zh="华南师范大学 2027 年国际学生（硕士生）招生（2027-01-01~06-10·istudy.scnu.edu.cn·中文授课·学制 2~3 年·HSK 5 级 180·18~40 岁·本科或以上·学习计划 中文 800 字·推荐信 2 封·报名费 420 元（不退）·学费 29,000 元/年（艺术 30,000）·双人间 1,000 元/月/人·保险 800~1,200 元/年·CSC Type A·国际中文教师·广东省奖学金）",
      en="South China Normal University 2027 international master's programmes (1 January to 10 June 2027 · istudy.scnu.edu.cn · Chinese-taught · 2 or 3 years · HSK Level 5 at 180 · age 18-40 · bachelor's or above · study plan in Chinese 800+ characters · two recommendation letters · 420 RMB application fee (non-refundable) · tuition 29,000 RMB a year, arts 30,000 · double room 1,000 RMB a month per person · insurance 800-1,200 RMB a year · CSC Type A, International Chinese Language Teachers and Guangdong provincial scholarships)",
      ko_note="자비 석사 <b>2027-01-01~06-10 报名</b> · <b>istudy.scnu.edu.cn</b> · 중문 수업·학제 2~3년 · HSK 5급 180·18~40세·학사 이상 · <b>지원비 420위안(불환)</b> · 학비 연 29,000위안(예술 30,000)·기숙 2인실 월 1,000위안·보험 800~1,200 · 학습계획 중문 800자·추천서 2통 · 장학: CSC Type A·국제중문교사·광둥성 20,000",
      zh_note="自费硕士 <b>2027-01-01~06-10 报名</b> · <b>istudy.scnu.edu.cn</b> · 中文授课·学制 2~3 年 · HSK 5 级 180·18~40 岁·本科以上 · <b>报名费 420 元（不退）</b> · 学费 29,000 元/年（艺术 30,000）·双人间 1,000 元/月/人·保险 800~1,200 · 学习计划 中文 800 字·推荐信 2 封 · 奖学金：CSC Type A·国际中文教师·广东省 20,000",
      en_note="Self-funded master's <b>application 1 January to 10 June 2027</b> · <b>istudy.scnu.edu.cn</b> · Chinese-taught, 2 or 3 years · HSK Level 5 at 180, age 18-40, bachelor's or above · <b>420 RMB application fee (non-refundable)</b> · tuition 29,000 RMB a year (arts 30,000), double room 1,000 RMB a month per person, insurance 800-1,200 · study plan in Chinese 800+ characters, two recommendation letters · scholarships: CSC Type A, International Chinese Language Teachers, Guangdong 20,000"),
]


def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def esc_text(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def insert_after_last_anchor(lines, needle, block):
    idx = None
    for i, ln in enumerate(lines):
        if needle in ln:
            idx = i
    if idx is None:
        raise SystemExit('anchor not found: ' + needle)
    j = idx + 1
    while j < len(lines) and lines[j].strip() != '</a>':
        j += 1
    if j >= len(lines):
        raise SystemExit('anchor close not found: ' + needle)
    lines[j+1:j+1] = block


def insert_after_last_line_with(lines, needle, block):
    idx = None
    for i, ln in enumerate(lines):
        if needle in ln:
            idx = i
    if idx is None:
        raise SystemExit('anchor not found: ' + needle)
    lines[idx+1:idx+1] = block


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    have = {s['slug'] for s in S if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) in '\n'.join(lines)}
    todo = [s for s in S if s['slug'] not in have]
    print('ko todo', len(todo))
    if todo:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">' % s['cafe'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s 마감 · %s</span>' % (esc_text(s['ko_rot']), esc_text(s['ko_date'])),
                '      </a>',
            ]
        insert_after_last_anchor(lines, 'class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/', rot)
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
                '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
                '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- zh ----------
    path = os.path.join(ROOT, 'zh', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in '\n'.join(lines)]
    print('zh todo', len(todo))
    if todo:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="guide/%s.html">' % s['slug'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s截止 · %s</span>' % (esc_text(s['zh_rot']), esc_text(s['zh_date'])),
                '      </a>',
            ]
        insert_after_last_anchor(lines, 'class="rot-item" href="guide/', rot)
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
                '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
                '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- en ----------
    path = os.path.join(ROOT, 'en', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in '\n'.join(lines)]
    print('en todo', len(todo))
    if todo:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="guide/%s.html">' % s['slug'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s closes · %s</span>' % (esc_text(s['en_rot']), esc_text(s['en_date'])),
                '      </a>',
            ]
        insert_after_last_anchor(lines, 'class="rot-item" href="guide/', rot)
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
        rows = []
        for s in todo:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
                '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
                '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
                '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
                '          </tr>',
            ]
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    slugs = {it.get('slug') for it in d['items']}
    add = []
    short = {
        'bit-csc-2027': ('북경이공대 CSC 고수평', '北京理工大学 CSC 高水平', 'Beijing Institute of Technology CSC High-Level'),
        'ynnu-csc-2027': ('윈난사범대 CSC 고수평', '云南师范大学 CSC 高水平', 'Yunnan Normal University CSC High-Level'),
        'synu-csc-2027': ('선양사범대 CSC 고수평', '沈阳师范大学 CSC 高水平', 'Shenyang Normal University CSC High-Level'),
        'cmu-csc-2027': ('중국의과대 CSC 고수평', '中国医科大学 CSC 高水平', 'China Medical University CSC High-Level'),
        'cufe-csc-2027': ('중앙재경대 CSC 고수평', '中央财经大学 CSC 高水平', 'Central University of Finance and Economics CSC High-Level'),
        'scnu-master-2027': ('화남사범대 국제학생 석사', '华南师范大学 国际学生硕士', 'South China Normal University International Master\'s'),
    }
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = short[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-25d'
        d['updated'] = '2026-12-25 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
