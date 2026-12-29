# -*- coding: utf-8 -*-
"""2026-12-29 13:00 동기화 — 3개 언어 첫 화면에 신규 4곳(카페 V6Iw/223~226) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 은 2026-12-29 기준 지난 항목(2026-12-28 이전)을 정리하고
신규 4건을 더해 version 을 2026-12-29b 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="tufe-grad-2027", cafe=223, order=223, date="2027-05-30",
      ko_rot="천진재경대 2027 대학원", zh_rot="天津财经大学 2027 研究生", en_rot="Tianjin University of Finance and Economics 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="천진재경대 2027 국제학생 석사(11개 학원 21개 전공·학제 3년·중문 HSK 5급·50세 이하·학사·일정한 영어 응용 능력·5월 30일 마감·서류 11종(학습계획 1,000자·교수 추천서 2통·자금 5만 위안·5분 중국어 자기소개 영상·체검 6개월·무범죄 6개월)·학비 26,000위안/학년(보험 포함)·기숙 24·36(연)·28·42(학기)·40·60(일)위안/일·CSC 고수평 B류 10070 2027-02-20·1958년·톈진시 속 중점·남개대 경제관리 기반·1,400무·전일제 1.6만여·일급 박사 3·석사 9·전공석사 16·1996년부터 유학생 60여 개국 1만여 명)",
      zh="天津财经大学 2027 年国际学生硕士（11 个学院 21 个专业·学制 3 年·中文 HSK 5 级·50 周岁以下·学士·一定的英语应用能力·5 月 30 日截止·材料 11 项（学习计划 1,000 字·教授推荐信 2 封·资金证明 5 万元·5 分钟中文自我介绍视频·体检表 6 个月·无犯罪记录 6 个月）·学费 26,000 元/学年（含保险）·宿舍 24·36（年付）·28·42（学期付）·40·60（日付）元/天·CSC 高水平 B 类 10070 2027-02-20·1958 年·天津市属重点·以南开大学经济管理专业为基础·1,400 亩·全日制 1.6 万余人·一级博士点 3·硕士点 9·专业硕士 16·1996 年起留学生 60 余国 1 万余人）",
      en="Tianjin University of Finance and Economics 2027 international master's (21 majors in 11 schools · 3 years · Chinese HSK Level 5 · under 50 · bachelor's · working English · deadline 30 May · 11 documents (study plan 1,000 characters, 2 professor recommendation letters, proof of funds 50,000 RMB, 5-minute Chinese self-introduction video, medical form 6 months, non-criminal record 6 months) · tuition 26,000 RMB a year including insurance · dormitory 24·36 (annual), 28·42 (semester), 40·60 (daily) RMB a day · CSC High-Level Type B 10070, 20 February 2027 · 1958 · Tianjin municipal key university · built on Nankai University's economics and management programmes · 1,400 mu · 16,000+ full-time students · 3 first-level doctoral disciplines · 9 master's disciplines · 16 professional master's degrees · international students since 1996, 10,000+ from 60+ countries)",
      ko_note="<b>2027-05-30 마감</b>·학제 3년·11개 학원 21개 전공 · <b>중문 HSK 5급 이상</b>·50세 이하·학사·일정한 영어 응용 능력 · 서류 11종(학습계획 1,000자·교수 추천서 2통·자금 5만 위안·<b>5분 중국어 자기소개 영상</b>·체검 6개월·무범죄 6개월) · 학비 <b>26,000위안/년(보험 포함)</b>·기숙 24·36(연)·28·42(학기)·40·60(일)위안/일 · <b>CSC 고수평 B류 10070 2027-02-20</b>·생활비 석 월 3,000·박 월 3,500",
      zh_note="<b>2027-05-30 截止</b>·学制 3 年·11 个学院 21 个专业 · <b>中文 HSK 5 级及以上</b>·50 周岁以下·学士·一定的英语应用能力 · 材料 11 项（学习计划 1,000 字·教授推荐信 2 封·资金证明 5 万元·<b>5 分钟中文自我介绍视频</b>·体检表 6 个月·无犯罪记录 6 个月） · 学费 <b>26,000 元/年（含保险）</b>·宿舍 24·36（年付）·28·42（学期付）·40·60（日付）元/天 · <b>CSC 高水平 B 类 10070 2027-02-20</b>·生活费 硕士 月 3,000·博士 月 3,500",
      en_note="<b>Deadline 30 May 2027</b> · 3 years · 21 majors in 11 schools · <b>Chinese HSK Level 5 or above</b> · under 50 · bachelor's · working English · 11 documents (study plan 1,000 characters, 2 professor recommendation letters, proof of funds 50,000 RMB, <b>5-minute Chinese self-introduction video</b>, medical form 6 months, non-criminal record 6 months) · tuition <b>26,000 RMB a year (insurance included)</b> · dormitory 24·36 (annual), 28·42 (semester), 40·60 (daily) RMB a day · <b>CSC High-Level Type B 10070, 20 February 2027</b> · stipend master's 3,000, PhD 3,500 RMB a month"),
 dict(slug="bfsu-mia-2027", cafe=224, order=224, date="2027-05-31",
      ko_rot="북경외대 2027 국제사무 석사(MIA)", zh_rot="北京外国语大学 2027 国际事务硕士（MIA）", en_rot="Beijing Foreign Studies University 2027 Master of International Affairs (MIA)",
      ko_date="2027년 5월 31일", zh_date="2027年5月31日", en_date="31 May 2027",
      ko="북경외대 국제조직학원 2027 국제사무 석사(MIA·전공코드 0355·2년·국제조직·외교사무·국제문화교류 3개 방향·중문 또는 중영 이중언어·2027-05-31 마감·학사·HSK 5급 180 + IELTS 6.5 또는 동등·면접 합격·여권 2027-10-01 이후·연구계획 1,500자 이상(중문·영문)·추천서 2통(교수·부교수)·보증서·입학 서약서·학술성과·컬러 스캔본·필수 7과목·선택 12과목·학비 30,000위안/년(2년 60,000)·신청비 800위안 불환·1941년 옌안·교육부 직속·211·985 플랫폼·쌍일류·외국어 101종·국내 첫 실체 국제조직학원·30개국 국제기구 인턴 390여 인차)",
      zh="北京外国语大学国际组织学院 2027 年国际事务硕士（MIA·专业代码 0355·2 年·国际组织·外交事务·国际文化交流 3 个方向·中文或中英双语·2027-05-31 截止·学士·HSK 5 级 180 + IELTS 6.5 或同等·面试合格·护照 2027-10-01 以后·研究计划 1,500 字以上（中文·英文）·推荐信 2 封（教授·副教授）·担保书·入学承诺书·学术成果·彩色扫描件·必修 7 门·选修 12 门·学费 30,000 元/年（2 年 60,000）·申请费 800 元不退·1941 年延安·教育部直属·211·985 平台·双一流·外语 101 种·国内首个实体国际组织学院·30 国国际组织实习 390 余人次）",
      en="Beijing Foreign Studies University, School of International Organizations 2027 Master of International Affairs (MIA · code 0355 · 2 years · international organizations, diplomatic affairs, international cultural exchange · Chinese or Chinese-English bilingual · deadline 31 May 2027 · bachelor's · HSK Level 5 180 + IELTS 6.5 or equivalent · interview pass · passport valid after 1 October 2027 · research plan 1,500+ characters · 2 recommendation letters (professor, associate professor) · guarantee letter · enrolment pledge · academic achievements · colour scans · 7 compulsory courses · 12 electives · tuition 30,000 RMB a year (60,000 for two years) · application fee 800 RMB non-refundable · 1941 Yan'an · Ministry of Education · Project 211 · 985 platform · Double First-Class · 101 foreign languages · China's first substantive school of international organizations · 390+ internships at international organizations in 30 countries)",
      ko_note="<b>2027-05-31 마감</b>·2년·국제조직·외교사무·국제문화교류 3개 방향 · <b>HSK 5급 180 + IELTS 6.5 또는 동등</b>·면접 합격·여권 2027-10-01 이후 · <b>연구계획 1,500자</b>·추천서 2통(교수·부교수)·보증서·입학 서약서·컬러 스캔본 · 학비 <b>30,000위안/년(2년 60,000)</b>·신청비 800위안(불환) · 국내 첫 실체 국제조직학원·국제기구 인턴 비율 약 100%",
      zh_note="<b>2027-05-31 截止</b>·2 年·国际组织·外交事务·国际文化交流 3 个方向 · <b>HSK 5 级 180 + IELTS 6.5 或同等</b>·面试合格·护照 2027-10-01 以后 · <b>研究计划 1,500 字</b>·推荐信 2 封（教授·副教授）·担保书·入学承诺书·彩色扫描件 · 学费 <b>30,000 元/年（2 年 60,000）</b>·申请费 800 元（不退） · 国内首个实体国际组织学院·国际组织实习比例近 100%",
      en_note="<b>Deadline 31 May 2027</b> · 2 years · international organizations, diplomatic affairs, international cultural exchange · <b>HSK Level 5 180 + IELTS 6.5 or equivalent</b> · interview pass · passport valid after 1 October 2027 · <b>research plan 1,500 characters</b> · 2 recommendation letters (professor, associate professor) · guarantee letter · enrolment pledge · colour scans · tuition <b>30,000 RMB a year (60,000 for two years)</b> · application fee 800 RMB (non-refundable) · China's first substantive school of international organizations · internship rate near 100%"),
 dict(slug="bigc-grad-2027", cafe=225, order=225, date="2027-06-30",
      ko_rot="북경인쇄학원 2027 대학원", zh_rot="北京印刷学院 2027 研究生", en_rot="Beijing Institute of Graphic Communication 2027 Graduate",
      ko_date="2027년 6월 30일", zh_date="2027年6月30日", en_date="30 June 2027",
      ko="북경인쇄학원 2027 국제학생 석사(중문 수업 6·영문 수업 5 11개 전공·2년·2026-11-10~2027-06-30·학사·35세 이하·GPA 3.0 이상·중문 HSK 4급/영문 IELTS 5.5·추천서 2통(부교수 이상)·체검 6개월·무범죄 6개월·경제능력 3,000달러 이상·학비 22,000위안/년(중·영문 동일)·신청비 600위안 불환·숙박 2인 11,520·3인 5,760위안/년·보험 800·비자 400·장학금 1학년 중문 수업 학비·숙박·보험 전액 / 영문 수업 학비·보험 전액·2학년 평균 60(영문 70) 이상 신청·1958년·2024년 박사 수여단위·출판 특화·다싱구)",
      zh="北京印刷学院 2027 年国际学生硕士（中文授课 6·英文授课 5 共 11 个专业·2 年·2026-11-10~2027-06-30·学士·35 周岁以下·GPA 3.0 以上·中文 HSK 4 级 / 英文 IELTS 5.5·推荐信 2 封（副教授以上）·体检表 6 个月·无犯罪记录 6 个月·经济能力证明 3,000 美元以上·学费 22,000 元/年（中英文相同）·申请费 600 元不退·住宿 2 人间 11,520·3 人间 5,760 元/年·保险 800·签证 400·奖学金 1 年级 中文授课 学费·住宿·保险全免 / 英文授课 学费·保险全免·2 年级 平均 60（英文 70）以上可申请·1958 年·2024 年博士学位授予单位·出版特色·大兴区）",
      en="Beijing Institute of Graphic Communication 2027 international master's (6 Chinese-taught · 5 English-taught, 11 majors · 2 years · 10 November 2026 – 30 June 2027 · bachelor's · under 35 · GPA 3.0+ · Chinese HSK Level 4 / English IELTS 5.5 · 2 recommendation letters (associate professor or above) · medical form 6 months · non-criminal record 6 months · proof of funds 3,000 USD+ · tuition 22,000 RMB a year (same for both) · application fee 600 RMB non-refundable · dormitory double 11,520, triple 5,760 RMB a year · insurance 800 · visa 400 · scholarship year 1: Chinese-taught tuition, dormitory and insurance covered / English-taught tuition and insurance covered · year 2 with average 60 (70 for English) · 1958 · doctoral degree awarding unit 2024 · publishing specialty · Daxing)",
      ko_note="<b>2026-11-10~2027-06-30 마감</b>·2년·중문 수업 6·영문 수업 5 11개 전공 · 학사·35세 이하·<b>GPA 3.0 이상</b>·중문 HSK 4급/영문 IELTS 5.5 · 추천서 2통·체검 6개월·무범죄 6개월·경제능력 3,000달러 이상 · 학비 <b>22,000위안/년</b>·신청비 600위안(불환)·숙박 2인 11,520·3인 5,760위안/년·보험 800·비자 400 · <b>1학년 장학금 중문 수업 학비·숙박·보험 전액 / 영문 수업 학비·보험 전액</b>·2학년 평균 60(영문 70) 이상 신청",
      zh_note="<b>2026-11-10~2027-06-30 截止</b>·2 年·中文授课 6·英文授课 5 共 11 个专业 · 学士·35 周岁以下·<b>GPA 3.0 以上</b>·中文 HSK 4 级 / 英文 IELTS 5.5 · 推荐信 2 封·体检表 6 个月·无犯罪记录 6 个月·经济能力证明 3,000 美元以上 · 学费 <b>22,000 元/年</b>·申请费 600 元（不退）·住宿 2 人间 11,520·3 人间 5,760 元/年·保险 800·签证 400 · <b>1 年级奖学金 中文授课 学费·住宿·保险全免 / 英文授课 学费·保险全免</b>·2 年级 平均 60（英文 70）以上可申请",
      en_note="<b>10 November 2026 – 30 June 2027</b> · 2 years · 6 Chinese-taught, 5 English-taught, 11 majors · bachelor's · under 35 · <b>GPA 3.0+</b> · Chinese HSK Level 4 / English IELTS 5.5 · 2 recommendation letters · medical form 6 months · non-criminal record 6 months · proof of funds 3,000 USD+ · tuition <b>22,000 RMB a year</b> · application fee 600 RMB (non-refundable) · dormitory double 11,520, triple 5,760 RMB a year · insurance 800 · visa 400 · <b>year 1 scholarship: Chinese-taught tuition, dormitory and insurance covered / English-taught tuition and insurance covered</b> · year 2 with average 60 (70 for English)"),
 dict(slug="ustc-grad-2027", cafe=226, order=226, date="2027-03-31",
      ko_rot="중국과학기술대 2027 대학원", zh_rot="中国科学技术大学 2027 研究生", en_rot="University of Science and Technology of China 2027 Graduate",
      ko_date="2027년 3월 31일", zh_date="2027年3月31日", en_date="31 March 2027",
      ko="중국과학기술대 2027 국제학생 석사(70개 프로젝트·2~3년·중문·영문 일부 영문·2026-10-25~2027-03-31·학사(2027-07 전)·중문 HSK 4급 이상/영문 IELTS·TOEFL 등·온라인 평가 2027-01~04·합격 발표 6~7월·지도교수 사전 연락 불필요·서류 8종(연구계획 1,000자·추천서 2통(교수·부교수)·체검 6개월·무범죄·여권 2028-09)·학비 대부분 30,000위안/년·소프트웨어공학 전 과정 100,000·MBA 전 과정 150,000·보험 필수·장학금 CAS-ANSO·중국정부·중과대·1958년·허페이·중국과학원 소속·985·211·쌍일류·일류학과 11·35개 학원)",
      zh="中国科学技术大学 2027 年国际学生硕士（70 个项目·2~3 年·中文·英文 部分英文授课·2026-10-25~2027-03-31·学士（2027 年 7 月前）·中文 HSK 4 级以上 / 英文 IELTS·TOEFL 等·在线考核 2027-01~04·录取 6~7 月·不必提前联系导师·材料 8 项（研究计划 1,000 字·推荐信 2 封（教授·副教授）·体检表 6 个月·无犯罪记录·护照 2028-09）·学费 大多 30,000 元/年·软件工程 全程 100,000·MBA 全程 150,000·保险强制·奖学金 CAS-ANSO·中国政府·中科大·1958 年·合肥·中国科学院所属·985·211·双一流·一流学科 11·35 个学院）",
      en="University of Science and Technology of China 2027 international master's (70 projects · 2–3 years · Chinese and English, some in English · 25 October 2026 – 31 March 2027 · bachelor's (by July 2027) · Chinese HSK Level 4+ / English IELTS, TOEFL etc. · online assessment January–April 2027 · results June–July · no need to contact a supervisor in advance · 8 documents (research plan 1,000 characters, 2 recommendation letters (professor, associate professor), medical form 6 months, non-criminal record, passport valid to September 2028) · tuition mostly 30,000 RMB a year · software engineering 100,000 total · MBA 150,000 total · insurance compulsory · scholarships CAS-ANSO, Chinese Government, USTC · 1958 · Hefei · affiliated with the Chinese Academy of Sciences · 985 · 211 · Double First-Class · 11 first-class disciplines · 35 schools)",
      ko_note="<b>2026-10-25~2027-03-31 마감</b>·2~3년·70개 프로젝트 · 학사(2027-07 전)·<b>중문 HSK 4급 이상 / 영문 IELTS·TOEFL 등</b>·면제 가능 · <b>온라인 평가 2027-01~04</b>·합격 발표 6~7월·<b>지도교수 사전 연락 불필요</b> · 서류 8종(연구계획 1,000자·추천서 2통·체검 6개월·무범죄·여권 2028-09) · 학비 <b>대부분 30,000위안/년</b>·소프트웨어공학 전 과정 100,000·MBA 전 과정 150,000·보험 필수 · 장학금 CAS-ANSO·중국정부·중과대",
      zh_note="<b>2026-10-25~2027-03-31 截止</b>·2~3 年·70 个项目 · 学士（2027-07 前）·<b>中文 HSK 4 级以上 / 英文 IELTS·TOEFL 等</b>·可申请免试 · <b>在线考核 2027-01~04</b>·录取 6~7 月·<b>不必提前联系导师</b> · 材料 8 项（研究计划 1,000 字·推荐信 2 封·体检表 6 个月·无犯罪记录·护照 2028-09） · 学费 <b>大多 30,000 元/年</b>·软件工程 全程 100,000·MBA 全程 150,000·保险强制 · 奖学金 CAS-ANSO·中国政府·中科大",
      en_note="<b>25 October 2026 – 31 March 2027</b> · 2–3 years · 70 projects · bachelor's (by July 2027) · <b>Chinese HSK Level 4+ / English IELTS, TOEFL etc.</b> · waivers possible · <b>online assessment January–April 2027</b> · results June–July · <b>no need to contact a supervisor in advance</b> · 8 documents (research plan 1,000 characters, 2 recommendation letters, medical form 6 months, non-criminal record, passport valid to September 2028) · tuition <b>mostly 30,000 RMB a year</b> · software engineering 100,000 total · MBA 150,000 total · insurance compulsory · scholarships CAS-ANSO, Chinese Government, USTC"),
]

U = []

SHORT = {
    'tufe-grad-2027': ('천진재경대 대학원', '天津财经大学 研究生', 'Tianjin University of Finance and Economics Graduate'),
    'bfsu-mia-2027': ('북경외대 국제사무 석사(MIA)', '北京外国语大学 国际事务硕士（MIA）', 'Beijing Foreign Studies University Master of International Affairs (MIA)'),
    'bigc-grad-2027': ('북경인쇄학원 대학원', '北京印刷学院 研究生', 'Beijing Institute of Graphic Communication Graduate'),
    'ustc-grad-2027': ('중국과학기술대 대학원', '中国科学技术大学 研究生', 'University of Science and Technology of China Graduate'),
}

DATED = sorted(S, key=lambda x: x['order'])
ALL = sorted(S + U, key=lambda x: x['order'])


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
        if s in U:
            rows += [
                '<tr>',
                '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
                '            <td class="date" data-label="가장 먼저 닫히는 문"><b>마감일 미정</b></td>',
                '            <td class="date2" data-label="자비·일반 접수"><span class="dash">—</span></td>',
                '            <td class="note" data-label="비고">%s</td>' % s['ko_note'],
                '          </tr>',
            ]
        else:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="%s 2027 입학요강 — 다음 카페에서 새 창으로 열기"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['cafe'], esc_attr(s['ko_rot']), esc_text(s['ko_rot'])),
                '            <td class="date" data-label="가장 먼저 닫히는 문"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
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
        if s in U:
            rows += [
                '<tr>',
                '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
                '            <td class="date" data-label="最早截止的一轮"><b>截止日期未公布</b></td>',
                '            <td class="date2" data-label="自费·普通申请"><span class="dash">—</span></td>',
                '            <td class="note" data-label="备注">%s</td>' % s['zh_note'],
                '          </tr>',
            ]
        else:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="学校"><a class="uni-link" href="guide/%s.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['zh_rot'])),
                '            <td class="date" data-label="最早截止的一轮"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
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
        if s in U:
            rows += [
                '<tr>',
                '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
                '            <td class="date" data-label="First round to close"><b>Deadline not stated</b></td>',
                '            <td class="date2" data-label="Self-funded · general"><span class="dash">—</span></td>',
                '            <td class="note" data-label="Notes">%s</td>' % s['en_note'],
                '          </tr>',
            ]
        else:
            y, m, d = s['date'].split('-')
            rows += [
                '<tr>',
                '            <td class="uni" data-label="University"><a class="uni-link" href="guide/%s.html" title="Read this university&#39;s 2027 guide on this site" aria-label="2027 guide — English edition on this site"><strong>%s</strong><i class="ext" aria-hidden="true">↗</i></a></td>' % (s['slug'], esc_text(s['en_rot'])),
                '            <td class="date" data-label="First round to close"><b>%s. %s. %s</b><span class="dd" data-date="%s"></span></td>' % (y, m, d, s['date']),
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
    TODAY = '2026-12-29'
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
        d['version'] = '2026-12-29b'
        d['updated'] = '2026-12-29 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
