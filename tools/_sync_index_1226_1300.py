# -*- coding: utf-8 -*-
"""2026-12-26 13:00 동기화 — 3개 언어 첫 화면에 신규 4곳(카페 V6Iw/136~139) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="cupes-csc-2027", cafe=136, date="2027-03-10",
      ko_rot="수도체육학원 2027-2028 CSC 고수평", zh_rot="首都体育学院 2027-2028 CSC 高水平", en_rot="Capital University of Physical Education and Sports 2027/2028 CSC High-Level",
      ko_date="2027년 3월 10일", zh_date="2027年3月10日", en_date="10 March 2027",
      ko="수도체육학원 2027-2028 중국정부장학금 고수평(즉시~2027-03-10 마감·기관 10029·B류·CSC 시스템·석·박·2027년 9월 개학·전일제 전액: 학비·숙소비·생활비·종합의료보험(국제 항공 여비 제외)·석사 HSK 4급 이상(5급 이상 우선)·박사 HSK 5급 이상(6급 이상 우선)·석 35·박 40세 이하·학습계획 1,000자 이상·추천서 2부·체격검사표 6개월·무범죄 기록 6개월·CSC 심사 후 입학통지서·JW201)",
      zh="首都体育学院 2027/2028 年中国政府奖学金「高水平研究生」项目（即日起至 2027-03-10 截止·机构编号 10029·B 类·CSC 系统·硕士·博士·2027 年 9 月开学·全日制全额：学费·住宿费·生活费·综合医疗保险费（不含国际旅费）·硕士 HSK 4 级（5 级及以上优先）·博士 HSK 5 级（6 级及以上优先）·硕士一般不超过 35 岁·博士一般不超过 40 岁·学习计划 1,000 字以上·推荐信 2 封·《外国人体格检查表》6 个月·无犯罪记录·CSC 专家评审后录取通知书·JW201）",
      en="Capital University of Physical Education and Sports 2027/2028 Chinese Government Scholarship High-Level Graduate Programme (open now to 10 March 2027 · agency number 10029 · Type B · CSC system · master's and PhD · classes start September 2027 · full-time full scholarship: tuition, accommodation, stipend, comprehensive medical insurance (international airfare excluded) · master's HSK Level 4 (Level 5 or above preferred), PhD HSK Level 5 (Level 6 or above preferred) · master's generally under 35, PhD under 40 · study plan 1,000+ characters · two recommendation letters · Foreigner Physical Examination Form 6 months · non-criminal record · CSC expert review, admission letter and JW201)",
      ko_note="CSC 고수평(B) <b>즉시~2027-03-10 截止</b> · 기관 <b>10029</b> · 석·박·<b>2027년 9월 개학</b> · <b>석사 HSK 4급·박사 HSK 5급</b> · 석 35·박 40세 이하 · 학비·숙소비·생활비·보험 (국제 항공 여비 제외) · 학습계획 1,000자 이상·추천서 2통·체검 6개월 · CSC 심사 후 입학통지서·JW201",
      zh_note="CSC 高水平（B 类）<b>即日起至 2027-03-10 截止</b> · 机构 <b>10029</b> · 硕士·博士·<b>2027 年 9 月开学</b> · <b>硕士 HSK 4 级·博士 HSK 5 级</b> · 硕士 35·博士 40 周岁 · 免学费·住宿费·生活费·综合医疗保险（不含国际旅费）· 学习计划 1,000 字以上·推荐信 2 封·体检 6 个月 · CSC 专家评审后录取通知书·JW201",
      en_note="CSC High-Level (Type B) <b>open now to 10 March 2027</b> · agency <b>10029</b> · master's and PhD · <b>classes start September 2027</b> · <b>HSK Level 4 for master's, Level 5 for PhD</b> · master's under 35, PhD under 40 · tuition, accommodation, stipend, insurance (international airfare excluded) · study plan 1,000+ characters, two recommendation letters, medical check 6 months · CSC expert review, admission letter and JW201"),
 dict(slug="cust-csc-2027", cafe=137, date="2027-02-28",
      ko_rot="장춘리공대 2027 CSC 고수평", zh_rot="长春理工大学 2027 CSC 高水平", en_rot="Changchun University of Science and Technology 2027 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="장춘리공대 2027 중국정부장학금 고수평(2027-02-28 마감·기관 10186·B류·CSC 시스템·석·박·3~4년·수업 언어 중문·영문·중문 HSK 4급 210 또는 5급 180 / 영문 TOEFL 80·IELTS 6.0·석 35·박 40세 이하·학비·숙소비·종합의료보험·생활비 석 3,000·박 3,500위안·학습계획 1,000단어 이상(중방 지도교사 서명)·박사 논문 1편 이상·추천서 2통(2026-09-01 이후)·여권 2028년 7월 이후·예체능 특기 우대·5월 중순 입학통지서·JW201)",
      zh="长春理工大学 2027 年中国政府奖学金「高水平研究生」项目（2027-02-28 截止·机构编号 10186·B 类·CSC 系统·硕士·博士·学制 3~4 年·授课语言 中文或英文·中文 HSK 4 级 210 或 HSK 5 级 180 / 英文 TOEFL 80·IELTS 6.0·硕士 35·博士 40 周岁·免学费·住宿费·综合医疗保险·生活费 硕士 3,000·博士 3,500 元/月·学习计划 1,000 词以上（中方导师签字）·博士须论文 1 篇以上·推荐信 2 封（2026-09-01 以后）·护照有效期 2028 年 7 月以后·艺术体育特长优先·5 月中旬录取通知书·JW201）",
      en="Changchun University of Science and Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 28 February 2027 · agency number 10186 · Type B · CSC system · master's and PhD · 3-4 years · taught in Chinese or English · Chinese: HSK Level 4 at 210 or HSK Level 5 at 180 / English: TOEFL 80, IELTS 6.0 · master's under 35, PhD under 40 · tuition, accommodation, comprehensive medical insurance, stipend 3,000 master's / 3,500 PhD RMB a month · study plan 1,000+ words (signed by a Chinese supervisor) · PhD needs at least one published paper · two recommendation letters (after 1 September 2026) · passport valid beyond July 2028 · arts and sports talents preferred · admission letter and JW201 in mid-May)",
      ko_note="CSC 고수평(B) <b>2027-02-28 截止</b> · 기관 <b>10186</b> · 석·박·3~4년·중문·영문 수업 · <b>중문 HSK 4급 210 또는 5급 180</b> / 영문 TOEFL 80·IELTS 6.0 · 석 35·박 40세 이하 · 학비·숙소비·보험·<b>생활비 석 3,000·박 3,500위안</b> · 학습계획 1,000단어 이상 (중방 지도교사 서명)·박사 논문 1편 이상·추천서 2통 (2026-09-01 이후)·여권 2028년 7월 이후 · 예체능 특기 우대",
      zh_note="CSC 高水平（B 类）<b>2027-02-28 截止</b> · 机构 <b>10186</b> · 硕士·博士·3~4 年·中文或英文授课 · <b>中文 HSK 4 级 210 或 HSK 5 级 180</b> / 英文 TOEFL 80·IELTS 6.0 · 硕士 35·博士 40 周岁 · 免学费·住宿费·保险·<b>生活费 硕士 3,000·博士 3,500 元/月</b> · 学习计划 1,000 词以上（中方导师签字）·博士须论文 1 篇以上·推荐信 2 封（2026-09-01 以后）·护照 2028 年 7 月以后 · 艺术体育特长优先",
      en_note="CSC High-Level (Type B) <b>deadline 28 February 2027</b> · agency <b>10186</b> · master's and PhD, 3-4 years, Chinese or English-taught · <b>Chinese: HSK Level 4 at 210 or HSK Level 5 at 180</b> / English: TOEFL 80, IELTS 6.0 · master's under 35, PhD under 40 · tuition, accommodation, insurance, <b>stipend 3,000 master's / 3,500 PhD RMB a month</b> · study plan 1,000+ words (signed by a Chinese supervisor), PhD needs one published paper, two recommendation letters (after 1 September 2026), passport valid beyond July 2028 · arts and sports talents preferred"),
 dict(slug="neau-csc-2027", cafe=138, date="2027-03-15",
      ko_rot="동북농업대 2027 CSC 고수평", zh_rot="东北农业大学 2027 CSC 高水平", en_rot="Northeast Agricultural University 2027 CSC High-Level",
      ko_date="2027년 3월 15일", zh_date="2027年3月15日", en_date="15 March 2027",
      ko="동북농업대 2027 중국정부장학금 고수평(2026-11-01~2027-03-15·기관 10224·B류·NEAU 시스템 + CSC 시스템 두 곳 모두 신청·석 3년 중문 / 박 4년 중문·영문·중문 HSK 4급 / 영문 TOEFL 95·IELTS 6.5·석 35·박 40세 이하·학비·교내 숙소비·종합의료보험·생활비 석 3,000·박 3,500위안·학습계획 중문 1,000자·영문 1,000단어 이상(박사 중방 지도교사 서명)·추천서 2통·여권 2027년 9월 이후·체검 6개월·무범죄 6개월·예비입학 자료 CSC 추가 업로드)",
      zh="东北农业大学 2027 年中国政府奖学金「高水平研究生」项目（2026-11-01~2027-03-15·机构编号 10224·B 类·NEAU 系统 + CSC 系统 两个系统都要申请·硕士 3 学年中文 / 博士 4 学年中文或英文·中文 HSK 4 级 / 英文 TOEFL 95·IELTS 6.5·硕士 35·博士 40 周岁·免学费·校内住宿费·综合医疗保险·津贴 硕士 3,000·博士 3,500 元/月·学习计划 中文 1,000 字或英文 1,000 词以上（博士须中方导师签字）·推荐信 2 封·护照有效期晚于 2027 年 9 月·体检 6 个月·无犯罪 6 个月·预录取材料上传 CSC 系统）",
      en="Northeast Agricultural University 2027 Chinese Government Scholarship High-Level Graduate Programme (1 November 2026 to 15 March 2027 · agency number 10224 · Type B · both the NEAU system and the CSC system required · master's 3 years Chinese / PhD 4 years Chinese or English · Chinese: HSK Level 4 / English: TOEFL 95, IELTS 6.5 · master's under 35, PhD under 40 · tuition, on-campus accommodation, comprehensive medical insurance, stipend 3,000 master's / 3,500 PhD RMB a month · study plan 1,000+ Chinese characters or 1,000+ English words (PhD signed by a Chinese supervisor) · two recommendation letters · passport valid after September 2027 · medical check 6 months · non-criminal record 6 months · pre-admission documents uploaded to the CSC system)",
      ko_note="CSC 고수평(B) <b>2026-11-01~2027-03-15 申请</b> · 기관 <b>10224</b> · <b>NEAU 시스템 + CSC 시스템 두 곳 모두</b> · 석 3년·중문 / 박 4년·중문·영문 · <b>중문 HSK 4급 / 영문 TOEFL 95·IELTS 6.5</b> · 석 35·박 40세 이하 · 학비·교내 숙소비·보험·<b>생활비 석 3,000·박 3,500위안</b> · 학습계획 중문 1,000자·영문 1,000단어 이상 (박사 중방 지도교사 서명)·추천서 2통·여권 2027년 9월 이후·체검 6개월·무범죄 6개월 · 예비입학 자료 CSC 추가 업로드",
      zh_note="CSC 高水平（B 类）<b>2026-11-01~2027-03-15 申请</b> · 机构 <b>10224</b> · <b>NEAU 系统 + CSC 系统 两个系统都要申请</b> · 硕士 3 年·中文 / 博士 4 年·中文或英文 · <b>中文 HSK 4 级 / 英文 TOEFL 95·IELTS 6.5</b> · 硕士 35·博士 40 周岁 · 免学费·校内住宿费·保险·<b>津贴 硕士 3,000·博士 3,500 元/月</b> · 学习计划 中文 1,000 字或英文 1,000 词以上（博士须中方导师签字）·推荐信 2 封·护照 2027 年 9 月以后·体检 6 个月·无犯罪 6 个月 · 预录取材料上传 CSC 系统",
      en_note="CSC High-Level (Type B) <b>apply 1 November 2026 to 15 March 2027</b> · agency <b>10224</b> · <b>both the NEAU system and the CSC system required</b> · master's 3 years Chinese / PhD 4 years Chinese or English · <b>Chinese: HSK Level 4 / English: TOEFL 95, IELTS 6.5</b> · master's under 35, PhD under 40 · tuition, on-campus accommodation, insurance, <b>stipend 3,000 master's / 3,500 PhD RMB a month</b> · study plan 1,000+ Chinese characters or 1,000+ English words (PhD signed by a Chinese supervisor), two recommendation letters, passport valid after September 2027, medical check 6 months, non-criminal record 6 months · pre-admission documents uploaded to the CSC system"),
 dict(slug="tufe-csc-2027", cafe=139, date="2027-02-20",
      ko_rot="천진재경대 2027 CSC 고수평", zh_rot="天津财经大学 2027 CSC 高水平", en_rot="Tianjin University of Finance and Economics 2027 CSC High-Level",
      ko_date="2027년 2월 20일", zh_date="2027年2月20日", en_date="20 February 2027",
      ko="천진재경대 2027 중국정부장학금 고수평(학교 2026-11-01~2027-02-20·CSC 2027-01-01~02-20 마감·기관 10070·B류·학교 국제학생 서비스 플랫폼 + CSC 시스템 두 곳 모두 신청·석·박·중문 수업·3년·HSK 5급·석 35·박 40세 이하·학비·교내 숙소·종합의료보험·생활비 석 3,000·박 3,500위안·학습계획 1,000자 이상·추천서 2통·체검 6개월·무범죄 6개월·필기·면접 심사·3월 말 추천 명단·7월 말 입학통지서·JW201·HSK 4급은 1년 중국어 보충)",
      zh="天津财经大学 2027 年中国政府奖学金「高水平研究生」项目（学校平台 2026-11-01~2027-02-20·CSC 系统 2027-01-01~02-20 截止·机构编号 10070·B 类·学校国际学生服务平台 + CSC 系统 两个系统都要申请·硕士·博士·汉语授课·3 年·HSK 5 级·硕士 35·博士 40 周岁·免学费·校内住宿·综合医疗保险·生活费 硕士 3,000·博士 3,500 元/月·学习计划 1,000 字以上·推荐信 2 封·体检 6 个月·无犯罪 6 个月·笔试·面试评审·3 月底推荐名单·7 月底录取通知书·JW201·HSK 4 级增加 1 年汉语补习）",
      en="Tianjin University of Finance and Economics 2027 Chinese Government Scholarship High-Level Graduate Programme (university platform 1 November 2026 to 20 February 2027 · CSC system 1 January to 20 February 2027 · agency number 10070 · Type B · both the university platform and the CSC system required · master's and PhD · Chinese-taught · 3 years · HSK Level 5 · master's under 35, PhD under 40 · tuition, on-campus accommodation, comprehensive medical insurance, stipend 3,000 master's / 3,500 PhD RMB a month · study plan 1,000+ words · two recommendation letters · medical check 6 months · non-criminal record 6 months · written and interview assessment · nominee list end-March · admission letter and JW201 end-July · HSK Level 4 adds one year of Chinese preparation)",
      ko_note="CSC 고수평(B) <b>학교 2026-11-01~2027-02-20 · CSC 2027-01-01~02-20 截止</b> · 기관 <b>10070</b> · <b>학교 플랫폼 + CSC 시스템 두 곳 모두</b> · 석·박·중문 수업·3년 · <b>HSK 5급</b> · 석 35·박 40세 이하 · 학비·교내 숙소·보험·<b>생활비 석 3,000·박 3,500위안</b> · 학습계획 1,000자 이상·추천서 2통·체검 6개월·무범죄 6개월 · 필기·면접 심사 → 3월 말 추천 명단 → 7월 말 입학통지서·JW201 · HSK 4급은 1년 중국어 보충",
      zh_note="CSC 高水平（B 类）<b>学校 2026-11-01~2027-02-20 · CSC 2027-01-01~02-20 截止</b> · 机构 <b>10070</b> · <b>学校平台 + CSC 系统 两个系统都要申请</b> · 硕士·博士·汉语授课·3 年 · <b>HSK 5 级</b> · 硕士 35·博士 40 周岁 · 免学费·校内住宿·保险·<b>生活费 硕士 3,000·博士 3,500 元/月</b> · 学习计划 1,000 字以上·推荐信 2 封·体检 6 个月·无犯罪 6 个月 · 笔试·面试评审 → 3 月底推荐名单 → 7 月底录取通知书·JW201 · HSK 4 级增加 1 年汉语补习",
      en_note="CSC High-Level (Type B) <b>university platform 1 November 2026 to 20 February 2027 · CSC system 1 January to 20 February 2027</b> · agency <b>10070</b> · <b>both the university platform and the CSC system required</b> · master's and PhD, Chinese-taught, 3 years · <b>HSK Level 5</b> · master's under 35, PhD under 40 · tuition, on-campus accommodation, insurance, <b>stipend 3,000 master's / 3,500 PhD RMB a month</b> · study plan 1,000+ words, two recommendation letters, medical check 6 months, non-criminal record 6 months · written and interview assessment → nominee list end-March → admission letter and JW201 end-July · HSK Level 4 adds one year of Chinese preparation"),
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
    short = {
        'cupes-csc-2027': ('수도체육학원 CSC 고수평', '首都体育学院 CSC 高水平', 'Capital University of Physical Education and Sports CSC High-Level'),
        'cust-csc-2027': ('장춘리공대 CSC 고수평', '长春理工大学 CSC 高水平', 'Changchun University of Science and Technology CSC High-Level'),
        'neau-csc-2027': ('동북농업대 CSC 고수평', '东北农业大学 CSC 高水平', 'Northeast Agricultural University CSC High-Level'),
        'tufe-csc-2027': ('천진재경대 CSC 고수평', '天津财经大学 CSC 高水平', 'Tianjin University of Finance and Economics CSC High-Level'),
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
        d['version'] = '2026-12-26b'
        d['updated'] = '2026-12-26 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
