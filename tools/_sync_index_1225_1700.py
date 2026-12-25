# -*- coding: utf-8 -*-
"""2026-12-25 17:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/107~111) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(장학금 카드), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="fzu-csc-2027", cafe=109, date="2027-01-30",
      ko_rot="푸저우대 2027 CSC 고수평", zh_rot="福州大学 2027 CSC 高水平", en_rot="Fuzhou University 2027 CSC High-Level",
      ko_date="2027년 1월 30일", zh_date="2027年1月30日", en_date="30 January 2027",
      ko="푸저우대 2027 중국정부장학금 고수평(2027-01-30 마감·기관 10386·B류·서류 A4 2부 우편 + CSC 시스템 두 곳·석 3년·박 4년·중문 HSK 5급 180 / 영문 TOEFL 80·IELTS 6.0·석 30·박 35세 이하(2027-09-01 기준)·학비·기숙사·보험 학교 부담·월 3,000/3,500위안·면제 신청비·추천서 2통·학습연구계획 1,000자·여권 2027-12-30 이후·외국인 입학·본교 학부·석사 졸업자)",
      zh="福州大学 2027 年中国政府奖学金高水平研究生（2027-01-30 截止·机构代码 10386·B 类·纸质材料 A4 两份邮寄 + CSC 系统两处·硕士 3 年·博士 4 年·中文 HSK 5 级 180 / 英文 TOEFL 80·IELTS 6.0·硕士 30·博士 35 周岁以下（2027-09-01 基准）·学费·住宿费·保险费学校支付·硕士 3,000·博士 3,500 元/月·免报名费·推荐信 2 封·学习研究计划 1,000 字·护照 2027-12-30 之后）",
      en="Fuzhou University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 30 January 2027 · agency code 10386 · Type B · two A4 paper sets by post plus the CSC system · master's 3 years, PhD 4 years · Chinese HSK Level 5 at 180 / English TOEFL 80, IELTS 6.0 · master's under 30, PhD under 35 (as of 1 September 2027) · tuition, accommodation and insurance paid · stipend 3,000 / 3,500 RMB a month · no application fee · two recommendation letters · study plan 1,000+ characters · passport after 30 December 2027)",
      ko_note="CSC 고수평(B) <b>2027-01-30 截止</b>(서류 A4 2부 우편 + CSC) · 기관 <b>10386</b> · 석 3년·박 4년 · 중문 HSK 5급 180 / 영문 TOEFL 80·IELTS 6.0 · 석 30·박 35세 이하(2027-09-01) · 학비·기숙사·보험 학교 부담·월 3,000/3,500위안 · <b>면제 신청비</b>·추천서 2통·연구계획 1,000자 · 여권 2027-12-30 이후 · 전체 접수 2027-04-30",
      zh_note="CSC 高水平（B 类）<b>2027-01-30 截止</b>（纸质 A4 两份邮寄 + CSC 系统）· 机构 <b>10386</b> · 硕士 3 年·博士 4 年 · 中文 HSK 5 级 180 / 英文 TOEFL 80·IELTS 6.0 · 硕士 30·博士 35 周岁以下（2027-09-01）· 学费·住宿费·保险费学校支付·硕士 3,000·博士 3,500 元/月 · <b>免报名费</b>·推荐信 2 封·学习研究计划 1,000 字 · 护照 2027-12-30 之后 · 全部申请 2027-04-30",
      en_note="CSC High-Level (Type B) <b>deadline 30 January 2027</b> (two A4 paper sets by post + CSC system) · agency <b>10386</b> · master's 3 years, PhD 4 years · Chinese HSK Level 5 at 180 / English TOEFL 80, IELTS 6.0 · master's under 30, PhD under 35 (as of 1 September 2027) · tuition, accommodation and insurance paid, stipend 3,000 / 3,500 RMB a month · <b>no application fee</b>, two recommendation letters, study plan 1,000+ characters · passport after 30 December 2027 · all applications close 30 April 2027"),
 dict(slug="shou-csc-2027", cafe=108, date="2027-02-01",
      ko_rot="상하이해양대 2027 CSC 고수평", zh_rot="上海海洋大学 2027 CSC 高水平", en_rot="Shanghai Ocean University 2027 CSC High-Level",
      ko_date="2027년 2월 1일", zh_date="2027年2月1日", en_date="1 February 2027",
      ko="상하이해양대 2027 중국정부장학금 고수평(2027-02-01 마감·기관 10264·B류·학교 시스템 gjxssqxt.cn + CSC 시스템 두 곳·신청비 400위안(불환)·석 3년·박 4년·석 9·박 7 전공·영문 IELTS 6.0·TOEFL 80 / 중문 HSK 5급 180·석 30·박 35세 이하·GPA 3.0·박사 SCI 1편·전액: 학비·2인실·월 3,000/3,500위안·보험·지도교사 수락+서명 연구계획 필수·추천서 2통·자기소개 영상 3분·여권 2028-03-01 이후)",
      zh="上海海洋大学 2027 年中国政府奖学金高水平研究生（2027-02-01 截止·机构代码 10264·B 类·学校系统 gjxssqxt.cn + CSC 系统两处·申请费 400 元（不退）·硕士 3 年·博士 4 年·硕士 9·博士 7 个专业·英文 IELTS 6.0·TOEFL 80 / 中文 HSK 5 级 180·硕士 30·博士 35 周岁以下·GPA 3.0·博士 SCI 论文 1 篇·全额：学费·双人间·硕士 3,000·博士 3,500 元/月·保险·导师同意 + 导师签字研究计划必交·推荐信 2 封·自我介绍视频 3 分钟·护照 2028-03-01 之后）",
      en="Shanghai Ocean University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 February 2027 · agency code 10264 · Type B · SHOU system gjxssqxt.cn plus the CSC system · 400 RMB application fee, non-refundable · master's 3 years, PhD 4 years · 9 master's and 7 PhD programmes · English IELTS 6.0, TOEFL 80 / Chinese HSK Level 5 at 180 · master's under 30, PhD under 35 · GPA 3.0 · PhD applicants need one SCI paper · full scholarship: tuition, double room, stipend 3,000 / 3,500 RMB a month, insurance · supervisor consent and a supervisor-signed research proposal required · two recommendation letters · 3-minute self-introduction video · passport after 1 March 2028)",
      ko_note="CSC 고수평(B) <b>2027-02-01 截止</b> · 기관 <b>10264</b> · <b>gjxssqxt.cn + CSC 두 곳</b> · <b>신청비 400위안(불환)</b> · 석 3년·박 4년 · 석 9·박 7 전공 · IELTS 6.0·TOEFL 80 / HSK 5급 180 · 석 30·박 35세 이하·GPA 3.0 · 학비·2인실·월 3,000/3,500위안·보험 · <b>지도교사 수락 + 서명 연구계획</b>·추천서 2통·자기소개 영상 3분 · 여권 2028-03-01 이후",
      zh_note="CSC 高水平（B 类）<b>2027-02-01 截止</b> · 机构 <b>10264</b> · <b>gjxssqxt.cn + CSC 系统两处</b> · <b>申请费 400 元（不退）</b> · 硕士 3 年·博士 4 年 · 硕士 9·博士 7 个专业 · IELTS 6.0·TOEFL 80 / HSK 5 级 180 · 硕士 30·博士 35 周岁以下·GPA 3.0 · 学费·双人间·硕士 3,000·博士 3,500 元/月·保险 · <b>导师同意 + 导师签字研究计划</b>·推荐信 2 封·自我介绍视频 3 分钟 · 护照 2028-03-01 之后",
      en_note="CSC High-Level (Type B) <b>deadline 1 February 2027</b> · agency <b>10264</b> · <b>gjxssqxt.cn plus the CSC system</b> · <b>400 RMB application fee (non-refundable)</b> · master's 3 years, PhD 4 years · 9 master's and 7 PhD programmes · IELTS 6.0, TOEFL 80 / HSK Level 5 at 180 · master's under 30, PhD under 35, GPA 3.0 · tuition, double room, stipend 3,000 / 3,500 RMB a month, insurance · <b>supervisor consent and signed research proposal</b>, two recommendation letters, 3-minute self-introduction video · passport after 1 March 2028"),
 dict(slug="bjut-csc-2027", cafe=110, date="2027-02-28",
      ko_rot="북경공업대 2027 CSC 고수평", zh_rot="北京工业大学 2027 CSC 高水平", en_rot="Beijing University of Technology 2027 CSC High-Level",
      ko_date="2027년 2월", zh_date="2027年2月", en_date="February 2027",
      ko="북경공업대 2027 중국정부장학금 고수평(2026-11-15~2027년 2월·기관 10005·B류·bjut.17gz.org + CSC 시스템·신청비 500위안(송금만·불환)·석 3년·박 4년·중문 HSK 4급 / 영문 IELTS 6.5·TOEFL 85·TOEIC 750·Duolingo 110·석 18~35·박 40세 이하·학비·기숙사·월 3,000/3,500위안·보험·지도교사 수락서 필수·추천서 2통·연구계획 1,000단어·여권 2027-09-30 이후)",
      zh="北京工业大学 2027 年中国政府奖学金高水平研究生（2026-11-15~2027 年 2 月·机构代码 10005·B 类·bjut.17gz.org + CSC 系统·报名费 500 元（仅限汇款·不退）·硕士 3 年·博士 4 年·中文 HSK 4 级 / 英文 IELTS 6.5·TOEFL 85·TOEIC 750·Duolingo 110·硕士 18~35·博士 40 周岁以下·学费·住宿费·硕士 3,000·博士 3,500 元/月·保险·导师接收函必交·推荐信 2 封·研究计划 1,000 词·护照 2027-09-30 之后）",
      en="Beijing University of Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (15 November 2026 to February 2027 · agency code 10005 · Type B · bjut.17gz.org plus the CSC system · 500 RMB application fee, remittance only, non-refundable · master's 3 years, PhD 4 years · Chinese HSK Level 4 / English IELTS 6.5, TOEFL 85, TOEIC 750, Duolingo 110 · master's 18-35, PhD under 40 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · supervisor acceptance letter required · two reference letters · study plan 1,000+ words · passport after 30 September 2027)",
      ko_note="CSC 고수평(B) <b>2026-11-15~2027년 2월</b>(요강은 월까지만 표기·<b>정확한 마감일은 온라인 지원 시스템 공지 확인</b>) · 기관 <b>10005</b> · <b>bjut.17gz.org + CSC 두 곳</b> · <b>신청비 500위안(송금만·불환)</b> · 석 3년·박 4년 · HSK 4급 / IELTS 6.5·TOEFL 85·TOEIC 750·Duolingo 110 · 석 18~35·박 40세 이하 · <b>지도교사 수락서 필수</b>·추천서 2통·연구계획 1,000단어 · 여권 2027-09-30 이후 · 베이징시 장학금 2027-05-31",
      zh_note="CSC 高水平（B 类）<b>2026-11-15~2027 年 2 月</b>（简章仅标注月份，<b>确切截止日以在线申请系统公告为准</b>）· 机构 <b>10005</b> · <b>bjut.17gz.org + CSC 系统两处</b> · <b>报名费 500 元（仅限汇款·不退）</b> · 硕士 3 年·博士 4 年 · HSK 4 级 / IELTS 6.5·TOEFL 85·TOEIC 750·Duolingo 110 · 硕士 18~35·博士 40 周岁以下 · <b>导师接收函必交</b>·推荐信 2 封·研究计划 1,000 词 · 护照 2027-09-30 之后 · 北京市政府奖学金 2027-05-31",
      en_note="CSC High-Level (Type B) <b>15 November 2026 to February 2027</b> (the prospectus prints the month only — <b>check the online system for the exact closing date</b>) · agency <b>10005</b> · <b>bjut.17gz.org plus the CSC system</b> · <b>500 RMB application fee (remittance only, non-refundable)</b> · master's 3 years, PhD 4 years · HSK Level 4 / IELTS 6.5, TOEFL 85, TOEIC 750, Duolingo 110 · master's 18-35, PhD under 40 · <b>supervisor acceptance letter required</b>, two reference letters, study plan 1,000+ words · passport after 30 September 2027 · Beijing Government Scholarship 31 May 2027"),
 dict(slug="cugb-csc-2027", cafe=111, date="2027-03-15",
      ko_rot="중국지질대(베이징) 2027 CSC 고수평", zh_rot="中国地质大学（北京） 2027 CSC 高水平", en_rot="China University of Geosciences (Beijing) 2027 CSC High-Level",
      ko_date="2027년 3월 15일", zh_date="2027年3月15日", en_date="15 March 2027",
      ko="중국지질대(베이징) 2027 중국정부장학금 고수평(2027-03-15 마감·자비 06-30·기관 11415·B류·cugb.17gz.org + CSC 시스템 두 곳·학부 25·석사 35·박사 40세 이하·중문 HSK 4급 / 영문 상응 영어 증명·석 3년·박 4년·전액: 학비·숙소·보험 800위안/년·월 2,500/3,000/3,500위안·학습연구계획 1,000자(석 2,000·박 2,500 권장)·추천서 2통·자비 등록비 500위안·일부 전공 슝안 캠퍼스)",
      zh="中国地质大学（北京） 2027 年中国政府奖学金高水平研究生（2027-03-15 截止·自费 06-30·机构代码 11415·B 类·cugb.17gz.org + CSC 系统两处·本科 25·硕士 35·博士 40 周岁以下·中文 HSK 4 级 / 英文相应英语证书·硕士 3 年·博士 4 年·全额：学费·住宿·保险 800 元/年·本科 2,500·硕士 3,000·博士 3,500 元/月·学习研究计划 1,000 字（硕士 2,000·博士 2,500 建议）·推荐信 2 封·自费报名费 500 元·部分专业雄安校区）",
      en="China University of Geosciences (Beijing) 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 15 March 2027 · self-funded 30 June · agency code 11415 · Type B · cugb.17gz.org plus the CSC system · bachelor's under 25, master's under 35, PhD under 40 · Chinese HSK Level 4 / English: corresponding certificate · master's 3 years, PhD 4 years · full scholarship: tuition, accommodation, insurance 800 RMB a year, stipend 2,500 / 3,000 / 3,500 RMB a month · study plan 1,000+ characters (master's 2,000, PhD 2,500 advised) · two recommendation letters · self-funded application fee 500 RMB · some programmes at the Xiong'an campus)",
      ko_note="CSC 고수평(B) <b>2027-03-15 截止</b> · 기관 <b>11415</b> · <b>cugb.17gz.org + CSC 두 곳</b> · 학부 25·석 35·박 40세 이하 · HSK 4급 / 영어 상응 증명 · 석 3년·박 4년 · 학비·숙소·보험 800위안/년·월 2,500/3,000/3,500위안 · 학습연구계획 1,000자(석 2,000·박 2,500 권장)·추천서 2통 · <b>일부 전공은 슝안 캠퍼스</b> · 자비 06-30·등록비 500위안",
      zh_note="CSC 高水平（B 类）<b>2027-03-15 截止</b> · 机构 <b>11415</b> · <b>cugb.17gz.org + CSC 系统两处</b> · 本科 25·硕士 35·博士 40 周岁以下 · HSK 4 级 / 英文相应证书 · 硕士 3 年·博士 4 年 · 学费·住宿·保险 800 元/年·本科 2,500·硕士 3,000·博士 3,500 元/月 · 学习研究计划 1,000 字（硕士 2,000·博士 2,500 建议）·推荐信 2 封 · <b>部分专业在雄安校区</b> · 自费 06-30·报名费 500 元",
      en_note="CSC High-Level (Type B) <b>deadline 15 March 2027</b> · agency <b>11415</b> · <b>cugb.17gz.org plus the CSC system</b> · bachelor's under 25, master's under 35, PhD under 40 · HSK Level 4 / English: corresponding certificate · master's 3 years, PhD 4 years · tuition, accommodation, insurance 800 RMB a year, stipend 2,500 / 3,000 / 3,500 RMB a month · study plan 1,000+ characters (master's 2,000, PhD 2,500 advised), two recommendation letters · <b>some programmes at the Xiong'an campus</b> · self-funded 30 June, 500 RMB fee"),
 dict(slug="ahnu-csc-2027", cafe=107, date="2027-03-20",
      ko_rot="안후이사범대 2027 CSC 고수평", zh_rot="安徽师范大学 2027 CSC 高水平", en_rot="Anhui Normal University 2027 CSC High-Level",
      ko_date="2027년 3월 20일", zh_date="2027年3月20日", en_date="20 March 2027",
      ko="안후이사범대 2027 중국정부장학금 고수평(2027-03-20 마감·기관 10370·B류·학교 시스템 ciezs.ahnu.edu.cn + CSC 시스템 두 곳·석·박·만 18세 이상·학사·석사·면제 학비·기숙사·월 3,000/3,500위안·보험 면제·HSK 점수 기준 없음·일부 영문 학위 HSK 면제·지도교사 수신함 필수·추천서 2통·연구계획 1통·온라인 면접)",
      zh="安徽师范大学 2027 年中国政府奖学金高水平研究生（2027-03-20 截止·机构代码 10370·B 类·安徽师范大学报名系统 ciezs.ahnu.edu.cn + CSC 系统两处·硕士·博士·年满 18 周岁·学士·硕士·免学费·住宿费·硕士 3,000·博士 3,500 元/月·免保险·不设 HSK 分数线·部分英文授课专业不要求 HSK·导师接收函必交·推荐信 2 封·研究计划 1 份·线上面试）",
      en="Anhui Normal University 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 20 March 2027 · agency code 10370 · Type B · AHNU system ciezs.ahnu.edu.cn plus the CSC system · master's and PhD · at least 18 · bachelor's or master's · tuition and accommodation waived · stipend 3,000 / 3,500 RMB a month · insurance waived · no HSK score threshold · some English-taught programmes need no HSK · supervisor acceptance letter required · two recommendation letters · one research plan · online interview)",
      ko_note="CSC 고수평(B) <b>2027-03-20 截止</b> · 기관 <b>10370</b> · <b>ciezs.ahnu.edu.cn + CSC 두 곳</b> · 석·박·만 18세 이상 · 면제 학비·기숙사·월 3,000/3,500위안·보험 면제 · HSK 점수 기준 없음(일부 영문 학위 HSK 면제) · <b>지도교사 수신함 필수</b>·추천서 2통·연구계획 1통 · 온라인 면접",
      zh_note="CSC 高水平（B 类）<b>2027-03-20 截止</b> · 机构 <b>10370</b> · <b>ciezs.ahnu.edu.cn + CSC 系统两处</b> · 硕士·博士·年满 18 周岁 · 免学费·住宿费·硕士 3,000·博士 3,500 元/月·免保险 · 不设 HSK 分数线（部分英文授课专业不要求 HSK）· <b>导师接收函必交</b>·推荐信 2 封·研究计划 1 份 · 线上面试",
      en_note="CSC High-Level (Type B) <b>deadline 20 March 2027</b> · agency <b>10370</b> · <b>ciezs.ahnu.edu.cn plus the CSC system</b> · master's and PhD, at least 18 · tuition and accommodation waived, stipend 3,000 / 3,500 RMB a month, insurance waived · no HSK score threshold (some English-taught programmes need no HSK) · <b>supervisor acceptance letter required</b>, two recommendation letters, one research plan · online interview"),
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
        'fzu-csc-2027': ('푸저우대 CSC 고수평', '福州大学 CSC 高水平', 'Fuzhou University CSC High-Level'),
        'shou-csc-2027': ('상하이해양대 CSC 고수평', '上海海洋大学 CSC 高水平', 'Shanghai Ocean University CSC High-Level'),
        'bjut-csc-2027': ('북경공업대 CSC 고수평', '北京工业大学 CSC 高水平', 'Beijing University of Technology CSC High-Level'),
        'cugb-csc-2027': ('중국지질대(베이징) CSC 고수평', '中国地质大学（北京） CSC 高水平', 'China University of Geosciences (Beijing) CSC High-Level'),
        'ahnu-csc-2027': ('안후이사범대 CSC 고수평', '安徽师范大学 CSC 高水平', 'Anhui Normal University CSC High-Level'),
    }
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = short[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-25c'
        d['updated'] = '2026-12-25 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
