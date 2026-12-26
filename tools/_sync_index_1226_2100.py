# -*- coding: utf-8 -*-
"""2026-12-26 21:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/145~149) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
V6Iw/149(저장과학기술대 석사)는 카페 글에 마감일이 없어 rot·마감 배너에서는 빼고
표 행은 마감일 미정으로 넣는다.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="cupl-language-2027-spring", cafe=145, date="2027-01-15",
      ko_rot="중국정법대 2027 봄 중국어 연수", zh_rot="中国政法大学 2027 春季汉语进修", en_rot="China University of Political Science and Law 2027 Spring Chinese Language",
      ko_date="2027년 1월 15일", zh_date="2027年1月15日", en_date="15 January 2027",
      ko="중국정법대 2027 봄학기 중국어 연수(2027-01-15 마감·2027년 3~7월·한 학기/1년·주 18~22교시·학기 16주 이상·소규모 반·입문~고급·18~55세·고졸 이상·HSK 요구 없음·학비 학기 8,000위안(1년 16,000)·신청비 400위안 불환·창핑 4인실 학기 2,625위안·보험 400위안·기초 법률중국어·비즈니스 중국어·자기소개서 300자·수료증)",
      zh="中国政法大学 2027 年春季汉语进修（2027-01-15 截止·2027 年 3—7 月·一学期/一学年·每周 18~22 课时·一学期至少 16 周·小班·零起点至高级·18~55 周岁·高中毕业及以上·不要求 HSK·学费 8,000 元/学期（16,000 元/年）·报名费 400 元不退·昌平校区四人间 2,625 元/学期·保险 400 元/学期·基础法律汉语·商务汉语·个人陈述 300 字以上·结业证书）",
      en="China University of Political Science and Law 2027 Spring Chinese Language Programme (deadline 15 January 2027 · March–July 2027 · one semester/one year · 18–22 periods a week · at least 16 weeks a semester · small classes · beginner to advanced · aged 18–55 · senior high school or above · no HSK required · tuition 8,000 RMB a semester (16,000 a year) · application fee 400 RMB non-refundable · Changping quadruple room 2,625 RMB a semester · insurance 400 RMB a semester · Basic Legal Chinese · Business Chinese · personal statement 300+ characters · completion certificate)",
      ko_note="어학연수 <b>2027-01-15 截止</b> · 2027년 3~7월·<b>한 학기/1년</b>·주 18~22교시·학기 16주 이상 · <b>18~55세</b>·고졸 이상·<b>HSK 요구 없음</b> · 학비 <b>학기 8,000위안</b>(1년 16,000)·신청비 400위안(불환)·창핑 4인실 2,625위안·보험 400위안 · 기초 법률중국어·비즈니스 중국어·HSK 지도·수료증",
      zh_note="汉语进修 <b>2027-01-15 截止</b> · 2027 年 3—7 月·<b>一学期/一学年</b>·每周 18~22 课时·一学期至少 16 周 · <b>18~55 周岁</b>·高中毕业及以上·<b>不要求 HSK</b> · 学费 <b>8,000 元/学期</b>（16,000 元/年）·报名费 400 元不退·昌平四人间 2,625 元/学期·保险 400 元 · 基础法律汉语·商务汉语·HSK 辅导·结业证书",
      en_note="Chinese language training <b>deadline 15 January 2027</b> · March–July 2027 · <b>one semester/one year</b> · 18–22 periods a week, at least 16 weeks a semester · <b>aged 18–55</b>, senior high school or above, <b>no HSK required</b> · tuition <b>8,000 RMB a semester</b> (16,000 a year), application fee 400 RMB non-refundable, Changping quadruple room 2,625 RMB, insurance 400 RMB · Basic Legal Chinese, Business Chinese, HSK coaching, completion certificate"),
 dict(slug="caa-phd-2027", cafe=146, date="2027-04-01",
      ko_rot="중국미술학원 2027 국제학생 박사", zh_rot="中国美术学院 2027 国际学生博士", en_rot="China Academy of Art 2027 International PhD",
      ko_date="2027년 4월 1일", zh_date="2027年4月1日", en_date="1 April 2027",
      ko="중국미술학원 2027 국제학생 박사(중국어 수업·자비·학교 장학금 2027-04-01 마감·CSC B류 2027-03-01 마감·A류 각국 일정·학제 3~4년 전일제·2027년 9월 입학·학술형 2개(예술학·디자인학)·전문형 3개(미술과 서예·디자인·연극과 영화)·석사 학위·HSK 4급 180·청력 70 또는 HSK 5급 180(2년 유효·2025-08-31 이후)·신청비 800위안 불환·학비 연 68,000위안(종합보험 포함)·학습계획 중국어 3,000자 이상·추천서 2통·작품집·온라인 면접·중국정부장학금 A·B류)",
      zh="中国美术学院 2027 年国际学生博士（中文授课·自费及学校新生奖学金 2027-04-01 截止·CSC B 类 2027-03-01 截止·A 类按各国日程·学制 3~4 年全日制·2027 年 9 月入学·学术型博士 2 个（艺术学·设计学）·专业型博士 3 个（美术与书法·设计·戏剧与影视）·硕士学位·HSK 4 级 180 且听力 70 或 HSK 5 级 180（2 年有效·2025-08-31 后取得）·报名费 800 元不退·学费 68,000 元/学年（含综合保险）·学习计划中文 3,000 字以上·推荐书 2 封·作品集·在线面试·中国政府奖学金 A·B 类）",
      en="China Academy of Art 2027 International Doctoral Programme, Chinese-taught (self-funded and university scholarship deadline 1 April 2027 · CSC Type B deadline 1 March 2027 · Type A follows each country · 3–4 years full-time · entry September 2027 · 2 academic doctorates (Art Studies, Design Studies) · 3 professional doctorates (Fine Arts and Calligraphy, Design, Theatre and Film) · master's degree · HSK Level 4 with 180 and listening 70, or HSK Level 5 with 180 (valid 2 years, obtained after 31 August 2025) · application fee 800 RMB non-refundable · tuition 68,000 RMB an academic year including comprehensive insurance · study plan in Chinese of 3,000+ characters · two recommendation letters · portfolio · online interview · Chinese Government Scholarship Types A and B)",
      ko_note="박사·중국어 수업 <b>자비·학교 장학금 2027-04-01 截止</b>·<b>CSC B류 2027-03-01 截止</b> · <b>3~4년</b> 전일제·2027년 9월 입학 · <b>석사 학위</b>·<b>HSK 4급 180·청력 70</b> 또는 5급 180 · 신청비 800위안 불환·<b>학비 연 68,000위안</b>(보험 포함) · 학습계획 3,000자 이상·추천서 2통·작품집·온라인 면접 · 학술형 2·전문형 3 학위점",
      zh_note="博士·中文授课 <b>自费及学校奖学金 2027-04-01 截止</b>·<b>CSC B 类 2027-03-01 截止</b> · <b>3~4 年</b>全日制·2027 年 9 月入学 · <b>硕士学位</b>·<b>HSK 4 级 180·听力 70</b> 或 5 级 180 · 报名费 800 元不退·<b>学费 68,000 元/学年</b>（含保险） · 学习计划 3,000 字以上·推荐书 2 封·作品集·在线面试 · 学术型 2·专业型 3 个学位点",
      en_note="PhD, Chinese-taught · <b>self-funded and university scholarship deadline 1 April 2027</b> · <b>CSC Type B deadline 1 March 2027</b> · <b>3–4 years</b> full-time, entry September 2027 · <b>master's degree</b>, <b>HSK Level 4 with 180 and listening 70</b> or Level 5 with 180 · application fee 800 RMB non-refundable, <b>tuition 68,000 RMB an academic year</b> (insurance included) · study plan 3,000+ characters, two recommendation letters, portfolio, online interview · 2 academic and 3 professional degree programmes"),
 dict(slug="nufe-grad-2027", cafe=147, date="2027-06-15",
      ko_rot="남경재경대 2027 외국인 석·박사", zh_rot="南京财经大学 2027 外国留学生硕博", en_rot="Nanjing University of Finance and Economics 2027 Master's and PhD",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="남경재경대 2027 외국인 유학생 석·박사(중국어 수업·2027-06-15 마감·예비입학 결과 6월 30일까지·석사 6개 전공(2~3년)·박사 2개 전공(3년)·HSK 5급·석사 학비 연 23,000위안·박사 연 30,000위안·숙박 4,000위안·보증금 1,000위안·지원비 400위안 불환·MBA 경력 3년·박사 추천서 2통·예금 증명 석사 3,500·박사 4,500달러·복시·학습우수 장학금)",
      zh="南京财经大学 2027 年外国留学生硕士·博士（中文授课·2027-06-15 截止·预录取结果最迟 6 月 30 日·硕士 6 个专业（2~3 年）·博士 2 个专业（3 年）·HSK 5 级·学费硕士 23,000 元/年·博士 30,000 元/年·住宿 4,000 元/年·押金 1,000 元·报名费 400 元不退·MBA 需工作经历·博士推荐书 2 封·存款证明硕士 3,500·博士 4,500 美元·复试·学习优秀奖学金）",
      en="Nanjing University of Finance and Economics 2027 International Master's and Doctoral Programmes, Chinese-taught (deadline 15 June 2027 · pre-admission results by 30 June · 6 master's majors (2–3 years) · 2 PhD majors (3 years) · HSK Level 5 · tuition master's 23,000 RMB a year, PhD 30,000 · accommodation 4,000 RMB a year, deposit 1,000 RMB · application fee 400 RMB non-refundable · MBA requires work experience · two recommendation letters for PhD · deposit certificate master's 3,500 USD, PhD 4,500 USD · re-examination · Academic Excellence Scholarship)",
      ko_note="석·박사·중국어 수업 <b>2027-06-15 截止</b>·예비입학 결과 6월 30일까지 · <b>석사 6개 전공(2~3년)·박사 2개 전공(3년)</b> · <b>HSK 5급</b>·MBA 경력 3년(석·박사 후 2년) · 학비 <b>석 23,000·박 30,000위안/년</b>·숙박 4,000위안·지원비 400위안 불환 · 예금 증명 석사 3,500·박사 4,500달러·추천서 2통·지도교수 수락서(석사)·복시",
      zh_note="硕·博·中文授课 <b>2027-06-15 截止</b>·预录取结果 6 月 30 日前 · <b>硕士 6 个专业（2~3 年）·博士 2 个专业（3 年）</b> · <b>HSK 5 级</b>·MBA 需工作经历（本科后 3 年·硕博后 2 年） · 学费 <b>硕士 23,000·博士 30,000 元/年</b>·住宿 4,000 元·报名费 400 元不退 · 存款证明硕士 3,500·博士 4,500 美元·推荐书 2 封·导师接收函（硕士）·复试",
      en_note="Master's and PhD, Chinese-taught · <b>deadline 15 June 2027</b> · pre-admission results by 30 June · <b>6 master's majors (2–3 years), 2 PhD majors (3 years)</b> · <b>HSK Level 5</b> · MBA requires 3 years' work (2 after a master's or PhD) · tuition <b>master's 23,000, PhD 30,000 RMB a year</b>, accommodation 4,000 RMB, application fee 400 RMB non-refundable · deposit certificate master's 3,500, PhD 4,500 USD, two recommendation letters, supervisor acceptance letter (master's), re-examination"),
 dict(slug="hnucm-intl-2027", cafe=148, date="2027-06-15",
      ko_rot="호남중의약대 2027 국제학생", zh_rot="湖南中医药大学 2027 国际学生", en_rot="Hunan University of Chinese Medicine 2027 International Students",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="호남중의약대 2027 국제학생(2027-06-15 마감·학부·석사·박사·어학생·학부 5년제 11개·4년제 18개 전공·석사·박사 3년·박사 중약학 1개 전공 영어 수업·HSK 4급(2년 유효)·학부 18~30세·고졸·학비 학부 연 20,000·석 23,000·박 32,000·어학 15,000위안·숙박 연 2,600위안 이하·보험 800위안·추천서 2통·면접 영상·후난성 일대일로·입학·국제중문교사 장학금)",
      zh="湖南中医药大学 2027 年国际学生（2027-06-15 截止·本科·硕士·博士·语言生·本科 5 年制 11 个·4 年制 18 个专业·硕士·博士 3 年·博士中药学 1 个专业英文授课·HSK 4 级（2 年有效）·本科 18~30 周岁·高中毕业·学费本科 20,000·硕士 23,000·博士 32,000·语言生 15,000 元/年·住宿 2,600 元/年以内·保险 800 元·推荐书 2 封·面试视频·湖南‘一带一路’·入学·国际中文教师奖学金）",
      en="Hunan University of Chinese Medicine 2027 International Students (deadline 15 June 2027 · bachelor's, master's, PhD and language students · 11 five-year and 18 four-year bachelor's majors · master's and PhD 3 years · one PhD major taught in English · HSK Level 4 (valid 2 years) · bachelor's aged 18–30, senior high school · tuition bachelor's 20,000, master's 23,000, PhD 32,000, language students 15,000 RMB a year · accommodation up to 2,600 RMB a year · insurance 800 RMB · two recommendation letters · interview video · Hunan Belt and Road, entrance and International Chinese Language Teacher scholarships)",
      ko_note="학부·석·박·어학생 <b>2027-06-15 截止</b> · <b>학부 5년제 11개(중의학·침구추나학 등)·4년제 18개</b>·석·박 3년·박사 중약학 1개 영어 수업 · <b>HSK 4급</b>(2년 유효)·학부 18~30세·고졸 · 학비 <b>학부 20,000·석 23,000·박 32,000·어학 15,000위안/년</b>·숙박 2,600위안 이하·보험 800위안 · 추천서 2통(석·박)·면접 영상·무범죄 6개월·체검표 6개월",
      zh_note="本科·硕士·博士·语言生 <b>2027-06-15 截止</b> · <b>本科 5 年制 11 个（中医学·针灸推拿学等）·4 年制 18 个</b>·硕士·博士 3 年·博士中药学 1 个英文授课 · <b>HSK 4 级</b>（2 年有效）·本科 18~30 周岁·高中毕业 · 学费 <b>本科 20,000·硕士 23,000·博士 32,000·语言生 15,000 元/年</b>·住宿 2,600 元以内·保险 800 元 · 推荐书 2 封（硕博）·面试视频·无犯罪 6 个月·体检表 6 个月",
      en_note="Bachelor's, master's, PhD and language students · <b>deadline 15 June 2027</b> · <b>11 five-year (Chinese Medicine, Acupuncture and Tuina and others) and 18 four-year bachelor's majors</b>, master's and PhD 3 years, one PhD major in English · <b>HSK Level 4</b> (valid 2 years) · bachelor's aged 18–30, senior high school · tuition <b>bachelor's 20,000, master's 23,000, PhD 32,000, language students 15,000 RMB a year</b>, accommodation up to 2,600 RMB, insurance 800 RMB · two recommendation letters (graduate), interview video, non-criminal record 6 months, medical check 6 months"),
]

# 마감일이 카페 글에 없는 1곳 (V6Iw/149 저장과학기술대 2027 국제학생 석사)
U = dict(slug="zust-master-2027", cafe=149,
         ko_rot="저장과학기술대 2027 국제학생 석사", zh_rot="浙江科技大学 2027 国际学生硕士", en_rot="Zhejiang University of Science and Technology 2027 International Master's",
         ko="저장과학기술대 2027 국제학생 석사(영어 수업 13개 전공·중국어 수업 5개 전공·수업은 항저우 샤오허산 캠퍼스·학제 2.5~3년·영어 수업 학비 연 25,000위안·중국어 수업 연 21,000위안·35세 이하·학사 학위·IELTS 6.0/TOEFL iBT 85·HSK 5급 180·신청비 400위안·좌석비 3,000위안·보험 연 1,000위안·기숙사 월 600위안·마감일은 모집요강에 없음·국제교육학원 안내)",
         zh="浙江科技大学 2027 年国际学生硕士（英语授课 13 个专业·中文授课 5 个专业·小和山校区·学制 2.5~3 年·英语授课学费 25,000 元/年·中文授课 21,000 元/年·35 周岁以下·学士学位·IELTS 6.0/TOEFL iBT 85·HSK 5 级 180·报名费 400 元·座位费 3,000 元·保险 1,000 元/年·宿舍 600 元/月·简章未列申请截止日期·按国际教育学院通知）",
         en="Zhejiang University of Science and Technology 2027 International Master's Programmes (13 English-taught and 5 Chinese-taught majors · Xiaoheshan campus, Hangzhou · 2.5–3 years · tuition 25,000 RMB a year English-taught, 21,000 RMB Chinese-taught · aged 35 or under · bachelor's degree · IELTS 6.0/TOEFL iBT 85 · HSK Level 5 with 180 · application fee 400 RMB · seat fee 3,000 RMB · insurance 1,000 RMB a year · dormitory 600 RMB a month · no application deadline in the guide · follow the College of International Education notices)",
         ko_note="석사·<b>영어 13개·중국어 5개 전공</b>·항저우 샤오허산 캠퍼스 · <b>마감일 미정</b>(모집요강에 없음·국제교육학원 안내) · 학제 2.5~3년 · <b>35세 이하·학사</b> · IELTS 6.0/TOEFL iBT 85 또는 <b>HSK 5급 180</b> · 학비 <b>영어 25,000·중국어 21,000위안/년</b>·신청비 400·좌석비 3,000·보험 1,000위안·기숙사 월 600위안",
         zh_note="硕士·<b>英文 13·中文 5 个专业</b>·杭州小和山校区 · <b>截止日期未公布</b>（简章未列·按国际教育学院通知） · 学制 2.5~3 年 · <b>35 周岁以下·学士</b> · IELTS 6.0/TOEFL iBT 85 或 <b>HSK 5 级 180</b> · 学费 <b>英文 25,000·中文 21,000 元/年</b>·报名费 400·座位费 3,000·保险 1,000 元·宿舍 600 元/月",
         en_note="Master's · <b>13 English-taught and 5 Chinese-taught majors</b> · Xiaoheshan campus, Hangzhou · <b>deadline not stated</b> (not in the guide; follow College of International Education notices) · 2.5–3 years · <b>aged 35 or under, bachelor's</b> · IELTS 6.0/TOEFL iBT 85 or <b>HSK Level 5 with 180</b> · tuition <b>English-taught 25,000, Chinese-taught 21,000 RMB a year</b>, application fee 400, seat fee 3,000, insurance 1,000 RMB, dormitory 600 RMB a month")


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
    txt = '\n'.join(lines)
    dated = [s for s in S]
    todo = [s for s in S if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    todo_u = [] if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % U['cafe']) in txt else [U]
    print('ko todo', len(todo), 'undated', len(todo_u))
    if todo or todo_u:
        rot = []
        for s in todo:
            rot += [
                '      <a class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">' % s['cafe'],
                '        <span class="dd" data-date="%s"></span>' % s['date'],
                '        <span class="rot-t">%s 마감 · %s</span>' % (esc_text(s['ko_rot']), esc_text(s['ko_date'])),
                '      </a>',
            ]
        if rot:
            insert_after_last_anchor(lines, 'class="rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/', rot)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    todo_u = [] if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % U['cafe']) in txt else [U]
    print('ko eyebrow todo', len(todo), len(todo_u))
    if todo or todo_u:
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    todo_u = [] if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % U['cafe']) in txt else [U]
    print('ko cc todo', len(todo), len(todo_u))
    if todo or todo_u:
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    # table rows
    rows = []
    for s in S:
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
            '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
            '          </tr>',
        ]
    rows += [
        '<tr>',
        '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (U['cafe'], esc_attr(U['ko_rot']), esc_text(U['ko_rot'])),
        '            <td class="date" data-label="가장 먼저 닫히는 문"><b>마감일 미정</b></td>',
        '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
        '            <td class="note" data-label="비고">%s</td>' % U['ko_note'],
        '          </tr>',
    ]
    todo_rows = [r for r in rows if ('V6Iw/%d"' % 145) not in txt]
    ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
    lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- zh ----------
    path = os.path.join(ROOT, 'zh', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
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
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [] if ('<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html"' % U['slug']) in txt else [U]
    if todo or todo_u:
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [] if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % U['slug']) in txt else [U]
    if todo or todo_u:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    rows = []
    for s in S:
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
            '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
            '          </tr>',
        ]
    rows += [
        '<tr>',
        '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (U['slug'], esc_text(U['zh_rot'])),
        '            <td class="date" data-label="最早截止的一轮"><b>截止日期未公布</b></td>',
        '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
        '            <td class="note" data-label="备注">%s</td>' % U['zh_note'],
        '          </tr>',
    ]
    ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
    lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- en ----------
    path = os.path.join(ROOT, 'en', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in S if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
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
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [] if ('<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html"' % U['slug']) in txt else [U]
    if todo or todo_u:
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    todo_u = [] if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % U['slug']) in txt else [U]
    if todo or todo_u:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo + todo_u]
        insert_after_last_line_with(lines, needle, block)
    rows = []
    for s in S:
        y, m, d = s['date'].split('-')
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
            '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
            '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
            '          </tr>',
        ]
    rows += [
        '<tr>',
        '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (U['slug'], esc_text(U['en_rot'])),
        '            <td class="date" data-label="First round to close"><b>Deadline not stated</b></td>',
        '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
        '            <td class="note" data-label="Notes">%s</td>' % U['en_note'],
        '          </tr>',
    ]
    ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
    lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    slugs = {it.get('slug') for it in d['items']}
    short = {
        'cupl-language-2027-spring': ('중국정법대 중국어 연수', '中国政法大学 汉语进修', 'China University of Political Science and Law Chinese Language'),
        'caa-phd-2027': ('중국미술학원 박사', '中国美术学院 博士', 'China Academy of Art PhD'),
        'nufe-grad-2027': ('남경재경대 석·박사', '南京财经大学 硕博', 'Nanjing University of Finance and Economics Master and PhD'),
        'hnucm-intl-2027': ('호남중의약대 국제학생', '湖南中医药大学 国际学生', 'Hunan University of Chinese Medicine International Students'),
    }
    add = []
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = short[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-26d'
        d['updated'] = '2026-12-26 21:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
