# -*- coding: utf-8 -*-
"""2026-12-31 09:00 동기화 — 3개 언어 첫 화면에 신규 4곳(카페 V6Iw/288~291) 반영.

· 288 北京科技大学 2027 汉语进修·预科 → ustb-language-2027 (course, 2027-06-30)
· 289 北京化工大学 2027 汉语项目 → buct-language-2027 (course, 2027-01-31)
· 290 北京体育大学 2027 CSC 高水平 → bsu-csc-2027 (scholarship, 2027-02-21)
· 291 浙江大学 2027 汉语言进修 → zju-language-2027 (course, 2027-05-15)

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 4건을 더해 version 을 2026-12-31c 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)


S = [
    dict(slug="buct-language-2027", cafe=289, order=153, date="2027-01-31",
         ko_rot="베이징화공대 2027 중국어 연수", zh_rot="北京化工大学 2027 年汉语项目", en_rot="Beijing University of Chemical Technology 2027 Chinese Language Programme",
         ko_date="2027년 1월 31일", zh_date="2027年1月31日", en_date="31 January 2027",
         ko="베이징화공대학교 2027 중국어 연수(비학위·국제교육학원·2027-01-31 봄 마감·가을 2027-07-31·2027-03·09 개강·학년제 2학기·학기 16~18주·주 20교시(45분)·초급·중급·고급 3개 반·면접+분반시험·재학생 무료 HSK 훈련·서예·태극권·경극 문화체험·학비 연 20,000위안·등록비 500위안·보험 800위안/년·창핑캠퍼스 2인실 21,600위안/년·2027-01-01 기준 만 18~50세·고졸 이상·서류 6종·온라인 신청→등록비→온라인 면접→학비→입학·국제중문교사장학금 3월 1일~5월 15일·211·쌍일류·1958년·화학공학与技术 쌍일류)",
         zh="北京化工大学 2027 年汉语项目（非学位·国际教育学院·2027-01-31 春季截止·秋季 2027-07-31·2027-03·09 开学·学年制 2 学期·每学期 16~18 周·每周 20 教时（45 分钟）·初级·中级·高级 3 个班·面试+分班考试·在校生免费 HSK 训练·书法·太极拳·京剧文化体验·学费 20,000 元/学年·报名费 500 元·保险费 800 元/年·昌平校区双人间 21,600 元/学年·2027-01-01 为准 18~50 周岁·高中毕业以上·材料 6 项·在线申请→报名费→在线面试→学费→入学·国际中文教师奖学金 3 月 1 日~5 月 15 日·211·双一流·1958 年·化学工程与技术双一流）",
         en="Beijing University of Chemical Technology 2027 Chinese Language Programme (non-degree · International Education College · spring closes 31 January 2027 · autumn 31 July 2027 · starts March and September 2027 · academic-year system, two semesters · 16–18 weeks a semester · 20 periods a week of 45 minutes · three classes, elementary to advanced · interview and placement test · free HSK training for enrolled students · calligraphy, tai chi and Peking opera culture · tuition 20,000 RMB a year · application fee 500 RMB · insurance 800 RMB a year · Changping campus twin room 21,600 RMB a year · aged 18–50 as of 1 January 2027 · high school or above · 6 documents · apply online → fee → online interview → tuition → enrol · International Chinese Language Teachers Scholarship 1 March to 15 May · 211 · Double First-Class · founded 1958 · Chemical Engineering and Technology Double First-Class discipline)",
         ko_note="<b>2027-01-31 봄 마감</b>(가을 2027-07-31) · 2027-03·09 개강 · 211·쌍일류 · <b>주 20교시</b>·16~18주·초급~고급 3개 반·재학생 무료 HSK 훈련 · <b>학비 20,000위안/년</b>·등록비 500위안·보험 800위안/년·창핑 2인실 21,600위안/년 · <b>만 18~50세</b>·고졸 이상 · 서류 6종 · 국제중문교사장학금 3-01~5-15",
         zh_note="<b>2027-01-31 春季截止</b>（秋季 2027-07-31）· 2027-03·09 开学 · 211·双一流 · <b>每周 20 教时</b>·16~18 周·初级~高级 3 个班·在校生免费 HSK 训练 · <b>学费 20,000 元/学年</b>·报名费 500 元·保险费 800 元/年·昌平双人间 21,600 元/学年 · <b>18~50 周岁</b>·高中毕业以上 · 材料 6 项 · 国际中文教师奖学金 3-01~5-15",
         en_note="<b>Spring closes 31 Jan 2027</b> (autumn 31 Jul 2027) · starts Mar and Sep 2027 · 211 · Double First-Class · <b>20 periods a week</b>, 16–18 weeks, three classes, free HSK training · <b>tuition 20,000 RMB a year</b>, application fee 500 RMB, insurance 800 RMB a year, Changping twin room 21,600 RMB a year · <b>aged 18–50</b>, high school or above · 6 documents · International Chinese Language Teachers Scholarship 1 Mar–15 May"),
    dict(slug="bsu-csc-2027", cafe=290, order=189, date="2027-02-21",
         ko_rot="북경체육대 2027 CSC 고수평", zh_rot="北京体育大学 2027 年 CSC 高水平", en_rot="Beijing Sport University 2027 CSC High-Level Graduate",
         ko_date="2027년 2월 21일", zh_date="2027年2月21日", en_date="21 February 2027",
         ko="북경체육대학교 2027 중국정부장학금 고수평(Type B·기관번호 10043·2027-02-21 학교 지원 마감·2027년 9월 입학·석사 12개·박사 7개 전공·전 과정 중국어 수업·석사 3년(국제중문교육 2년)·박사 4년·석사 만 35·박사 만 40세 이하·HSK 5급(중국 대학 중문 수업 학위 면제)·학비·기숙(또는 숙소 보조)·생활비(석 월 3,000·박 월 3,500위안)·종합의료보험·매년 연도 심사·자비 석 30,000·박 40,000위안/년·자비 2026-11-15~2027-06-01·서류 11종·중문 연구계획 석 800·박 1,500자·추천서 2통·체검·무범죄 6개월·학교 온라인 지원→면접→예비입학허가→CSC 시스템·국가체육총국 직속·211·쌍일류)",
         zh="北京体育大学 2027 年中国政府奖学金高水平（Type B·机构编号 10043·2027-02-21 学校申请截止·2027 年 9 月入学·硕士 12 个·博士 7 个专业·全部中文授课·硕士 3 年（国际中文教育 2 年）·博士 4 年·硕士 35·博士 40 周岁以下·HSK 5 级（中国高校中文授课学位免）·学费·宿舍（或住宿补助）·生活费（硕士月 3,000·博士月 3,500）·综合医疗保险·每年年度评审·自费硕士 30,000·博士 40,000 元/年·自费 2026-11-15~2027-06-01·材料 11 项·中文研究计划硕士 800·博士 1,500 字·推荐信 2 封·体检·无犯罪 6 个月·学校在线申请→面试→预录取→CSC 系统·国家体育总局直属·211·双一流）",
         en="Beijing Sport University 2027 Chinese Government Scholarship High-Level (Type B · agency number 10043 · university application closes 21 February 2027 · entry September 2027 · 12 master's and 7 PhD majors · all Chinese-taught · master's 3 years (International Chinese Language Education 2 years), PhD 4 years · master's under 35, PhD under 40 · HSK Level 5 (waived for a Chinese-taught degree from a Chinese university) · tuition, accommodation or housing subsidy, stipend (master's 3,000, PhD 3,500 RMB a month), comprehensive medical insurance · annual review · self-funded master's 30,000, PhD 40,000 RMB a year · self-funded 15 Nov 2026–1 Jun 2027 · 11 documents · Chinese research plan 800 / 1,500 characters · two recommendation letters · medical form and non-criminal record 6 months · university online application → interview → pre-admission → CSC system · under the General Administration of Sport · 211 · Double First-Class)",
         ko_note="<b>2027-02-21 마감</b>·Type B·기관번호 <b>10043</b>·2027-09 입학 · <b>석사 12·박사 7 전공·전 과정 중국어</b> · <b>석사 35·박사 40세 이하</b>·<b>HSK 5급</b> · 학비·기숙·생활비(석 3,000·박 3,500위안/월)·보험 전액 · 자비 석 30,000·박 40,000위안/년(자비 6-01까지) · 서류 11종·중문 연구계획(석 800·박 1,500자)·추천서 2통 · 학교 지원→면접→예비허가→CSC",
         zh_note="<b>2027-02-21 截止</b>·Type B·机构编号 <b>10043</b>·2027-09 入学 · <b>硕士 12·博士 7 个专业·全部中文授课</b> · <b>硕士 35·博士 40 周岁以下</b>·<b>HSK 5 级</b> · 学费·宿舍·生活费（硕士 3,000·博士 3,500 元/月）·保险全额 · 自费硕士 30,000·博士 40,000 元/年（自费 6-01 截止） · 材料 11 项·中文研究计划（硕士 800·博士 1,500 字）·推荐信 2 封 · 学校申请→面试→预录取→CSC",
         en_note="<b>Closes 21 Feb 2027</b> · Type B, agency number <b>10043</b>, entry Sep 2027 · <b>12 master's and 7 PhD majors, all Chinese-taught</b> · <b>master's under 35, PhD under 40</b>, <b>HSK Level 5</b> · tuition, accommodation, stipend (master's 3,000, PhD 3,500 RMB a month), insurance · self-funded master's 30,000, PhD 40,000 RMB a year (self-funded to 1 June) · 11 documents, Chinese research plan (800 / 1,500 characters), two recommendation letters · university application → interview → pre-admission → CSC"),
    dict(slug="zju-language-2027", cafe=291, order=154, date="2027-05-15",
         ko_rot="절강대 2027 중국어 연수", zh_rot="浙江大学 2027 年汉语言进修", en_rot="Zhejiang University 2027 Chinese Language Programme",
         ko_date="2027년 5월 15일", zh_date="2027年5月15日", en_date="15 May 2027",
         ko="절강대학교 2027 국제학생 한어언어 진수(비학위·국제교육학원·2027-04-15~05-15 가을(秋冬) 접수·2027-09 초~2028-01 중순·봄(春夏) 접수 2026-11-01~11-30 마감·학기 17~18주·주 18교시 필수+2~4교시 선택(1~2과목)·초급(1~3급)·중급(4~5급)·고급(6~7급)·온라인 수준 테스트·학비 9,000위안/학기·신청비 400위안 불환·보험 400위안/학기·만 18~65세·고졸 이상·HSK 없이 지원·서류 4종·여권 2028-03-01 이후·온라인 접수만·신청비→학비→정식 합격·전자 입학허가서·《来华确认表》·1급반 紫金港·2급 이상 玉泉 캠퍼스·1897 求是书院·985·쌍일류·항저우)",
         zh="浙江大学 2027 年国际学生汉语言进修生（非学历·国际教育学院·2027-04-15~05-15 秋冬申请·2027 年 9 月初~2028 年 1 月中旬·春夏申请 2026-11-01~11-30 已截止·学期 17~18 周·每周 18 教时必修+2~4 教时选修（1~2 门）·初级（1~3 级）·中级（4~5 级）·高级（6~7 级）·在线水平测试·学费 9,000 元/学期·申请费 400 元不退·保险费 400 元/学期·18~65 周岁·高中毕业以上·无 HSK 也可申请·材料 4 项·护照 2028-03-01 之后·只接受在线提交·申请费→学费→正式录取·电子入学许可·《来华确认表》·1 级班紫金港·2 级以上玉泉校区·1897 年求是书院·985·双一流·杭州）",
         en="Zhejiang University 2027 Chinese Language Trainee Programme (non-degree · College of International Education · autumn-winter applications 15 April to 15 May 2027 · early September 2027 to mid-January 2028 · spring-summer 1–30 November 2026 closed · 17–18 weeks a semester · 18 required plus 2–4 elective periods a week · elementary (levels 1–3), intermediate (4–5), advanced (6–7) · online level test · tuition 9,000 RMB a semester · 400 RMB application fee non-refundable · insurance 400 RMB a semester · aged 18–65 · high school or above · no HSK needed to apply · 4 documents · passport valid beyond 1 March 2028 · online submission only · fee → tuition → formal admission · electronic admission letter and confirmation form · level 1 at Zijingang campus, level 2 and above at Yuquan campus · Qiushi Academy 1897 · 985 · Double First-Class · Hangzhou)",
         ko_note="<b>2027-04-15~05-15 秋冬 접수</b>(봄 2026-11-30 마감) · 2027-09 초 개강 · 985·쌍일류 · <b>주 18교시 필수+2~4교시 선택</b>·17~18주·초급~고급 3단계 · <b>학비 9,000위안/학기</b>·신청비 400위안 불환·보험 400위안/학기 · <b>만 18~65세·HSK 없이 지원</b> · 서류 4종·여권 2028-03-01 이후 · 1급반 紫金港·2급 이상 玉泉 캠퍼스",
         zh_note="<b>2027-04-15~05-15 秋冬申请</b>（春夏 2026-11-30 截止）· 2027-09 初开课 · 985·双一流 · <b>每周 18 教时必修+2~4 教时选修</b>·17~18 周·初级~高级 3 个等级 · <b>学费 9,000 元/学期</b>·申请费 400 元不退·保险费 400 元/学期 · <b>18~65 周岁·无 HSK 也可申请</b> · 材料 4 项·护照 2028-03-01 之后 · 1 级班紫金港·2 级以上玉泉校区",
         en_note="<b>Autumn-winter applications 15 Apr–15 May 2027</b> (spring closed 30 Nov 2026) · starts early Sep 2027 · 985 · Double First-Class · <b>18 required + 2–4 elective periods a week</b>, 17–18 weeks, three levels · <b>tuition 9,000 RMB a semester</b>, application fee 400 RMB non-refundable, insurance 400 RMB a semester · <b>aged 18–65, no HSK needed</b> · 4 documents · passport beyond 1 March 2028 · level 1 at Zijingang, level 2+ at Yuquan campus"),
    dict(slug="ustb-language-2027", cafe=288, order=152, date="2027-06-30",
         ko_rot="북경과기대 2027 중국어 연수·예과", zh_rot="北京科技大学 2027 年汉语进修·预科", en_rot="USTB 2027 Chinese Language Training and Foundation",
         ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
         ko="북경과기대학교 2027 비학위 과정 — 한어연수·예과(211·쌍일류·교육부 직속·한어연수 1학기 8,320위안·1년 640시간·예과 1년 23,300위안·주 40시간 1,280시간·CSCA 시험 관련 과목·등록비 600위안 불환·보험 800위안/년·400위안/학기·2인실 1,500·4인실 750위안/월·한어연수 만 45세 이하·예과 만 34세 이하·초급·중급·고급 3단계·주 20시간·학기마다 교외 실천활동 2~3회·접수 기간 월 단위: 봄 2026-10~12 지남·가을·1년 2027-02~06·예과 2026-11~2027-06·예과 수료 후 14개 학원 40개 학부 전공 진학·서류 한어연수 7종·예과 5종·온라인 신청→등록비→심사→입학통지서·CSC Type A·국제중문교사·북경시 정부장학금)",
         zh="北京科技大学 2027 年非学位课程 — 汉语进修·预科（211·双一流·教育部直属·汉语进修 8,320 元/学期·1 年 640 学时·预科 1 年 23,300 元·每周 40 学时·1,280 学时·含 CSCA 考试相关科目·报名费 600 元不退·保险 800 元/年·400 元/学期·双人间 1,500·四人间 750 元/月·汉语进修 45 周岁以下·预科 34 周岁以下·初级·中级·高级 3 个等级·每周 20 学时·每学期校外实践 2~3 次·申请按月：春季 2026-10~12 已过·秋季·1 年 2027-02~06·预科 2026-11~2027-06·预科结业升入 14 个学院 40 个本科专业·材料 汉语进修 7 项·预科 5 项·在线申请→报名费→审核→入学通知书·CSC A 类·国际中文教师·北京市政府奖学金）",
         en="University of Science and Technology Beijing 2027 non-degree programmes — Chinese language training and foundation year (211 · Double First-Class · directly under the MOE · Chinese training 8,320 RMB a semester, 640 hours a year · foundation one year 23,300 RMB, 40 hours a week, 1,280 hours, CSCA-related subjects · application fee 600 RMB non-refundable · insurance 800 RMB a year, 400 a semester · twin room 1,500, four-bed room 750 RMB a month · Chinese training under 45, foundation under 34 · three levels, 20 hours a week · 2–3 off-campus activities a semester · applications by month: spring 2026-10 to 12 closed, autumn and one-year 2027-02 to 06, foundation 2026-11 to 2027-06 · foundation graduates enter 40 bachelor majors in 14 schools · 7 documents for Chinese training, 5 for foundation · apply online → fee → review → admission letter · CSC Type A, International Chinese Language Teachers and Beijing Municipal Government scholarships)",
         ko_note="<b>접수 월 단위</b>(원문에 날짜 없음) — 봄 2026-10~12 지남·가을·1년 2027-02~06·<b>예과 2026-11~2027-06</b> · 211·쌍일류 · <b>한어연수 8,320위안/학기</b>·주 20시간·초급~고급 · <b>예과 23,300위안/년</b>·주 40시간·CSCA 관련 과목→14개 학원 40개 전공 · 등록비 600위안 불환 · <b>45세·34세 이하</b> · 서류 7·5종",
         zh_note="<b>申请按月</b>（原文无具体日期）— 春季 2026-10~12 已过·秋季·1 年 2027-02~06·<b>预科 2026-11~2027-06</b> · 211·双一流 · <b>汉语进修 8,320 元/学期</b>·每周 20 学时·初级~高级 · <b>预科 23,300 元/年</b>·每周 40 学时·CSCA 相关科目→14 个学院 40 个专业 · 报名费 600 元不退 · <b>45·34 周岁以下</b> · 材料 7·5 项",
         en_note="<b>Applications by month</b> (no exact dates in the notice) — spring 2026-10 to 12 closed, autumn and one-year 2027-02 to 06, <b>foundation 2026-11 to 2027-06</b> · 211 · Double First-Class · <b>Chinese training 8,320 RMB a semester</b>, 20 hours a week, three levels · <b>foundation 23,300 RMB a year</b>, 40 hours a week, CSCA subjects → 40 majors in 14 schools · application fee 600 RMB non-refundable · <b>under 45 / under 34</b> · 7 and 5 documents"),
]

SHORT = {
    'buct-language-2027': ('베이징화공대 2027 중국어 연수', '北京化工大学 2027 年汉语项目', 'BUCT 2027 Chinese Language Programme'),
    'bsu-csc-2027': ('북경체육대 2027 CSC 고수평', '北京体育大学 2027 年 CSC 高水平', 'Beijing Sport University 2027 CSC High-Level Graduate'),
    'zju-language-2027': ('절강대 2027 중국어 연수', '浙江大学 2027 年汉语言进修', 'Zhejiang University 2027 Chinese Language Programme'),
    'ustb-language-2027': ('북경과기대 2027 중국어 연수·예과', '北京科技大学 2027 年汉语进修·预科', 'USTB 2027 Chinese Language Training and Foundation'),
}

DATED = sorted(S, key=lambda x: x['date'])
ALL = DATED


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in DATED if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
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
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in ALL:
        marker = 'uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']
        if marker in txt:
            continue
        y, m, d = s['date'].split('-')
        disp = s.get('date_ko') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
            '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
            '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
            '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
            '          </tr>',
        ]
        add_n += 1
    print('ko rows add', add_n)
    if rows:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- zh ----------
    path = os.path.join(ROOT, 'zh', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in DATED if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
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
    todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    print('zh eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    print('zh cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in ALL:
        marker = 'uni-link" href="guide/%s.html"' % s['slug']
        if marker in txt:
            continue
        y, m, d = s['date'].split('-')
        disp = s.get('date_zh') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
            '            <td class="date" data-label="最早截止的一轮"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
            '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
            '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
            '          </tr>',
        ]
        add_n += 1
    print('zh rows add', add_n)
    if rows:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- en ----------
    path = os.path.join(ROOT, 'en', 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in DATED if ('rot-item" href="guide/%s.html"' % s['slug']) not in txt]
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
    todo = [s for s in ALL if ('<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html"' % s['slug']) not in txt]
    print('en eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in ALL if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    print('en cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in ALL:
        marker = 'uni-link" href="guide/%s.html"' % s['slug']
        if marker in txt:
            continue
        y, m, d = s['date'].split('-')
        disp = s.get('date_en') or ('%s. %s. %s' % (y, m, d))
        rows += [
            '<tr>',
            '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
            '            <td class="date" data-label="First round to close"><b>%s</b><span class="dd" data-date="%s"></span></td>' % (disp, s['date']),
            '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
            '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
            '          </tr>',
        ]
        add_n += 1
    print('en rows add', add_n)
    if rows:
        ti = [i for i, ln in enumerate(lines) if '</tbody>' in ln][-1]
        lines[ti:ti] = rows
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))

    # ---------- deadline_banner.json ----------
    bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')
    d = json.load(open(bpath, encoding='utf-8'))
    TODAY = '2026-12-31'
    before = len(d['items'])
    kept = [it for it in d['items'] if it.get('date', '') >= TODAY]
    removed = before - len(kept)
    d['items'] = kept
    slugs = {it.get('slug') for it in d['items']}
    add = []
    for s in DATED:
        if s['slug'] in slugs:
            continue
        k, z, e = SHORT[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
    if add or removed:
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-31c'
        d['updated'] = '2026-12-31 09:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
