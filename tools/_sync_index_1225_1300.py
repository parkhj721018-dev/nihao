# -*- coding: utf-8 -*-
"""2026-12-25 13:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/102~106) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(장학금 카드), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 슬러그는 건너뛴다.
"""
import io, os, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = [
 dict(slug="lnutcm-csc-2027", cafe=102, date="2027-03-01",
      ko_rot="요녕중의약대 2027 CSC 고수평", zh_rot="辽宁中医药大学 2027 CSC 高水平", en_rot="Liaoning University of Traditional Chinese Medicine 2027 CSC High-Level",
      ko_date="2027년 3월 1일", zh_date="2027年3月1日", en_date="1 March 2027",
      ko="요녕중의약대 2027 중국정부장학금 고수평(2027-03-01 마감·기관 10162·B류·이메일·우편 서류 2권 + CSC 시스템·중문 HSK 4급·석 2~3년·박 3~4년·전액·반액 장학·월 3,000/3,500위안·보험 800위안/년·학습계획 1,000자·추천서 2통·지도교사 수신의향서 필수·여권 2027-09 이후)",
      zh="辽宁中医药大学 2027 年中国政府奖学金高水平研究生（2027-03-01 截止·机构代码 10162·B 类·邮件与邮寄 2 卷材料 + CSC 系统·中文 HSK 4 级·硕士 2~3 年·博士 3~4 年·全额·半额奖学金·硕士 3,000·博士 3,500 元/月·保险 800 元/年·学习计划 1,000 字·推荐信 2 封·导师接收意向表必交·护照 2027-09 之后）",
      en="Liaoning University of Traditional Chinese Medicine 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 1 March 2027 · agency code 10162 · Type B · email and two posted volumes plus the CSC system · Chinese HSK Level 4 · master's 2-3 years, PhD 3-4 years · full and partial scholarships · stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · study plan 1,000+ characters · two recommendation letters · supervisor acceptance form required · passport after September 2027)",
      ko_note="CSC 고수평(B) <b>2027-03-01 截止</b> · 기관 <b>10162</b> · <b>이메일·우편 서류 2권 + CSC 시스템</b> · 중문 HSK 4급 · 석 2~3년·박 3~4년 · 전액·반액 장학 · 월 3,000/3,500위안·보험 800위안/년 · 학습계획 1,000자·추천서 2통·<b>지도교사 수신의향서 필수</b> · 여권 2027-09 이후",
      zh_note="CSC 高水平（B 类）<b>2027-03-01 截止</b> · 机构 <b>10162</b> · <b>邮件与邮寄 2 卷材料 + CSC 系统</b> · 中文 HSK 4 级 · 硕士 2~3 年·博士 3~4 年 · 全额·半额奖学金 · 硕士 3,000·博士 3,500 元/月·保险 800 元/年 · 学习计划 1,000 字·推荐信 2 封·<b>导师接收意向表必交</b> · 护照 2027-09 之后",
      en_note="CSC High-Level (Type B) <b>deadline 1 March 2027</b> · agency <b>10162</b> · <b>email and two posted volumes plus the CSC system</b> · Chinese HSK Level 4 · master's 2-3 years, PhD 3-4 years · full and partial scholarships · stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · study plan 1,000+ characters, two recommendation letters, <b>supervisor acceptance form required</b> · passport after September 2027"),
 dict(slug="cnu-csc-2027", cafe=103, date="2027-02-21",
      ko_rot="수도사범대 2027-2028 CSC 고수평", zh_rot="首都师范大学 2027-2028 CSC 高水平", en_rot="Capital Normal University 2027-2028 CSC High-Level",
      ko_date="2027년 2월 21일", zh_date="2027年2月21日", en_date="21 February 2027",
      ko="수도사범대 2027-2028 중국정부장학금 고수평(2027-02-21 마감·조기 마감 가능·기관 10028·B류·CSC 시스템 + 학교 플랫폼 cnu.17gz.org 두 곳 모두·전일제 석·박·중문 HSK 5급 210·일부 영문 수업·학비·기숙사·월 3,000/3,500위안·보험·학습계획 석 1,000·박 1,500자·추천서 2통·여권 2028-03 이후·온라인만)",
      zh="首都师范大学 2027-2028 年中国政府奖学金高水平研究生（2027-02-21 截止，满额提前结束·机构代码 10028·B 类·CSC 系统 + 学校平台 cnu.17gz.org 两处均须报名·全日制硕士·博士·中文 HSK 5 级 210 分以上·部分专业可英文授课·学费·宿费·硕士 3,000·博士 3,500 元/月·保险·学习计划 硕士 1,000·博士 1,500 字·推荐信 2 封·护照 2028-03 之后·仅电子上传）",
      en="Capital Normal University 2027-2028 Chinese Government Scholarship High-Level Graduate Programme (deadline 21 February 2027, may close early when full · agency code 10028 · Type B · register in both the CSC system and the university platform cnu.17gz.org · full-time master's and PhD · Chinese HSK Level 5 at 210 · some programmes may be English-taught · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 (master's) / 1,500 (PhD) characters · two recommendation letters · passport after March 2028 · electronic upload only)",
      ko_note="CSC 고수평(B) <b>2027-02-21 截止</b>(조기 마감 가능) · 기관 <b>10028</b> · <b>CSC + cnu.17gz.org 두 곳 모두</b> · 전일제 석·박 · 중문 HSK 5급 210 · 학비·기숙사·월 3,000/3,500위안·보험 · 학습계획 석 1,000·박 1,500자·추천서 2통 · 여권 2028-03 이후 · 온라인만",
      zh_note="CSC 高水平（B 类）<b>2027-02-21 截止</b>（满额提前结束）· 机构 <b>10028</b> · <b>CSC 系统 + cnu.17gz.org 两处均须报名</b> · 全日制硕士·博士 · 中文 HSK 5 级 210 分以上 · 学费·宿费·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 硕士 1,000·博士 1,500 字·推荐信 2 封 · 护照 2028-03 之后 · 仅电子上传",
      en_note="CSC High-Level (Type B) <b>deadline 21 February 2027</b> (may close early when full) · agency <b>10028</b> · <b>register in both the CSC system and cnu.17gz.org</b> · full-time master's and PhD · Chinese HSK Level 5 at 210 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000 (master's) / 1,500 (PhD) characters, two recommendation letters · passport after March 2028 · electronic upload only"),
 dict(slug="buct-csc-2027", cafe=104, date="2027-02-28",
      ko_rot="베이징화공대 2027 CSC 고수평", zh_rot="北京化工大学 2027 CSC 高水平", en_rot="Beijing University of Chemical Technology 2027 CSC High-Level",
      ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
      ko="베이징화공대 2027 중국정부장학금 고수평(2027-02-28 마감·기관 10010·B류·CSC 시스템 + 학교 시스템 study.buct.edu.cn 두 곳 모두·석 3년·박 4년·HSK 4급 180 / IELTS 6.0·TOEFL 85(석)·6.5·90(박)·학비 면제·무료 기숙사·월 3,000/3,500위안·보험 800위안/년·신청비 500위안·학습계획·추천서 2통·박사 지도교사 수락서·체검+혈액검사)",
      zh="北京化工大学 2027 年中国政府奖学金高水平研究生（2027-02-28 截止·机构代码 10010·B 类·CSC 系统 + 学校系统 study.buct.edu.cn 两处均须提交·硕士 3 年·博士 4 年·HSK 4 级 180 / IELTS 6.0·TOEFL 85（硕士）·6.5·90（博士）·免学费·免费校内宿舍·硕士 3,000·博士 3,500 元/月·保险 800 元/年·申请费 500 元·学习计划·推荐信 2 封·博士须导师接收函·体检+血检）",
      en="Beijing University of Chemical Technology 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 28 February 2027 · agency code 10010 · Type B · submit in both the CSC system and the university system study.buct.edu.cn · master's 3 years, PhD 4 years · HSK Level 4 at 180 / IELTS 6.0, TOEFL 85 (master's), 6.5, 90 (PhD) · tuition waiver, free on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · 500 RMB application fee · study plan · two recommendation letters · PhD supervisor acceptance letter · medical and blood test)",
      ko_note="CSC 고수평(B) <b>2027-02-28 截止</b> · 기관 <b>10010</b> · <b>CSC + study.buct.edu.cn 두 곳 모두</b>(한 곳만이면 미심사) · 석 3년·박 4년 · HSK 4급 180 / IELTS 6.0·TOEFL 85(석)·6.5·90(박) · 학비 면제·무료 기숙사·월 3,000/3,500위안·보험 800위안/년 · <b>신청비 500위안(불환)</b>·학습계획·추천서 2통·<b>박사 지도교사 수락서</b>·체검+혈액검사",
      zh_note="CSC 高水平（B 类）<b>2027-02-28 截止</b> · 机构 <b>10010</b> · <b>CSC 系统 + study.buct.edu.cn 两处均须提交</b>（只申一处不予审核）· 硕士 3 年·博士 4 年 · HSK 4 级 180 / IELTS 6.0·TOEFL 85（硕士）·6.5·90（博士）· 免学费·免费校内宿舍·硕士 3,000·博士 3,500 元/月·保险 800 元/年 · <b>申请费 500 元（不退）</b>·学习计划·推荐信 2 封·<b>博士须导师接收函</b>·体检+血检",
      en_note="CSC High-Level (Type B) <b>deadline 28 February 2027</b> · agency <b>10010</b> · <b>submit in both the CSC system and study.buct.edu.cn</b> (one only is not reviewed) · master's 3 years, PhD 4 years · HSK Level 4 at 180 / IELTS 6.0, TOEFL 85 (master's), 6.5, 90 (PhD) · tuition waiver, free on-campus accommodation, stipend 3,000 / 3,500 RMB a month, insurance 800 RMB a year · <b>500 RMB application fee (non-refundable)</b>, study plan, two recommendation letters, <b>PhD supervisor acceptance letter</b>, medical and blood test"),
 dict(slug="cupl-csc-2027", cafe=105, date="2027-01-15",
      ko_rot="중국정법대 2027 CSC 고수평", zh_rot="中国政法大学 2027 CSC 高水平", en_rot="China University of Political Science and Law 2027 CSC High-Level",
      ko_date="2027년 1월 15일", zh_date="2027年1月15日", en_date="15 January 2027",
      ko="중국정법대 2027 중국정부장학금 고수평(2027-01-15 마감·기관 10053·B류·학교 국제학생 플랫폼 + CSC 시스템 두 곳 모두(내용 일치)·석 2~3년·박 3년·중문 HSK 4급·영문 전공 일부·일반 전액 장학·월 3,000/3,500위안·보험·학습계획 1,000자 이상·추천서 2통·1~2월 초시·3월 복시(온라인)·온라인만)",
      zh="中国政法大学 2027 年中国政府奖学金高水平研究生（2027-01-15 北京时间截止·机构代码 10053·B 类·学校国际学生服务平台 + CSC 系统两处均须提交（内容一致）·硕士 2~3 年·博士 3 年·中文 HSK 4 级·部分专业英文授课·一般全额奖学金·硕士 3,000·博士 3,500 元/月·保险·学习计划 1,000 字以上·推荐信 2 封·1~2 月初试·3 月复试（线上）·仅线上申请）",
      en="China University of Political Science and Law 2027 Chinese Government Scholarship High-Level Graduate Programme (deadline 15 January 2027 Beijing time · agency code 10053 · Type B · submit in both the university service platform and the CSC system with identical content · master's 2-3 years, PhD 3 years · Chinese HSK Level 4 · some programmes in English · generally full scholarship · stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters · two recommendation letters · first review January-February · second review (online) March · online only)",
      ko_note="CSC 고수평(B) <b>2027-01-15 截止</b>(베이징 시간) · 기관 <b>10053</b> · <b>학교 국제학생 플랫폼 + CSC 두 곳 모두</b>(내용 일치) · 석 2~3년·박 3년 · 중문 HSK 4급 · 일반 전액 장학·월 3,000/3,500위안·보험 · 학습계획 1,000자 이상·추천서 2통 · 1~2월 초시·3월 복시(온라인) · 온라인만",
      zh_note="CSC 高水平（B 类）<b>2027-01-15 截止</b>（北京时间）· 机构 <b>10053</b> · <b>学校国际学生服务平台 + CSC 系统两处均须提交</b>（内容一致）· 硕士 2~3 年·博士 3 年 · 中文 HSK 4 级 · 一般全额奖学金·硕士 3,000·博士 3,500 元/月·保险 · 学习计划 1,000 字以上·推荐信 2 封 · 1~2 月初试·3 月复试（线上）· 仅线上申请",
      en_note="CSC High-Level (Type B) <b>deadline 15 January 2027</b> (Beijing time) · agency <b>10053</b> · <b>submit in both the university service platform and the CSC system</b> (identical content) · master's 2-3 years, PhD 3 years · Chinese HSK Level 4 · generally full scholarship, stipend 3,000 / 3,500 RMB a month, insurance · study plan 1,000+ characters, two recommendation letters · first review January-February, second review (online) March · online only"),
 dict(slug="fafu-csc-2027", cafe=106, date="2027-02-15",
      ko_rot="복건농림대 2027 CSC 고수평", zh_rot="福建农林大学 2027 CSC 高水平", en_rot="Fujian Agriculture and Forestry University 2027 CSC High-Level",
      ko_date="2027년 2월 15일", zh_date="2027年2月15日", en_date="15 February 2027",
      ko="복건농림대 2027 중국정부장학금 고수평(2027-01-01~02-15·기관 10389·B류·학교 온라인 시스템 + CSC 시스템 두 곳 모두·석 36·박 29 전공·중문 HSK 5급 / IELTS 6.0·TOEFL 80·Duolingo 100·학비·기숙사·월 3,000/3,500위안·보험·등록비 500위안/80달러(불환)·추천서 2통·재정보증·여권 2028-02-01 이후)",
      zh="福建农林大学 2027 年中国政府奖学金高水平研究生（2027-01-01~02-15·机构代码 10389·B 类·学校在线系统 + CSC 系统两处均须提交·硕士 36·博士 29 个专业方向·中文 HSK 5 级 / IELTS 6.0·TOEFL 80·Duolingo 100·学费·住宿·硕士 3,000·博士 3,500 元/月·保险·注册费 500 元/80 美元（不退）·推荐信 2 封·经费担保·护照 2028-02-01 之后）",
      en="Fujian Agriculture and Forestry University 2027 Chinese Government Scholarship High-Level Graduate Programme (1 January to 15 February 2027 · agency code 10389 · Type B · submit in both the university online system and the CSC system · 36 master's and 29 PhD programme directions · Chinese HSK Level 5 / IELTS 6.0, TOEFL 80, Duolingo 100 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · 500 RMB / 80 USD registration fee (non-refundable) · two recommendation letters · financial guarantee · passport valid to 1 February 2028)",
      ko_note="CSC 고수평(B) <b>2027-01-01~02-15</b> · 기관 <b>10389</b> · <b>학교 온라인 시스템 + CSC 두 곳 모두</b> · 석 36·박 29 전공 · 중문 HSK 5급 / IELTS 6.0·TOEFL 80·Duolingo 100 · 학비·기숙사·월 3,000/3,500위안·보험 · <b>등록비 500위안/80달러(불환)</b>·추천서 2통·재정보증 · 여권 2028-02-01 이후",
      zh_note="CSC 高水平（B 类）<b>2027-01-01~02-15</b> · 机构 <b>10389</b> · <b>学校在线系统 + CSC 系统两处均须提交</b> · 硕士 36·博士 29 个专业方向 · 中文 HSK 5 级 / IELTS 6.0·TOEFL 80·Duolingo 100 · 学费·住宿·硕士 3,000·博士 3,500 元/月·保险 · <b>注册费 500 元/80 美元（不退）</b>·推荐信 2 封·经费担保 · 护照 2028-02-01 之后",
      en_note="CSC High-Level (Type B) <b>1 January to 15 February 2027</b> · agency <b>10389</b> · <b>submit in both the university online system and the CSC system</b> · 36 master's and 29 PhD programme directions · Chinese HSK Level 5 / IELTS 6.0, TOEFL 80, Duolingo 100 · tuition, accommodation, stipend 3,000 / 3,500 RMB a month, insurance · <b>500 RMB / 80 USD registration fee (non-refundable)</b>, two recommendation letters, financial guarantee · passport valid to 1 February 2028"),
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
        'lnutcm-csc-2027': ('요녕중의약대 CSC 고수평', '辽宁中医药大学 CSC 高水平', 'Liaoning TCM University CSC High-Level'),
        'cnu-csc-2027': ('수도사범대 CSC 고수평', '首都师范大学 CSC 高水平', 'Capital Normal University CSC High-Level'),
        'buct-csc-2027': ('베이징화공대 CSC 고수평', '北京化工大学 CSC 高水平', 'BUCT CSC High-Level'),
        'cupl-csc-2027': ('중국정법대 CSC 고수평', '中国政法大学 CSC 高水平', 'China University of Political Science and Law CSC High-Level'),
        'fafu-csc-2027': ('복건농림대 CSC 고수평', '福建农林大学 CSC 高水平', 'Fujian Agriculture and Forestry University CSC High-Level'),
    }
    for s in S:
        if s['slug'] in slugs:
            continue
        k, z, e = short[s['slug']]
        add.append({'date': s['date'], 'slug': s['slug'], 'url': 'https://cafe.daum.net/nihaoabroad/V6Iw/%d' % s['cafe'], 'ko': k, 'zh': z, 'en': e})
    if add:
        d['items'].extend(add)
        d['items'].sort(key=lambda it: it['date'])
        d['version'] = '2026-12-25b'
        d['updated'] = '2026-12-25 13:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']))
    print('done')


if __name__ == '__main__':
    main()
