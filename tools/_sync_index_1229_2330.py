# -*- coding: utf-8 -*-
"""2026-12-29 23:30 야간 동기화 — 3개 언어 첫 화면에 신규 3곳(카페 V6Iw/238~240) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 3건을 더해 version 을 2026-12-29e 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="cumtb-grad-2027", cafe=238, order=238, date="2027-02-28",
      ko_rot="중국광업대(베이징) 대학원", zh_rot="中国矿业大学（北京） 研究生", en_rot="CUMT Beijing Graduate",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="중국광업대(베이징) 2027 국제학생 석·박사(2027년 9월 입학·석 3년·박 4년·중문·영문 수업·CSC 고수평 B류 2027-02-28 마감·기관번호 11413·자비 마감일은 요강에 미기재·비중국 국적·유효 여권·석 35세·박 40세 이하·학사(석)·석사(박)·중문 HSK 5급·영문 IELTS 6.5·TOEFL 80·TOEFL Essentials 9(영어 2년 수료·영어 면접 대체)·서류 11종(입학원서·졸업증·학위증(예정졸업증명)·성적표·학습·연구계획·추천서 2통·여권 사본·체격검사 6개월·어학 증명·무범죄·경제보증+예금·2인치 흰 배경 사진 전자본+10장)·학비 석 28,800·박 33,000위안/년(학부 20,600)·기숙 900위안/월·보험 800위안/년·지원비 500위안 입학 후·1909년·교육부 직속·211·985 우세학과·쌍일류·학원로·사허 캠퍼스·대학원 설립·장학금 중국정부(A·B)·베이징시·교급)",
      zh="中国矿业大学（北京）2027 年国际学生硕士·博士（2027 年 9 月入学·硕士 3 年·博士 4 年·中文·英文授课·中国政府奖学金高水平 B 类 2027-02-28 截止·机构代码 11413·自费截止日期简章未列明·非中国国籍·有效护照·硕士 35 周岁·博士 40 周岁以下·学士（硕士）·硕士（博士）·中文 HSK 5 级·英文 IELTS 6.5·TOEFL 80·TOEFL Essentials 9（英语 2 年以上学历·英语面试替代）·材料 11 项（入学申请表·毕业证·学位证（预毕业证明）·成绩单·学习·研究计划·推荐信 2 封·护照复印件·《外国人体格检查记录》6 个月·语言证明·无犯罪记录·经济担保+银行存款·2 寸白底照片电子版+10 张）·学费 硕士 28,800·博士 33,000 元/年（本科 20,600）·宿舍 900 元/月·保险 800 元/年·报名费 500 元（入学后）·1909 年·教育部直属·211·985 优势学科创新平台·双一流·学院路校区·沙河校区·设研究生院·奖学金 中国政府（A·B）·北京市·校级）",
      en="China University of Mining and Technology (Beijing) 2027 international master's and doctorate (September 2027 entry · master's 3 years · doctorate 4 years · Chinese and English taught · CSC High-Level Type B closes 28 February 2027 · agency code 11413 · self-funded deadline not listed in the guide · non-Chinese nationality · valid passport · master's under 35 · doctorate under 40 · bachelor's (master's) · master's (doctorate) · Chinese HSK Level 5 · English IELTS 6.5, TOEFL 80, TOEFL Essentials 9 (2+ years English-medium study or English interview may substitute) · 11 documents (application form · graduation and degree certificates (pre-graduation proof) · transcripts · study/research plan · 2 recommendation letters · passport copy · Foreigner Physical Examination Record 6 months · language proof · non-criminal record · financial guarantee and bank deposit · 2-inch white-background photo in electronic form + 10 prints) · tuition master's 28,800, doctorate 33,000 RMB a year (bachelor's 20,600) · dormitory 900 RMB a month · insurance 800 RMB a year · application fee 500 RMB (after admission) · 1909 · directly under the MOE · 211 · 985 Innovation Platform · Double First-Class · Xueyuan Road Campus · Shahe Campus · graduate school · scholarships Chinese Government (A, B), Beijing municipal, university)",
      ko_note="<b>2027-02-28 마감</b>(CSC 고수평 B류·기관번호 11413)·2027년 9월 입학 · 석 3년·박 4년·중문·영문 수업 · <b>중문 HSK 5급·영문 IELTS 6.5·TOEFL 80</b>·비중국 국적·석 35세·박 40세 이하 · 서류 11종(학습·연구계획·추천서 2통·체격검사 6개월·무범죄·경제보증·2인치 사진) · 학비 <b>석 28,800·박 33,000위안/년</b>·기숙 900위안/월·보험 800위안/년·지원비 500위안(입학 후) · 자비 마감일 미기재 · 장학금 중국정부(A·B)·베이징시·교급",
      zh_note="<b>2027-02-28 截止</b>（中国政府奖学金高水平 B 类·机构代码 11413）·2027 年 9 月入学 · 硕士 3 年·博士 4 年·中文·英文授课 · <b>中文 HSK 5 级·英文 IELTS 6.5·TOEFL 80</b>·非中国国籍·硕士 35 周岁·博士 40 周岁以下 · 材料 11 项（学习·研究计划·推荐信 2 封·体检记录 6 个月·无犯罪记录·经济担保·2 寸白底照片） · 学费 <b>硕士 28,800·博士 33,000 元/年</b>·宿舍 900 元/月·保险 800 元/年·报名费 500 元（入学后） · 自费截止日期未列明 · 奖学金 中国政府（A·B）·北京市·校级",
      en_note="<b>Deadline 28 February 2027</b> (CSC High-Level Type B · agency code 11413) · September 2027 entry · master's 3 years, doctorate 4 years · Chinese and English taught · <b>Chinese HSK Level 5 · English IELTS 6.5, TOEFL 80</b> · non-Chinese nationality · master's under 35, doctorate under 40 · 11 documents (study/research plan · 2 recommendation letters · medical record 6 months · non-criminal record · financial guarantee · 2-inch photo) · tuition <b>master's 28,800, doctorate 33,000 RMB a year</b> · dormitory 900 RMB a month · insurance 800 RMB a year · application fee 500 RMB (after admission) · self-funded deadline not listed · scholarships Chinese Government (A, B), Beijing municipal, university"),
 dict(slug="heu-grad-2027", cafe=239, order=239, date="2027-01-15",
      ko_rot="하얼빈공정대 대학원", zh_rot="哈尔滨工程大学 研究生", en_rot="Harbin Engineering University Graduate",
      ko_date="2027년 1월 15일", zh_date="2027年1月15日", en_date="15 January 2027",
      ko="하얼빈공정대 2027 국제학생 석·박사(2027년 9월 입학·석 3년·박 4년·중문·영문 수업·4차수 접수 1차 2027-01-15·2차 2-28·3차 3-31·4차 4-30·온라인 지원 시스템·지원비 400위안 불환·비중국 국적·여권 2~3년 이상·평균 75점 이상·석 35세·박 40세 이하·학사(석)·석사(박)·중문 HSK 4급·영문 TOEFL 90·IELTS 6.0·서류 10종(온라인 지원서·여권·공증 학력(예정졸업증명)·공증 성적표·어학·학습계획·추천서 2통·체격검사 6개월·무범죄·지원비 영수증)·학비 중문 석 27,000·박 35,000·영문 석 33,000·박 42,000위안/년(학부 중문 17,000·영문 22,000·토목 JEP 45,000)·기숙 400위안/월·보험 800위안/년(반년 400)·체류허가 400~800·체격검사 약 400·인터넷 40/월·수도전기 80~100/월·예비입학 후 1학년 기숙사비 4,800위안·1953년·공업정보화부 직속·211·쌍일류·조선해양공학 평가 1위·핵과학기술 4위·ESI 공학 1‰·국제학생 1,000명 이상·장학금 중국정부(A·B·기관번호 10217)·국제중문교사·교급)",
      zh="哈尔滨工程大学 2027 年国际学生硕士·博士（2027 年 9 月入学·硕士 3 年·博士 4 年·中文·英文授课·4 轮申请 1 轮 2027-01-15·2 轮 2-28·3 轮 3-31·4 轮 4-30·在线申请系统·报名费 400 元不退·非中国国籍·护照 2~3 年以上·平均成绩 75 分以上·硕士 35 周岁·博士 40 周岁以下·学士（硕士）·硕士（博士）·中文 HSK 4 级·英文 TOEFL 90·IELTS 6.0·材料 10 项（在线申请表·护照·公证学历（预毕业证明）·公证成绩单·语言·学习计划·推荐信 2 封·体检记录 6 个月·无犯罪记录·报名费收据）·学费 中文 硕士 27,000·博士 35,000·英文 硕士 33,000·博士 42,000 元/年（本科 中文 17,000·英文 22,000·土木 JEP 45,000）·宿舍 400 元/月·保险 800 元/年（半年 400）·居留许可 400~800·体检约 400·网络 40/月·水电 80~100/月·预录取后缴一年级宿舍费 4,800 元·1953 年·工业和信息化部直属·211·双一流·船舶与海洋工程评估第 1·核科学与技术第 4·ESI 工程学 1‰·国际学生 1,000 余人·奖学金 中国政府（A·B·机构代码 10217）·国际中文教师·校级）",
      en="Harbin Engineering University 2027 international master's and doctorate (September 2027 entry · master's 3 years · doctorate 4 years · Chinese and English taught · four rounds: 15 January, 28 February, 31 March, 30 April 2027 · online application system · application fee 400 RMB non-refundable · non-Chinese nationality · passport valid 2–3+ years · average score 75+ · master's under 35 · doctorate under 40 · bachelor's (master's) · master's (doctorate) · Chinese HSK Level 4 · English TOEFL 90, IELTS 6.0 · 10 documents (online form · passport · notarised degree (pre-graduation proof) · notarised transcripts · language · study plan · 2 recommendation letters · medical record 6 months · non-criminal record · fee receipt) · tuition Chinese-taught master's 27,000, doctorate 35,000; English-taught master's 33,000, doctorate 42,000 RMB a year (bachelor's Chinese-taught 17,000, English-taught 22,000, Civil Engineering JEP 45,000) · dormitory 400 RMB a month · insurance 800 RMB a year (400 a half year) · residence permit 400–800 · medical check about 400 · internet 40 a month · utilities 80–100 a month · 4,800 RMB first-year dormitory fee after pre-admission · 1953 · directly under MIIT · 211 · Double First-Class · Shipbuilding and Ocean Engineering ranked 1st, Nuclear Science and Technology 4th · ESI Engineering top 1‰ · 1,000+ international students · scholarships Chinese Government (A, B, agency code 10217), International Chinese Language Teachers, university)",
      ko_note="<b>1차 2027-01-15 마감</b>(2차 2-28·3차 3-31·4차 4-30)·2027년 9월 입학 · 석 3년·박 4년·중문·영문 수업 · <b>중문 HSK 4급·영문 TOEFL 90·IELTS 6.0</b>·평균 75점 이상·석 35세·박 40세 이하 · 서류 10종(온라인 지원서·여권·공증 학력·공증 성적표·학습계획·추천서 2통·체격검사 6개월·무범죄·지원비 영수증) · <b>지원비 400위안(불환)</b>·학비 <b>중문 석 27,000·박 35,000·영문 석 33,000·박 42,000위안/년</b>·기숙 400위안/월·보험 800위안/년 · 예비입학 후 1학년 기숙사비 4,800위안 · 장학금 중국정부(A·B·기관번호 10217)·국제중문교사·교급",
      zh_note="<b>1 轮 2027-01-15 截止</b>（2 轮 2-28·3 轮 3-31·4 轮 4-30）·2027 年 9 月入学 · 硕士 3 年·博士 4 年·中文·英文授课 · <b>中文 HSK 4 级·英文 TOEFL 90·IELTS 6.0</b>·平均成绩 75 分以上·硕士 35 周岁·博士 40 周岁以下 · 材料 10 项（在线申请表·护照·公证学历·公证成绩单·学习计划·推荐信 2 封·体检记录 6 个月·无犯罪记录·报名费收据） · <b>报名费 400 元（不退）</b>·学费 <b>中文 硕士 27,000·博士 35,000·英文 硕士 33,000·博士 42,000 元/年</b>·宿舍 400 元/月·保险 800 元/年 · 预录取后缴一年级宿舍费 4,800 元 · 奖学金 中国政府（A·B·机构代码 10217）·国际中文教师·校级",
      en_note="<b>Round 1 closes 15 January 2027</b> (round 2 28 Feb · round 3 31 Mar · round 4 30 Apr) · September 2027 entry · master's 3 years, doctorate 4 years · Chinese and English taught · <b>Chinese HSK Level 4 · English TOEFL 90, IELTS 6.0</b> · average score 75+ · master's under 35, doctorate under 40 · 10 documents (online form · passport · notarised degree · notarised transcripts · study plan · 2 recommendation letters · medical record 6 months · non-criminal record · fee receipt) · <b>application fee 400 RMB (non-refundable)</b> · tuition <b>Chinese-taught master's 27,000, doctorate 35,000; English-taught master's 33,000, doctorate 42,000 RMB a year</b> · dormitory 400 RMB a month · insurance 800 RMB a year · 4,800 RMB first-year dormitory fee after pre-admission · scholarships Chinese Government (A, B, agency code 10217), International Chinese Language Teachers, university"),
 dict(slug="gxu-language-2027", cafe=240, order=240, date="2027-07-01",
      ko_rot="광서대 2027 가을 중국어 연수", zh_rot="广西大学 2027 秋季汉语进修", en_rot="Guangxi University Autumn 2027 Chinese",
      ko_date="2027년 7월 1일", zh_date="2027年7月1日", en_date="1 July 2027",
      ko="광서대 2027 가을학기 중국어 연수(비학위·18주·주 22학시(필수 18+선택 2~4)·2027-09-08~2028-01 중순·신청 마감 2027-07-01·비중국 국적·만 18~30세·무범죄·건강·HSK 불요·도착 후 시험으로 초급 A(HSK 1~2)·중급 B(HSK 3~5)·고급 C(HSK 6~7) 편성·서류(여권 사본·학교 지정 양식 체격 건강 증명·무범죄 기록 증명·학습·전학 증명)·학비 1년 10,500·한 학기 5,250위안·신청비 200·보험료 800위안/학년·기숙 1인실 8,000·2인실 4,000·4인실 1,550위안/년·모두 도착 후 납부·1928년·난닝·광시 유일 211·쌍일류·부구합건·학력과정 진학 계획 우선)",
      zh="广西大学 2027 秋季学期汉语进修（非学历·18 周·每周 22 学时（必修 18+选修 2~4）·2027-09-08~2028-01 中旬·申请截止 2027-07-01·非中国国籍·18~30 周岁·无犯罪记录·身心健康·HSK 无要求·到校后考试分初级 A（HSK 1~2）·中级 B（HSK 3~5）·高级 C（HSK 6~7）·材料（护照复印件·学校指定格式健康证明·无犯罪记录证明·学习·转学证明）·学费 一年 10,500·一学期 5,250 元·报名费 200·保险费 800 元/学年·宿舍 单人间 8,000·双人间 4,000·四人间 1,550 元/年·均到校后缴纳·1928 年·南宁·广西唯一 211·双一流·部区合建·学位课程衔接优先）",
      en="Guangxi University 2027 autumn Chinese Language Programme (non-degree · 18 weeks · 22 class hours a week (18 compulsory + 2–4 elective) · 8 September 2027 – mid-January 2028 · application closes 1 July 2027 · non-Chinese nationality · aged 18–30 · no criminal record · physically and mentally healthy · no HSK requirement · placement test on arrival: Beginner A (HSK 1–2), Intermediate B (HSK 3–5), Advanced C (HSK 6–7) · documents (passport copy · health certificate on the university form · non-criminal record · study or transfer certificate) · tuition 10,500 RMB a year, 5,250 a semester · application fee 200 · insurance 800 RMB a school year · dormitory single 8,000, double 4,000, quad 1,550 RMB a year · all paid after arrival · 1928 · Nanning · Guangxi's only 211 · Double First-Class · co-built by the MOE and Guangxi · priority for those continuing to a degree)",
      ko_note="<b>2027-07-01 마감</b>·2027-09-08~2028-01 중순·18주·주 22학시 · <b>HSK 불요</b>·만 18~30세·비중국 국적 · 도착 후 시험으로 초급 A(HSK 1~2)·중급 B(HSK 3~5)·고급 C(HSK 6~7) · 서류(여권 사본·체격 건강 증명·무범죄 기록 증명·학습·전학 증명) · 학비 <b>연 10,500·학기 5,250위안</b>·신청비 200·보험료 800위안/학년·기숙 1인 8,000·2인 4,000·4인 1,550위안/년 · <b>모두 도착 후 납부</b>",
      zh_note="<b>2027-07-01 截止</b>·2027-09-08~2028-01 中旬·18 周·每周 22 学时 · <b>不设 HSK 要求</b>·18~30 周岁·非中国国籍 · 到校后考试分初级 A（HSK 1~2）·中级 B（HSK 3~5）·高级 C（HSK 6~7） · 材料（护照复印件·健康证明·无犯罪记录证明·学习·转学证明） · 学费 <b>一年 10,500·一学期 5,250 元</b>·报名费 200·保险费 800 元/学年·宿舍 单人间 8,000·双人间 4,000·四人间 1,550 元/年 · <b>均到校后缴纳</b>",
      en_note="<b>Deadline 1 July 2027</b> · 8 September 2027 – mid-January 2028 · 18 weeks, 22 class hours a week · <b>no HSK requirement</b> · aged 18–30 · non-Chinese nationality · placement test on arrival into Beginner A (HSK 1–2), Intermediate B (HSK 3–5), Advanced C (HSK 6–7) · documents (passport copy · health certificate · non-criminal record · study or transfer certificate) · tuition <b>10,500 RMB a year, 5,250 a semester</b> · application fee 200 · insurance 800 RMB a school year · dormitory single 8,000, double 4,000, quad 1,550 RMB a year · <b>all paid after arrival</b>"),
]

U = []

SHORT = {
    'cumtb-grad-2027': ('중국광업대(베이징) 대학원', '中国矿业大学（北京） 研究生', 'CUMT Beijing graduate'),
    'heu-grad-2027': ('하얼빈공정대 대학원', '哈尔滨工程大学 研究生', 'Harbin Engineering University graduate'),
    'gxu-language-2027': ('광서대 가을 중국어 연수', '广西大学 秋季汉语进修', 'Guangxi University autumn Chinese'),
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
        d['version'] = '2026-12-29e'
        d['updated'] = '2026-12-29 23:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
