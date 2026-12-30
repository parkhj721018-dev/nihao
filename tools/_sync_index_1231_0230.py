# -*- coding: utf-8 -*-
"""2026-12-31 02:30 야간 동기화 — 3개 언어 첫 화면에 신규 4곳(카페 V6Iw/275·277~279) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 4건을 더해 version 을 2026-12-31a 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
    dict(slug="nenu-csc-2027", cafe=275, order=275, date="2027-02-28",
         ko_rot="동북사범대 2027-2028 CSC 고수평", zh_rot="东北师范大学 2027-2028 CSC 高水平", en_rot="Northeast Normal University 2027–2028 CSC High-Level",
         ko_date="2027년 2월 28일", zh_date="2027年2月28日", en_date="28 February 2027",
         ko="동북사범대학교 2027-2028 중국정부장학금 고수평 연구생(B류·기관코드 10200·2027-02-28 마감·2027년 9월 입학·석사·박사·중문·영문 수업·학비·교내 숙소 면제·생활비 석 3,000·박 3,500위안·종합의료보험·석 35·박 40세 이하·중문 HSK 5급 180·영문 TOEFL 80·IELTS 6.0·CSC 시스템(B류·10200)+동북사범대 지원 시스템 두 곳·서류 13종(학습 계획 중문 1,000자 또는 영문 1,000단어 이상, 박사 지도교수 서명·추천서 2통·《外国人体格检查表》6개월·무범죄 6개월·여권 2027-09 이후)·영상 면접·2027년 3월 중순 초심·예비입학→CSC 종합 심사·7월 전 결과·8월 말~9월 초 등록·직접 지원)",
         zh="东北师范大学 2027-2028 年中国政府奖学金高水平研究生（B 类·机构代码 10200·2027-02-28 截止·2027 年 9 月入学·硕士·博士·中文·英文授课·学费·校内住宿免除·生活费 硕 3,000·博 3,500 元/月·综合医疗保险·硕士 35·博士 40 周岁以下·中文 HSK 5 级 180·英文 TOEFL 80·IELTS 6.0·CSC 系统（B 类·10200）+东北师范大学申请系统两处·材料 13 项（学习计划 中文 1,000 字或英文 1,000 词以上，博士须导师签字；推荐信 2 封；《外国人体格检查表》6 个月；无犯罪记录 6 个月；护照 2027-09 以后）·视频面试·2027 年 3 月中旬初审·预录取→CSC 综合评审·7 月前出结果·8 月底~9 月初注册·须直接申请）",
         en="Northeast Normal University 2027–2028 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10200 · closes 28 Feb 2027 · entry September 2027 · master's · PhD · Chinese and English taught · tuition and on-campus accommodation waived · stipend 3,000 master's / 3,500 PhD RMB a month · comprehensive medical insurance · master's under 35 · PhD under 40 · Chinese HSK Level 5 at 180 · English TOEFL 80 · IELTS 6.0 · submit in both the CSC system (Type B, 10200) and the NENU application system · 13 documents (study plan 1,000+ Chinese characters or 1,000+ English words, supervisor signature for PhD; two recommendation letters; Foreigner Physical Examination Form 6 months; non-criminal record 6 months; passport beyond Sept 2027) · video interview · initial review and pre-admission by mid-March 2027 → CSC comprehensive review · result before July · registration late Aug–early Sept · apply directly)",
         ko_note="<b>2027-02-28 마감</b>·<b>B류·기관코드 10200</b>·석·박·중문·영문 수업·2027년 9월 입학 · <b>중문 HSK 5급 180</b>·영문 TOEFL 80·IELTS 6.0 · 석 35·박 40세 이하 · 학비·교내 숙소 면제·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 · CSC 시스템+학교 지원 시스템 <b>두 곳</b>·<b>영상 면접</b> · 서류 13종·학습 계획 1,000자(단어) 이상·추천서 2통 · 2027년 3월 중순 예비입학·7월 전 결과·8월 말~9월 초 등록",
         zh_note="<b>2027-02-28 截止</b>·<b>B 类·机构代码 10200</b>·硕士·博士·中文·英文授课·2027 年 9 月入学 · <b>中文 HSK 5 级 180</b>·英文 TOEFL 80·IELTS 6.0 · 硕士 35·博士 40 周岁以下 · 学费·校内住宿免除·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 · CSC 系统+学校申请系统<b>两处</b>·<b>视频面试</b> · 材料 13 项·学习计划 1,000 字（词）以上·推荐信 2 封 · 2027 年 3 月中旬预录取·7 月前结果·8 月底~9 月初注册",
         en_note="<b>Closes 28 Feb 2027</b> · <b>Type B · agency code 10200</b> · master's and PhD · Chinese and English taught · entry September 2027 · <b>Chinese HSK Level 5 at 180</b> · English TOEFL 80 · IELTS 6.0 · master's under 35, PhD under 40 · tuition and on-campus accommodation waived · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance · submit in <b>both</b> the CSC system and the NENU application system · <b>video interview</b> · 13 documents · study plan 1,000+ characters (words) · two recommendation letters · pre-admission mid-March 2027 · result before July · registration late Aug–early Sept"),
    dict(slug="tju-csc-2027", cafe=277, order=185, date="2027-01-15",
         ko_rot="톈진대 2027 CSC 고수평", zh_rot="天津大学 2027 CSC 高水平", en_rot="Tianjin University 2027 CSC High-Level",
         ko_date="2027년 1월 15일", zh_date="2027年1月15日", en_date="15 January 2027",
         ko="톈진대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10056·2027-01-15 마감·석사·박사 전 전공·중문·영문 수업·학비·교내 숙박비 면제·생활비 석 3,000·박 3,500위안·종합의료보험·석 35·박 40세 이하·중문 HSK 5급 180·영문 IELTS 6.0·TOEFL 80·영문 MBA IELTS 6.5·TOEFL 85·GPA 3.2/4.0·1년 경력·CSC 시스템(B류·10056)+톈진대 국제학생 서비스 플랫폼 두 곳·서류 13종(《天津大学教授接收国际学生意向表》·《来华学习研究计划》1,000자 이상·추천서 2통·《外国人体格检查表》2026-09-30 이후 검사·무범죄 6개월·박사 논문 필수)·1-15~3-31 자료 심사·면접·6월 CSC 심사·7월 결과·8월 말~9월 초 등록)",
         zh="天津大学 2027 年中国政府奖学金高水平研究生（B 类·机构编号 10056·2027-01-15 截止·全部硕士·博士专业·中文·英文授课·学费·校内住宿费免除·生活费 硕 3,000·博 3,500 元/月·综合医疗保险·硕士 35·博士 40 周岁以下·中文 HSK 5 级 180·英文 IELTS 6.0·TOEFL 80·英文 MBA IELTS 6.5·TOEFL 85·GPA 3.2/4.0·1 年经历·CSC 系统（B 类·10056）+天津大学国际学生服务平台两处·材料 13 项（《天津大学教授接收国际学生意向表》·《来华学习研究计划》1,000 字以上·推荐信 2 封·《外国人体格检查表》检查日 2026-09-30 之后·无犯罪 6 个月·博士必交论文）·1-15~3-31 审核·面试·6 月 CSC 最终审核·7 月结果·8 月底~9 月初注册)",
         en="Tianjin University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10056 · closes 15 Jan 2027 · all master's and PhD majors · Chinese and English taught · tuition and on-campus accommodation waived · stipend 3,000 master's / 3,500 PhD RMB a month · comprehensive medical insurance · master's under 35 · PhD under 40 · Chinese HSK Level 5 at 180 · English IELTS 6.0 · TOEFL 80 · English MBA IELTS 6.5 · TOEFL 85 · GPA 3.2/4.0 · 1 year experience · submit in both the CSC system (Type B, 10056) and the TJU international student service platform · 13 documents (TJU professor intent form; study and research plan 1,000+ characters; two recommendation letters; Foreigner Physical Examination Form tested after 30 Sept 2026; non-criminal record 6 months; papers required for PhD) · review and interview 15 Jan–31 Mar · CSC final review June · result July · registration late Aug–early Sept)",
         ko_note="<b>2027-01-15 마감</b>·<b>B류·기관코드 10056</b>·석·박 전 전공·중문·영문 수업 · <b>중문 HSK 5급 180</b>·영문 IELTS 6.0·TOEFL 80 · 석 35·박 40세 이하 · 학비·교내 숙박비 면제·생활비 <b>석 3,000·박 3,500위안/월</b>·보험 · CSC 시스템+학교 플랫폼 <b>두 곳</b> · 서류 13종·학습연구계획 1,000자 이상·<b>체검 2026-09-30 이후</b> · 1-15~3-31 면접·7월 결과",
         zh_note="<b>2027-01-15 截止</b>·<b>B 类·机构编号 10056</b>·全部硕士·博士专业·中文·英文授课 · <b>中文 HSK 5 级 180</b>·英文 IELTS 6.0·TOEFL 80 · 硕士 35·博士 40 周岁以下 · 学费·校内住宿费免除·生活费 <b>硕 3,000·博 3,500 元/月</b>·保险 · CSC 系统+学校平台<b>两处</b> · 材料 13 项·学习研究计划 1,000 字以上·<b>体检 2026-09-30 之后</b> · 1-15~3-31 面试·7 月结果",
         en_note="<b>Closes 15 Jan 2027</b> · <b>Type B · agency code 10056</b> · all master's and PhD majors · Chinese and English taught · <b>Chinese HSK Level 5 at 180</b> · English IELTS 6.0 · TOEFL 80 · master's under 35, PhD under 40 · tuition and on-campus accommodation waived · stipend <b>3,000 master's / 3,500 PhD RMB a month</b> · insurance · submit in <b>both</b> the CSC system and the university platform · 13 documents · study and research plan 1,000+ characters · <b>medical test after 30 Sept 2026</b> · interview 15 Jan–31 Mar · result July"),
    dict(slug="nankai-csc-2027", cafe=278, order=186, date="2027-03-20",
         ko_rot="남개대 2027 CSC 고수평", zh_rot="南开大学 2027 CSC 高水平", en_rot="Nankai University 2027 CSC High-Level",
         ko_date="2027년 3월 20일", zh_date="2027年3月20日", en_date="20 March 2027",
         ko="남개대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10055·2026-10-20~2027-03-20·석 2~3년·박 4년·중문·영문 수업·학비 면제·숙소 또는 숙박 보조금·생활비·종합의료보험·신청 단계 신청비 면제·미선정 시 600위안·석 35·박 40세 이하·무범죄·고수평 B 안내문 HSK 4급·2027 모집요강 HSK 5급 210(두 문서 기준 상이, 국제교육학원 문의 필요)·영문 IELTS 6.0·TOEFL 80·Duolingo 105·남개대 국제학생 온라인 서비스 시스템+CSC 시스템(B류·10055) 두 곳·서류 10종(《中国政府奖学金申请表》·여권 2027-09 이후·공증 최고 학력·성적표·어학·예비입학 통지서·来华学习计划 1,000자 이상·추천서 2통·《外国人体格检查表》6개월·무범죄 6개월)·서류 심사→학원 면접(초심 후 20영업일 내)→CSC 최종 심사·2027년 7월 결과)",
         zh="南开大学 2027 年中国政府奖学金高水平研究生（B 类·机构编号 10055·2026-10-20~2027-03-20·硕士 2~3 年·博士 4 年·中文·英文授课·学费免除·校内免费住宿或住宿补助金·生活费·综合医疗保险·申请阶段免申请费，最终未获得者注册时缴 600 元·硕士 35·博士 40 周岁以下·无犯罪·高水平 B 通知 HSK 4 级、2027 招生简章 HSK 5 级 210（两份文件不同，须向国际教育学院确认）·英文 IELTS 6.0·TOEFL 80·Duolingo 105·南开大学国际学生在线服务系统+CSC 系统（B 类·10055）两处·材料 10 项（《中国政府奖学金申请表》·护照 2027-09 以后·公证最高学历·成绩单·语言证明·预录取通知书·来华学习计划 1,000 字以上·推荐信 2 封·《外国人体格检查表》6 个月·无犯罪记录 6 个月）·材料审核→学院面试（初审后 20 个工作日内）→CSC 最终审核·2027 年 7 月结果)",
         en="Nankai University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10055 · 20 Oct 2026–20 Mar 2027 · master's 2–3 years · PhD 4 years · Chinese and English taught · tuition waived · free on-campus accommodation or accommodation subsidy · stipend · comprehensive medical insurance · no application fee at application, 600 RMB at registration only if not awarded · master's under 35 · PhD under 40 · no criminal record · High-Level B notice HSK Level 4, 2027 admissions guide HSK Level 5 at 210 (documents differ; confirm with the School of International Education) · English IELTS 6.0 · TOEFL 80 · Duolingo 105 · submit in both the NKU international student online service system and the CSC system (Type B, 10055) · 10 documents (CSC form; passport beyond Sept 2027; notarised highest diploma; transcripts; language proof; pre-admission notice; study plan 1,000+ characters; two recommendation letters; Foreigner Physical Examination Form 6 months; non-criminal record 6 months) · document review → college interview (within 20 working days after initial review) → CSC final review · result July 2027)",
         ko_note="<b>2026-10-20~2027-03-20</b>·<b>B류·기관코드 10055</b>·석 2~3년·박 4년·중문·영문 수업 · <b>고수평 B HSK 4급·2027 모집요강 HSK 5급 210</b>(기준 상이 확인) · 석 35·박 40세 이하 · 학비 면제·숙소 또는 숙박 보조금·신청비 면제(미선정 시 600위안) · NKU 시스템+CSC 시스템 <b>두 곳</b>·<b>예비입학 통지서 필요</b>·서류 10종·면접 초심 후 20영업일 내·7월 결과",
         zh_note="<b>2026-10-20~2027-03-20</b>·<b>B 类·机构编号 10055</b>·硕士 2~3 年·博士 4 年·中文·英文授课 · <b>高水平 B HSK 4 级·2027 招生简章 HSK 5 级 210</b>（标准不同须确认） · 硕士 35·博士 40 周岁以下 · 学费免除·住宿或住宿补助金·申请费免除（未获得者 600 元） · NKU 系统+CSC 系统<b>两处</b>·<b>预录取通知书必需</b>·材料 10 项·面试初审后 20 个工作日内·7 月结果",
         en_note="<b>20 Oct 2026–20 Mar 2027</b> · <b>Type B · agency code 10055</b> · master's 2–3 years, PhD 4 years · Chinese and English taught · <b>High-Level B HSK Level 4 · 2027 guide HSK Level 5 at 210</b> (documents differ; confirm) · master's under 35, PhD under 40 · tuition waived · accommodation or subsidy · application fee waived (600 RMB if not awarded) · submit in <b>both</b> the NKU system and the CSC system · <b>pre-admission notice required</b> · 10 documents · interview within 20 working days · result July"),
    dict(slug="whu-csc-2027", cafe=279, order=187, date="2027-02-25",
         ko_rot="우한대 2027 CSC 고수평", zh_rot="武汉大学 2027 CSC 高水平", en_rot="Wuhan University 2027 CSC High-Level",
         ko_date="2027년 2월 25일", zh_date="2027年2月25日", en_date="25 February 2027",
         ko="우한대학교 2027 중국정부장학금 고수평 연구생(B류·기관코드 10486·2026-11-15~2027-02-25·중문 석 243·박 191·영문 석 18·박 21 전공·중문 보습 1년·석 2~3년·박 4년·학비·신청비·숙박비 면제·생활비·종합의료보험·석 35·박 40세 이하·GPA 3.0/4.0·3.75/5.0·75% 이상·중문 HSK 5급 이상·영문 TOEFL 80·IELTS 6.0·영문 임상의학 석사 HSK 4급 이상·CSC 시스템(B류·10486)+우한대 국제교육학원 국제학생 온라인 시스템 두 곳(1회 제출 후 수정 불가)·서류 13종(학습계획 1,000자 이상·추천서 2통·《外国人体格检查表》6개월·무범죄 6개월·여권 2028-03-01 이후·《武汉大学教授接收外国留学生同意函》 선택)·2027년 3월 중순 예비입학→CSC 보충→7월 전 录取通知书·JW201→8월 말~9월 초 등록)",
         zh="武汉大学 2027 年中国政府奖学金高水平研究生（B 类·机构代码 10486·2026-11-15~2027-02-25·中文硕士 243·博士 191·英文硕士 18·博士 21 专业·中文补习 1 年·硕士 2~3 年·博士 4 年·学费·申请费·住宿费免除·生活费·综合医疗保险·硕士 35·博士 40 周岁以下·GPA 3.0/4.0·3.75/5.0·75% 以上·中文 HSK 5 级以上·英文 TOEFL 80·IELTS 6.0·英文临床医学硕士 HSK 4 级以上·CSC 系统（B 类·10486）+武汉大学国际教育学院国际学生在线系统两处（一次提交不可修改）·材料 13 项（学习计划 1,000 字以上·推荐信 2 封·《外国人体格检查表》6 个月·无犯罪记录 6 个月·护照 2028-03-01 以后·《武汉大学教授接收外国留学生同意函》选交）·2027 年 3 月中旬预录取→CSC 补交→7 月前录取通知书·JW201→8 月底~9 月初注册)",
         en="Wuhan University 2027 Chinese Government Scholarship High-Level Graduate Programme (Type B · agency code 10486 · 15 Nov 2026–25 Feb 2027 · Chinese-taught master's 243 · PhD 191 · English-taught master's 18 · PhD 21 majors · Chinese preparation 1 year · master's 2–3 years · PhD 4 years · tuition, application fee and accommodation waived · stipend · comprehensive medical insurance · master's under 35 · PhD under 40 · GPA 3.0/4.0 · 3.75/5.0 · 75%+ · Chinese HSK Level 5+ · English TOEFL 80 · IELTS 6.0 · English clinical medicine master's HSK Level 4+ · submit in both the CSC system (Type B, 10486) and the WHU School of International Education online system (cannot be edited once submitted) · 13 documents (study plan 1,000+ characters; two recommendation letters; Foreigner Physical Examination Form 6 months; non-criminal record 6 months; passport beyond 1 March 2028; WHU professor consent letter optional) · pre-admission mid-March 2027 → upload to CSC → admission letter and JW201 before July → registration late Aug–early Sept)",
         ko_note="<b>2027-02-25 마감</b>·<b>B류·기관코드 10486</b>·중문 석 243·박 191·영문 석 18·박 21 전공 · <b>중문 HSK 5급 이상</b>·영문 TOEFL 80·IELTS 6.0 · 석 35·박 40세 이하·<b>GPA 3.0/4.0·75% 이상</b> · 학비·신청비·숙박비 면제·보험 · CSC 시스템+우한대 시스템 <b>두 곳</b>(제출 후 수정 불가) · 서류 13종·여권 <b>2028-03-01 이후</b>·3월 중순 예비입학·7월 전 결과",
         zh_note="<b>2027-02-25 截止</b>·<b>B 类·机构代码 10486</b>·中文硕士 243·博士 191·英文硕士 18·博士 21 专业 · <b>中文 HSK 5 级以上</b>·英文 TOEFL 80·IELTS 6.0 · 硕士 35·博士 40 周岁以下·<b>GPA 3.0/4.0·75% 以上</b> · 学费·申请费·住宿费免除·保险 · CSC 系统+武大系统<b>两处</b>（提交后不可修改） · 材料 13 项·护照 <b>2028-03-01 以后</b>·3 月中旬预录取·7 月前结果",
         en_note="<b>Closes 25 Feb 2027</b> · <b>Type B · agency code 10486</b> · Chinese-taught master's 243, PhD 191 · English-taught master's 18, PhD 21 majors · <b>Chinese HSK Level 5+</b> · English TOEFL 80 · IELTS 6.0 · master's under 35, PhD under 40 · <b>GPA 3.0/4.0 · 75%+</b> · tuition, application fee and accommodation waived · insurance · submit in <b>both</b> the CSC system and the WHU system (cannot edit after submission) · 13 documents · passport <b>beyond 1 March 2028</b> · pre-admission mid-March · result before July"),
]

SHORT = {
    'nenu-csc-2027': ('동북사범대 CSC 고수평', '东北师范大学 CSC 高水平', 'Northeast Normal University CSC High-Level'),
    'tju-csc-2027': ('톈진대 CSC 고수평', '天津大学 CSC 高水平', 'Tianjin University CSC High-Level'),
    'nankai-csc-2027': ('남개대 CSC 고수평', '南开大学 CSC 高水平', 'Nankai University CSC High-Level'),
    'whu-csc-2027': ('우한대 CSC 고수평', '武汉大学 CSC 高水平', 'Wuhan University CSC High-Level'),
}

DATED = sorted(S, key=lambda x: x['order'])
ALL = DATED


def main():
    # ---------- ko ----------
    path = os.path.join(ROOT, 'index.html')
    raw = open(path, encoding='utf-8').read()
    raw = raw.replace('https://cafe.daum.net/nihaoabroad/Oul2/888', 'https://cafe.daum.net/nihaoabroad/V6Iw/265')
    raw = raw.replace('산서사범대', '섬서사범대')
    lines = raw.split('\n')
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
        d['version'] = '2026-12-31a'
        d['updated'] = '2026-12-31 02:30'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
