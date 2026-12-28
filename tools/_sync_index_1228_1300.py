# -*- coding: utf-8 -*-
"""2026-12-28 13:00 동기화 — 3개 언어 첫 화면에 신규 3곳(카페 V6Iw/196~198) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="hqu-grad-2027", cafe=196, date="2027-05-20",
      ko_rot="화교대 2027 대학원", zh_rot="华侨大学 2027 研究生", en_rot="Huaqiao University 2027 Graduate",
      ko_date="2027년 5월 20일", zh_date="2027年5月20日", en_date="20 May 2027",
      ko="화교대 2027 국제학생 대학원(석·박사·2차 2027-03-01~05-20·1차 10-15~12-06 마감·2027년 9월 입학·석 3년(최장 5)·박 4년(최장 7)·전일제·취안저우·샤먼 캠퍼스·석 57개·박 18개 전공·1인 1개 전공·HSK 5급 180 이상(중국어 수업·중국 대학 중국어 수업 증명·말레이시아 독중 졸업증 대체)·외국 여권·중국 국적 불가·석 학사(예졸 포함)·박 석사·추천서 2통(부교수 이상)·서류 10종(여권 2027-09-01 이후·학력·성적 공증·학습계획 석 800자·박 1,000자·체검표 6개월·무범죄 6개월·사진 50KB 이상 jpg)·전형 자격 심사→학술 심사(재료·필기·면접)→7월 예비 합격·학비 석 19,000·박 25,000위안/년·기숙 자비(교내 학생 아파트·에어컨·개인 화장실·온수·24시간 인터넷)·CSC 기관코드 10385·천가경(陈嘉庚)·국제중문교사·학업계속 장학금(1인 1개)·1960년·중앙통전부 직속·푸젠성 쌍일류·27개 학원·ESI 5‰ 4개)",
      zh="华侨大学 2027 年外国留学研究生（硕士·博士·第二批 2027-03-01~05-20·第一批 10-15~12-06 已结束·2027 年 9 月入学·硕士 3 年（最长 5）·博士 4 年（最长 7）·全日制·泉州·厦门校区·硕士 57 个·博士 18 个专业·每人限报 1 个专业·HSK 5 级 180 以上（中文授课·中国大学汉语授课证明·马来西亚独中毕业证书可代替）·外籍有效护照·不同时持有中国国籍·硕士 学士（含应届）·博士 硕士·推荐信 2 封（副教授以上）·材料 10 项（护照 2027-09-01 以后·学历·成绩公证·学习计划 硕士 800 字·博士 1,000 字·体检表 6 个月·无犯罪记录 6 个月·证件照 50KB 以上 jpg）·流程 资格审核→学术审核（材料·笔试·面试）→7 月预录取·学费 硕士 19,000·博士 25,000 元/年·宿舍自费（校内学生公寓·空调·独立卫浴·热水·24 小时网络）·CSC 机构代码 10385·陈嘉庚·国际中文教师·学业续航奖学金（每人 1 个）·1960 年·中央统战部直属·福建省双一流·27 个学院·ESI 前 5‰ 4 个）",
      en="Huaqiao University 2027 international graduate (master's and PhD · second round 1 March – 20 May 2027 · round 1 15 October – 6 December closed · entry September 2027 · master's 3 years (up to 5), PhD 4 years (up to 7) · full-time · Quanzhou and Xiamen campuses · 57 master's and 18 PhD majors · one major per applicant · HSK Level 5 180+ (taught in Chinese; Chinese-medium certificate or Malaysian independent-school certificate accepted) · valid foreign passport, no Chinese nationality · master's: bachelor's (incl. graduating), PhD: master's · 2 recommendation letters (associate professor or above) · 10 documents (passport after 1 September 2027, notarised diploma and transcripts, study plan master's 800 / PhD 1,000 characters, medical form 6 months, non-criminal record 6 months, photo over 50KB jpg) · process: qualification review → academic review (documents, written test, interview) → pre-admission around July · tuition master's 19,000, PhD 25,000 RMB a year · on-campus student apartments self-paid (air conditioning, private bathroom, hot water, 24-hour internet) · CSC agency code 10385 · Tan Kah Kee, International Chinese Language Teacher, Academic Continuation scholarships (one per person) · 1960 · directly under the United Front Work Department · Fujian Double First-Class · 27 schools · 4 ESI top 5‰)",
      ko_note="<b>2차 2027-03-01~05-20 마감</b>(1차 10-15~12-06 마감)·석 3년(최장 5)·박 4년(최장 7)·2027년 9월 입학·전일제·취안저우·샤먼 · <b>석 57개·박 18개 전공</b>·1인 1개 전공·<b>HSK 5급 180 이상(중국어 수업)</b>·추천서 2통(부교수 이상) · 서류 10종(여권 2027-09-01 이후·학력·성적 공증·학습계획 석 800·박 1,000자·체검표 6개월·무범죄 6개월·사진 50KB 이상 jpg) · 학비 <b>석 19,000·박 25,000위안/년</b>·교내 학생 아파트(자비)·CSC(10385)·천가경·국제중문교사·학업계속 장학금(1인 1개)",
      zh_note="<b>第二批 2027-03-01~05-20 截止</b>（第一批 10-15~12-06 已结束）·硕士 3 年（最长 5）·博士 4 年（最长 7）·2027 年 9 月入学·全日制·泉州·厦门 · <b>硕士 57 个·博士 18 个专业</b>·每人限报 1 个专业·<b>HSK 5 级 180 以上（中文授课）</b>·推荐信 2 封（副教授以上） · 材料 10 项（护照 2027-09-01 以后·学历·成绩公证·学习计划 硕士 800·博士 1,000 字·体检表 6 个月·无犯罪记录 6 个月·证件照 50KB 以上 jpg） · 学费 <b>硕士 19,000·博士 25,000 元/年</b>·校内学生公寓（自费）·CSC（10385）·陈嘉庚·国际中文教师·学业续航奖学金（每人 1 个）",
      en_note="<b>Round 2 deadline 1 March – 20 May 2027</b> (round 1 15 October – 6 December closed) · master's 3 years (up to 5), PhD 4 years (up to 7) · entry September 2027 · full-time · Quanzhou and Xiamen · <b>57 master's and 18 PhD majors</b> · one major per applicant · <b>HSK Level 5 180+ (taught in Chinese)</b> · 2 recommendation letters (associate professor or above) · 10 documents (passport after 1 September 2027, notarised diploma and transcripts, study plan master's 800 / PhD 1,000 characters, medical form 6 months, non-criminal record 6 months, photo over 50KB jpg) · tuition <b>master's 19,000, PhD 25,000 RMB a year</b> · on-campus student apartments (self-paid) · CSC (10385) · Tan Kah Kee, International Chinese Language Teacher, Academic Continuation scholarships (one per person)"),
 dict(slug="ujs-grad-2027", cafe=197, date="2027-06-25",
      ko_rot="강소대 2027 대학원", zh_rot="江苏大学 2027 研究生", en_rot="Jiangsu University 2027 Graduate",
      ko_date="2027년 6월 25일", zh_date="2027年6月25日", en_date="25 June 2027",
      ko="강소대 2027 국제학생 석·박사(가을 2027-04-01~06-25·봄 2026-11-01~12-25 마감·2027-09-06~10 등록·석 3년·53개 전공·연구방향 184·박 4년·23개 전공·연구방향 86·전장 캠퍼스·지원비 200위안 불환·자리 확보금 석 400~6,400·박 400위안·온라인 지원→자료 심사→학원 학술 심사→지도교수 수락→예비 합격·비중국 국적·석 학사 30세 이하·박 석사 40세 이하·영문 IELTS 6.0 초과·TOEFL 80 초과·Duolingo 100 이상·중문 전공별 HSK·서류 11종(여권·학력·성적 공증·이력서·개인 진술 및 학습계획 800자 이상·언어 증명·추천서 2통·체검 6개월·경제능력 5,000달러 이상 권장·무범죄·논문 목록)·학비 석 20,000~38,000·MBA 30,000·박 26,000~42,000위안/년·기숙 2인실 4,900위안/년(학기 3,000)·보험 600·거류허가 425·CSC 기관코드 10299·국제중문교사·총장·일시 장학금·1902년 싼장사범학당·1978년 88개 중점대학·장쑤성·교육부·농업농촌부 공건·US News 세계 271위)",
      zh="江苏大学 2027 年国际学生硕士·博士（秋季 2027-04-01~06-25·春季 2026-11-01~12-25 已截止·2027-09-06~10 注册·硕士 3 年·53 个专业·研究方向 184 个·博士 4 年·23 个专业·研究方向 86 个·镇江校区·申请费 200 元不退·留位费 硕士 400~6,400·博士 400 元·在线申请→材料审核→学院学术审核→导师接收→预录取·非中国籍·硕士 学士 30 岁以下·博士 硕士 40 岁以下·英文 IELTS 6.0 以上·TOEFL 80 以上·Duolingo 100 以上·中文 按专业 HSK·材料 11 项（护照·学历·成绩公证·简历·个人陈述与学习计划 800 字以上·语言证明·推荐信 2 封·体检表 6 个月·经济能力 5,000 美元以上建议·无犯罪记录·论文清单）·学费 硕士 20,000~38,000·MBA 30,000·博士 26,000~42,000 元/年·宿舍 2 人间 4,900 元/年（学期 3,000）·保险 600·居留许可 425·CSC 机构代码 10299·国际中文教师·校长·一次性奖学金·1902 年三江师范学堂·1978 年全国 88 所重点大学·江苏省·教育部·农业农村部共建·US News 世界 271 位）",
      en="Jiangsu University 2027 international master's and PhD (autumn 1 April – 25 June 2027 · spring 1 November – 25 December closed · registration 6–10 September 2027 · master's 3 years, 53 majors, 184 research directions · PhD 4 years, 23 majors, 86 research directions · Zhenjiang campus · application fee 200 RMB non-refundable · seat reservation fee master's 400–6,400, PhD 400 RMB · apply online → document review → school academic review → supervisor acceptance → pre-admission · non-Chinese · master's: bachelor's, under 30 · PhD: master's, under 40 · English IELTS above 6.0, TOEFL above 80, Duolingo 100+ · Chinese: HSK per major · 11 documents (passport, notarised diploma and transcripts, CV, personal statement and study plan 800+ characters, language proof, 2 recommendation letters, medical form 6 months, financial proof 5,000 USD+ recommended, non-criminal record, publication list) · tuition master's 20,000–38,000, MBA 30,000, PhD 26,000–42,000 RMB a year · dormitory double 4,900 RMB a year (3,000 a semester) · insurance 600 · residence permit 425 · CSC agency code 10299 · International Chinese Language Teacher, President's, one-off scholarships · roots 1902 Sanjiang Normal School · one of the 88 national key universities 1978 · co-built by Jiangsu Province, the Ministry of Education and the Ministry of Agriculture and Rural Affairs · US News world 271st)",
      ko_note="<b>가을 2027-04-01~06-25 마감</b>(봄 12-25 마감)·2027-09-06~10 등록·석 3년(53개)·박 4년(23개) · 석 30세·박 40세 이하·<b>영문 IELTS 6.0 초과·TOEFL 80 초과·Duolingo 100 이상 / 중문 전공별 HSK</b> · 서류 11종(개인 진술·학습계획 800자 이상·추천서 2통·체검 6개월·경제능력 5,000달러 이상 권장·무범죄·논문 목록) · 지원비 200위안(불환)·자리 확보금 석 400~6,400·박 400위안 · 학비 <b>석 20,000~38,000(MBA 30,000)·박 26,000~42,000위안/년</b>·기숙 2인실 4,900위안/년(학기 3,000)·보험 600·거류허가 425 · CSC(10299)·국제중문교사·총장·일시 장학금",
      zh_note="<b>秋季 2027-04-01~06-25 截止</b>（春季 12-25 已截止）·2027-09-06~10 注册·硕士 3 年（53 个）·博士 4 年（23 个） · 硕士 30 岁·博士 40 岁以下·<b>英文 IELTS 6.0 以上·TOEFL 80 以上·Duolingo 100 以上 / 中文 按专业 HSK</b> · 材料 11 项（个人陈述与学习计划 800 字以上·推荐信 2 封·体检表 6 个月·经济能力 5,000 美元以上建议·无犯罪记录·论文清单） · 申请费 200 元（不退）·留位费 硕士 400~6,400·博士 400 元 · 学费 <b>硕士 20,000~38,000（MBA 30,000）·博士 26,000~42,000 元/年</b>·宿舍 2 人间 4,900 元/年（学期 3,000）·保险 600·居留许可 425 · CSC（10299）·国际中文教师·校长·一次性奖学金",
      en_note="<b>Autumn deadline 1 April – 25 June 2027</b> (spring closed 25 December) · registration 6–10 September 2027 · master's 3 years (53 majors), PhD 4 years (23 majors) · master's 30, PhD 40 or under · <b>English IELTS above 6.0, TOEFL above 80, Duolingo 100+ / Chinese HSK per major</b> · 11 documents (personal statement and study plan 800+ characters, 2 recommendation letters, medical form 6 months, financial proof 5,000 USD+ recommended, non-criminal record, publication list) · application fee 200 RMB (non-refundable) · seat reservation fee master's 400–6,400, PhD 400 RMB · tuition <b>master's 20,000–38,000 (MBA 30,000), PhD 26,000–42,000 RMB a year</b> · dormitory double 4,900 RMB a year (3,000 a semester) · insurance 600 · residence permit 425 · CSC (10299) · International Chinese Language Teacher, President's, one-off scholarships"),
 dict(slug="ecupl-grad-2027", cafe=198, date="2027-04-30",
      ko_rot="화동정법대 2027 석사", zh_rot="华东政法大学 2027 硕士", en_rot="ECUPL 2027 Master's",
      ko_date="2027년 4월 30일", zh_date="2027年4月30日", en_date="30 April 2027",
      ko="화동정법대 2027 국제학생 석사(2027-04-30 마감·장학 포함·자비 05-01~08-15·33개 전공(중문 32·영문 1 국제경제법)·중문 3년·영문 2년 또는 1년·전일제·지원비 400위안 불환·온라인 지원 시스템+이메일 서류·필기 없음·서류 심사 및 필요시 인터넷·전화 면접·장학생 7~8월·자비 7~10월 발송·HSK 4급(중문)·영어 전화 면접(영문)·서류 10종(신청서·여권·학력·성적·언어·추천서 2통·학습계획 1,000자 이상·무범죄·경제담보·체검 보고서)·학비 중문 28,000·영문 38,000위안/년·CSC·상하이시 외국인 유학생 장학금·1952년·법학교육의 동방명주·18개 학원·법학 A급(전국 5위)·상하이 쑹장·창닝·푸퉈)",
      zh="华东政法大学 2027 年外国留学生硕士（2027-04-30 截止·含奖学金·自费 05-01~08-15·33 个专业（中文 32·英文 1 国际经济法）·中文授课 3 年·英文授课 2 年或 1 年·全日制·申请费 400 元不退·在线申请系统+邮件材料·无笔试·材料审核及必要时的网络·电话面试·奖学金生 7~8 月·自费 7~10 月发材料·HSK 4 级（中文）·英语电话面试（英文）·材料 10 项（申请表·护照·学历·成绩·语言·推荐信 2 封·学习计划 1,000 字以上·无犯罪记录·经济担保·体检报告）·学费 中文 28,000·英文 38,000 元/年·CSC·上海市政府外国留学生奖学金·1952 年·法学教育的东方明珠·18 个学院·法学 A 级（全国第 5）·上海松江·长宁·普陀）",
      en="ECUPL 2027 international master's (deadline 30 April 2027, scholarships included · self-funded 1 May – 15 August · 33 majors (32 Chinese-taught, 1 English-taught: International Economic Law) · Chinese-taught 3 years, English-taught 2 or 1 year · full-time · application fee 400 RMB non-refundable · online system + documents by email · no written test, document review and online or telephone interview if needed · scholarship holders sent documents July–August, self-funded July–October · HSK Level 4 (Chinese) · English telephone interview (English) · 10 documents (application form, passport, diploma, transcripts, language, 2 recommendation letters, study plan 1,000+ characters, non-criminal record, financial guarantee, medical report) · tuition Chinese 28,000, English 38,000 RMB a year · CSC · Shanghai Municipal Government Foreign Student Scholarship · 1952 · Oriental Pearl of legal education · 18 schools · law grade A (5th nationwide) · Songjiang, Changning, Putuo, Shanghai)",
      ko_note="<b>2027-04-30 마감</b>(장학 포함·자비 05-01~08-15)·석사 33개 전공(중문 32·영문 1 국제경제법)·중문 3년·영문 2년 또는 1년 · <b>HSK 4급(중문) / 영어 전화 면접(영문)</b>·필기 없음·서류 심사·필요시 면접 · 서류 10종(추천서 2통·학습계획 1,000자 이상·무범죄·경제담보·체검 보고서) · 지원비 400위안(불환)·학비 <b>중문 28,000·영문 38,000위안/년</b> · CSC·상하이시 외국인 유학생 장학금(둘 다 04-30)",
      zh_note="<b>2027-04-30 截止</b>（含奖学金·自费 05-01~08-15）·硕士 33 个专业（中文 32·英文 1 国际经济法）·中文授课 3 年·英文授课 2 年或 1 年 · <b>HSK 4 级（中文）/ 英语电话面试（英文）</b>·无笔试·材料审核·必要时面试 · 材料 10 项（推荐信 2 封·学习计划 1,000 字以上·无犯罪记录·经济担保·体检报告） · 申请费 400 元（不退）·学费 <b>中文 28,000·英文 38,000 元/年</b> · CSC·上海市政府外国留学生奖学金（均 04-30）",
      en_note="<b>Deadline 30 April 2027</b> (scholarships included · self-funded 1 May – 15 August) · 33 master's majors (32 Chinese-taught, 1 English-taught: International Economic Law) · Chinese-taught 3 years, English-taught 2 or 1 year · <b>HSK Level 4 (Chinese) / English telephone interview (English)</b> · no written test, document review and interview if needed · 10 documents (2 recommendation letters, study plan 1,000+ characters, non-criminal record, financial guarantee, medical report) · application fee 400 RMB (non-refundable) · tuition <b>Chinese 28,000, English 38,000 RMB a year</b> · CSC and Shanghai Municipal Government Foreign Student Scholarship (both 30 April)"),
]

SHORT = {
    'hqu-grad-2027': ('화교대 대학원', '华侨大学 研究生', 'Huaqiao University Graduate'),
    'ujs-grad-2027': ('강소대 대학원', '江苏大学 研究生', 'Jiangsu University Graduate'),
    'ecupl-grad-2027': ('화동정법대 석사', '华东政法大学 硕士', "ECUPL Master's"),
}


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    lines = open(path, encoding='utf-8').read().split('\n')
    txt = '\n'.join(lines)
    todo = [s for s in S if ('rot-item" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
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
    todo = [s for s in S if ('<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko eyebrow todo', len(todo))
    if todo:
        needle = '<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['<p class="eyebrow eyebrow-light">니하오유학 1999 · <a href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a></p>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']) not in txt]
    print('ko cc todo', len(todo))
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/'
        block = ['        <a class="cc-link cc-link-ext" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d" target="_blank" rel="noopener">%s 요강 보기 <span aria-hidden="true">↗</span></a>' % (s['cafe'], esc_text(s['ko'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)

    rows = []
    add_n = 0
    for s in S:
        marker = 'uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/%d"' % s['cafe']
        if marker in txt:
            continue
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
    if todo:
        needle = '<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">你好留学 1999 · <a href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">查看 %s 指南 <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['zh'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    rows = []
    add_n = 0
    for s in S:
        marker = 'uni-link" href="guide/%s.html"' % s['slug']
        if marker in txt:
            continue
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
    if todo:
        needle = '<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/'
        block = ['<p class="eyebrow eyebrow-light">NIHAO STUDY ABROAD 1999 · <a href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a></p>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    todo = [s for s in S if ('<a class="cc-link cc-link-ext" href="guide/%s.html"' % s['slug']) not in txt]
    if todo:
        needle = '<a class="cc-link cc-link-ext" href="guide/'
        block = ['        <a class="cc-link cc-link-ext" href="guide/%s.html">%s guide <span aria-hidden="true">↗</span></a>' % (s['slug'], esc_text(s['en'])) for s in todo]
        insert_after_last_line_with(lines, needle, block)
    txt = '\n'.join(lines)
    rows = []
    add_n = 0
    for s in S:
        marker = 'uni-link" href="guide/%s.html"' % s['slug']
        if marker in txt:
            continue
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
    slugs = {it.get('slug') for it in d['items']}
    add = []
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = SHORT[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-28b'
        d['updated'] = '2026-12-28 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
