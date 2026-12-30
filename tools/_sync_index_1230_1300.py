# -*- coding: utf-8 -*-
"""2026-12-30 13:00 동기화 — 3개 언어 첫 화면에 신규 1곳(카페 V6Iw/253) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 4건을 더해 version 을 2026-12-30f 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="fudan-igpp-2027", cafe=254, order=254, date="2027-03-31",
         ko_rot="복단대 글로벌공공정책연구원 2027 석·박사", zh_rot="复旦大学 全球公共政策研究院 2027 硕博", en_rot="Fudan Institute for Global Public Policy 2027 Master's and PhD",
         ko_date="2027년 3월 31일", zh_date="2027年3月31日", en_date="31 March 2027",
         ko="복단대 글로벌공공정책연구원 2027 외국인 석·박사(전영어 6개 과정—GPE·GSP 복단-LSE 복수석사·MGPP·IMPA·DGPP·DGPPG·2차 2027-03-31 마감·1차 2026-12-10 마감·장학금은 1차만·MGPP 100,000위안/년·IMPA 120,000위안/년·2년 240,000위안·지원비 800위안 불환·IELTS 6.5·TOEFL 90·Duolingo 110·PTE 61·석사 2년·박사 4년·서류 9종·추천서 2통·중국정부장학금 B류 기관코드 10246·상하이시·복단 국제학생 장학금·등록 8월 말~9월 초)",
         zh="复旦大学全球公共政策研究院 2027 年外国留学生硕士·博士（6 个全英文项目—GPE·GSP 复旦-LSE 双硕士·MGPP·IMPA·DGPP·DGPPG·第二批 2027-03-31 截止·第一批 2026-12-10 已截止·奖学金只在第一批·MGPP 100,000 元/年·IMPA 120,000 元/年（2 年 240,000 元）·申请费 800 元不退·IELTS 6.5·TOEFL 90·Duolingo 110·PTE 61·硕士 2 年·博士 4 年·材料 9 项·推荐信 2 封·中国政府奖学金 B 类机构代码 10246·上海市政府及复旦国际学生奖学金·注册 8 月底~9 月初）",
         en="Fudan University Institute for Global Public Policy 2027 master's and PhD for international students (six English-taught programmes — GPE · GSP Fudan–LSE double degrees · MGPP · IMPA · DGPP · DGPPG · round 2 closes 31 March 2027 · round 1 closed 10 December 2026 · scholarships only in round 1 · MGPP 100,000 RMB a year · IMPA 120,000 RMB a year (240,000 for two years) · application fee 800 RMB non-refundable · IELTS 6.5 · TOEFL 90 · Duolingo 110 · PTE 61 · master's 2 years · PhD 4 years · nine documents · two recommendation letters · CSC Type B agency code 10246 · Shanghai Government and Fudan international student scholarships · registration late August to early September)",
         ko_note="<b>2차 2027-03-31 마감</b>·1차 2026-12-10(장학금은 1차만)·<b>전영어 6개 과정</b>(GPE·GSP 복단-LSE 복수석사·MGPP·IMPA·DGPP·DGPPG) · 석 2년·박 4년 · <b>IELTS 6.5·TOEFL 90·Duolingo 110·PTE 61</b> · 학비 <b>MGPP 100,000·IMPA 120,000위안/년</b>·지원비 800위안 불환 · 서류 9종·추천서 2통",
         zh_note="<b>第二批 2027-03-31 截止</b>·第一批 2026-12-10（奖学金只在第一批）·<b>全英文 6 个项目</b>（GPE·GSP 复旦-LSE 双硕士·MGPP·IMPA·DGPP·DGPPG） · 硕士 2 年·博士 4 年 · <b>IELTS 6.5·TOEFL 90·Duolingo 110·PTE 61</b> · 学费 <b>MGPP 100,000·IMPA 120,000 元/年</b>·申请费 800 元不退 · 材料 9 项·推荐信 2 封",
         en_note="<b>Round 2 closes 31 March 2027</b> · round 1 10 December 2026 (scholarships only in round 1) · <b>six English-taught programmes</b> (GPE · GSP Fudan–LSE double degrees · MGPP · IMPA · DGPP · DGPPG) · master's 2 years · PhD 4 years · <b>IELTS 6.5 · TOEFL 90 · Duolingo 110 · PTE 61</b> · tuition <b>MGPP 100,000 · IMPA 120,000 RMB a year</b> · application fee 800 RMB non-refundable · nine documents · two recommendation letters"),
    dict(slug="tsinghua-pbcsf-mba-2027", cafe=255, order=255, date="2027-02-28",
         ko_rot="칭화대 오도구 금융대학원 2027 금융MBA", zh_rot="清华大学 五道口金融学院 2027 金融 MBA", en_rot="Tsinghua PBC School of Finance 2027 Finance MBA",
         ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
         ko="칭화대 오도구 금융대학원 2027 국제학생 금융MBA(칭화-코넬 복수학위·비전일제 2년·중영 이중언어·2027-02-28 13:00 마감·2027년 9월 개강·학사 후 3년 또는 석·박사 후 2년 전일제 경력·학비 칭화 351,000위안+코넬 56,870달러·GMAT·GRE 3-01까지·I-20 영어 TOEFL 80·IELTS 7.0·Duolingo 105·English3 3.5(6-01까지)·칭화·코넬 공동 면접·지원비 온라인·HSK 6급 요구 가능·두 차례 코넬 연수 각 약 2주)",
         zh="清华大学五道口金融学院 2027 年国际学生金融 MBA（清华-康奈尔双学位·非全日制 2 年·中英双语·2027-02-28 13:00 截止·2027 年 9 月开学·学士后 3 年或硕士·博士后 2 年全职经历·学费清华 351,000 元 + 康奈尔 56,870 美元·GMAT·GRE 3-01 前·I-20 英语 TOEFL 80·IELTS 7.0·Duolingo 105·English3 3.5（6-01 前）·清华·康奈尔联合面试·申请费在线·必要时要求 HSK 6 级·两次康奈尔学习各约 2 周）",
         en="Tsinghua University PBC School of Finance 2027 Finance MBA for international students (Tsinghua–Cornell double degree · two years part-time · Chinese and English · closes 28 February 2027 at 13:00 · starts September 2027 · 3 years' full-time work after a bachelor's or 2 after a master's or PhD · tuition Tsinghua 351,000 RMB + Cornell 56,870 USD · GMAT or GRE by 1 March · English for I-20: TOEFL 80 · IELTS 7.0 · Duolingo 105 · English3 3.5 by 1 June · joint Tsinghua–Cornell interview · application fee online · HSK Level 6 may be required · two Cornell stays of about two weeks each)",
         ko_note="<b>2027-02-28 13:00 마감</b>·<b>칭화-코넬 복수학위 금융MBA</b>·비전일제 2년·중영 이중언어 · <b>학사 후 3년·석·박사 후 2년 전일제 경력</b> · 학비 <b>칭화 351,000위안+코넬 56,870달러</b> · GMAT·GRE 3-01까지·I-20 영어 6-01까지(TOEFL 80·IELTS 7.0) · 공동 면접 · 두 차례 코넬 연수",
         zh_note="<b>2027-02-28 13:00 截止</b>·<b>清华-康奈尔双学位金融 MBA</b>·非全日制 2 年·中英双语 · <b>学士后 3 年·硕士博士后 2 年全职经历</b> · 学费 <b>清华 351,000 元 + 康奈尔 56,870 美元</b> · GMAT·GRE 3-01 前·I-20 英语 6-01 前（TOEFL 80·IELTS 7.0） · 联合面试 · 两次康奈尔学习",
         en_note="<b>Closes 28 February 2027 at 13:00</b> · <b>Tsinghua–Cornell double-degree Finance MBA</b> · two years part-time · Chinese and English · <b>3 years' full-time work after a bachelor's, 2 after a master's or PhD</b> · tuition <b>Tsinghua 351,000 RMB + Cornell 56,870 USD</b> · GMAT or GRE by 1 March · English for I-20 by 1 June (TOEFL 80 · IELTS 7.0) · joint interview · two Cornell stays"),
    dict(slug="fudan-econ-2027", cafe=256, order=256, date="2027-03-31",
         ko_rot="복단대 경제학원 2027 전공석사 5개 전공", zh_rot="复旦大学 经济学院 2027 专业硕士", en_rot="Fudan School of Economics 2027 Professional Master's",
         ko_date="2027년 3월 31일", zh_date="2027年3月31日", en_date="31 March 2027",
         ko="복단대 경제학원 2027 전공석사 5개 전공(중국어 수업·금융·세무·국제비즈니스·보험·자산평가·2년·2차 2027-03-31 마감·1차 2026-12-10 마감·장학금은 1차만·학비 2년 258,000위안·지원비 800위안 불환·HSK 5급 240 또는 6급 180·학부 경제·경영 관련 전공·서류 10종·추천서 2통·결과 1차 3월 상순·2차 6월 하순·중국정부장학금 고수평·상하이시 장학금 1차만)",
         zh="复旦大学经济学院 2027 年专业硕士 5 个专业（中文授课·金融·税务·国际商务·保险·资产评估·2 年·第二批 2027-03-31 截止·第一批 2026-12-10 已截止·奖学金只在第一批·学费 2 年 258,000 元·申请费 800 元不退·HSK 5 级 240 或 6 级 180·本科须经济·管理相关专业·材料 10 项·推荐信 2 封·结果第一批 3 月上旬·第二批 6 月下旬·中国政府奖学金高水平·上海市政府奖学金只在第一批）",
         en="Fudan University School of Economics 2027 professional master's, five programmes (Chinese-taught · finance · taxation · international business · insurance · asset valuation · 2 years · round 2 closes 31 March 2027 · round 1 closed 10 December 2026 · scholarships only in round 1 · tuition 258,000 RMB for two years · application fee 800 RMB non-refundable · HSK Level 5 at 240 or Level 6 at 180 · bachelor's in economics or management-related field · ten documents · two recommendation letters · results early March / late June · CSC High-Level and Shanghai Government scholarships only in round 1)",
         ko_note="<b>2차 2027-03-31 마감</b>·1차 2026-12-10(장학금은 1차만)·<b>전공석사 5개(금융·세무·국제비즈니스·보험·자산평가)</b>·중국어 수업·2년 · <b>HSK 5급 240 또는 6급 180</b>·학부 경제·경영 관련 · 학비 <b>2년 258,000위안</b>·지원비 800위안 불환 · 서류 10종·추천서 2통",
         zh_note="<b>第二批 2027-03-31 截止</b>·第一批 2026-12-10（奖学金只在第一批）·<b>专业硕士 5 个（金融·税务·国际商务·保险·资产评估）</b>·中文授课·2 年 · <b>HSK 5 级 240 或 6 级 180</b>·本科须经济·管理相关 · 学费 <b>2 年 258,000 元</b>·申请费 800 元不退 · 材料 10 项·推荐信 2 封",
         en_note="<b>Round 2 closes 31 March 2027</b> · round 1 10 December 2026 (scholarships only in round 1) · <b>five professional master's programmes (finance · taxation · international business · insurance · asset valuation)</b> · Chinese-taught · 2 years · <b>HSK Level 5 at 240 or Level 6 at 180</b> · bachelor's in economics or management-related field · tuition <b>258,000 RMB for two years</b> · application fee 800 RMB non-refundable · ten documents · two recommendation letters"),
    dict(slug="hrbust-grad-2027", cafe=257, order=257, date="2027-06-15",
         ko_rot="하얼빈이공대 2027 국제학생 석·박사", zh_rot="哈尔滨理工大学 2027 国际学生硕博", en_rot="Harbin University of Science and Technology 2027 Master's and PhD",
         ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
         ko="하얼빈이공대학교 2027 국제학생 석·박사(석·박 3년·2027-06-15 마감·2027년 8월 말 입학·학비 석 21,000·박 30,000위안/년·기숙 1인 30·3인 2실 1인 25·2인 20위안/일·보험 1,000위안/년·HSK 4급 180·영어 능력 증명·석 35세·박 40세 이하·원 중국 국적 4년+해외 2년·서류 11종·추천서 2통·지도교수 수락 확인서 필수·영어 수업 석사 7개(전기·계기·정보통신·통신·컴퓨터·재료·수학)·국제협력교류처→학원→연구생처 3단계 심사·7월 중순 입학허가서·JW202)",
         zh="哈尔滨理工大学 2027 年国际学生硕士·博士（硕士·博士 3 年·2027-06-15 截止·2027 年 8 月底入学·学费硕士 21,000·博士 30,000 元/年·宿舍 1 人室 30·3 人 2 室中 1 人室 25·2 人室 20 元/天·保险 1,000 元/年·HSK 4 级 180·英语能力证明·硕士 35 岁·博士 40 岁以下·原中国国籍 4 年+国外 2 年·材料 11 项·推荐信 2 封·导师接收确认书必需·英文授课硕士 7 个（电气·仪器·信息通信·通信·计算机·材料·数学）·国际交流合作处→学院→研究生院三级审核·7 月中旬录取通知书·JW202）",
         en="Harbin University of Science and Technology 2027 master's and PhD for international students (3 years each · closes 15 June 2027 · entry late August 2027 · tuition master's 21,000, PhD 30,000 RMB a year · dormitory single 30, single room in a three-person two-room flat 25, twin 20 RMB a day · insurance 1,000 RMB a year · HSK Level 4 at 180 · English proficiency certificate · master's under 35, PhD under 40 · former Chinese nationals 4 years plus 2 years abroad · 11 documents · two recommendation letters · supervisor acceptance confirmation required · seven English-taught master's (electrical · instrumentation · information and communication · communications · computing · materials · mathematics) · three-stage review · admission letter and JW202 in mid-July)",
         ko_note="<b>2027-06-15 마감</b>·석·박 3년·2027년 8월 말 입학 · <b>HSK 4급 180</b>·석 35세·박 40세 이하 · 학비 <b>석 21,000·박 30,000위안/년</b>·보험 1,000위안/년 · <b>서류 11종·지도교수 수락 확인서 필수</b> · 영어 수업 석사 7개(전기·계기·정보통신·통신·컴퓨터·재료·수학)",
         zh_note="<b>2027-06-15 截止</b>·硕博 3 年·2027 年 8 月底入学 · <b>HSK 4 级 180</b>·硕士 35 岁·博士 40 岁以下 · 学费 <b>硕士 21,000·博士 30,000 元/年</b>·保险 1,000 元/年 · <b>材料 11 项·导师接收确认书必需</b> · 英文授课硕士 7 个（电气·仪器·信息通信·通信·计算机·材料·数学）",
         en_note="<b>Closes 15 June 2027</b> · master's and PhD 3 years · entry late August 2027 · <b>HSK Level 4 at 180</b> · master's under 35, PhD under 40 · tuition <b>master's 21,000 · PhD 30,000 RMB a year</b> · insurance 1,000 RMB a year · <b>11 documents · supervisor acceptance confirmation required</b> · seven English-taught master's programmes (electrical · instrumentation · information and communication · communications · computing · materials · mathematics)"),
]

U = []

SHORT = {
    'fudan-igpp-2027': ('복단대 글로벌공공정책연구원 석·박사', '复旦大学 全球公共政策研究院 硕博', "Fudan IGPP master's and PhD"),
    'tsinghua-pbcsf-mba-2027': ('칭화대 오도구 금융MBA', '清华大学 五道口金融学院 金融MBA', 'Tsinghua PBCSF Finance MBA'),
    'fudan-econ-2027': ('복단대 경제학원 전공석사', '复旦大学 经济学院 专业硕士', "Fudan School of Economics master's"),
    'hrbust-grad-2027': ('하얼빈이공대 석·박사', '哈尔滨理工大学 硕博', 'Harbin Univ. of Science and Technology graduate'),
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
    TODAY = '2026-12-30'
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
        d['version'] = '2026-12-30f'
        d['updated'] = '2026-12-30 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
