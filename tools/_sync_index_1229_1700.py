# -*- coding: utf-8 -*-
"""2026-12-29 17:00 동기화 — 3개 언어 첫 화면에 신규 5곳(카페 V6Iw/227~231) 반영.

rot(첫 화면), eyebrow(hero 링크), cc-link(카드 링크), 마감 표 행을
각 index.html 의 기존 블록 끝에 덧붙인다. 이미 들어간 항목은 건너뛴다.
deadline_banner.json 에 신규 5건을 더해 version 을 2026-12-29c 로 올린다.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from _sync_index_1226_2100 import insert_after_last_anchor, insert_after_last_line_with, esc_attr, esc_text

ROOT = os.path.dirname(HERE)

S = [
 dict(slug="shutcm-grad-2027", cafe=227, order=227, date="2027-05-15",
      ko_rot="상하이중의약대 2027 대학원", zh_rot="上海中医药大学 2027 研究生", en_rot="Shanghai University of Traditional Chinese Medicine 2027 Graduate",
      ko_date="2027년 5월 15일", zh_date="2027年5月15日", en_date="15 May 2027",
      ko="상하이중의약대 2027 외국인 석사(전일제·3년(최대 5년)·중문·영문·일부 일어·2026-12-01~2027-05-15·외국 국적·학사 이상·보통 55세 이하·중문 HSK 5급 180/영문 IELTS 6.5·TOEFL 90·지도교수 서명·종합고찰 총설 2027-04-15 전·서류 12종·추천서 1통(부교수 이상)·신청비 800위안 불환·보험 800위안/년·학비 중문 34,000·영·일어 51,000위안/년·장학금 중국정부·상하이시정부 A·B·교급·1956년·푸둥 장장·500여 무·쌍일류·중의학·중약학·3개 학과 A+·부속병원 10곳)",
      zh="上海中医药大学 2027 年外籍硕士（全日制·学制 3 年（最长 5 年）·中文·英文授课（部分日文并行）·2026-12-01~2027-05-15·外国国籍·本科以上学历或学士学位·一般 55 周岁以下·中文 HSK 5 级 180 / 英文 IELTS 6.5·TOEFL 90·导师签名·综合考察综述 2027-04-15 前·材料 12 项·推荐信 1 封（副教授以上）·申请费 800 元不退·保险 800 元/年·学费 中文 34,000·英文·日文 51,000 元/年·奖学金 中国政府·上海市政府 A·B·校级·1956 年·浦东张江·500 余亩·双一流·中医学·中药学·3 个学科 A+·附属医院 10 所）",
      en="Shanghai University of Traditional Chinese Medicine 2027 international master's (full-time · 3 years (up to 5) · Chinese and English taught, some in Japanese · 1 December 2026 – 15 May 2027 · foreign nationality · bachelor's degree or higher · generally under 55 · Chinese HSK Level 5 180 / English IELTS 6.5, TOEFL 90 · supervisor's signature · literature review by 15 April 2027 · 12 documents · 1 recommendation letter (associate professor+) · application fee 800 RMB non-refundable · insurance 800 RMB a year · tuition Chinese 34,000, English and Japanese 51,000 RMB a year · scholarships Chinese Government, Shanghai Municipal A and B, university · 1956 · Pudong Zhangjiang · 500+ mu · Double First-Class · Chinese medicine and Chinese pharmacology · 3 disciplines A+ · 10 affiliated hospitals)",
      ko_note="<b>2027-05-15 마감</b>·전일제 3년(최대 5년)·중문·영문·일부 일어 · <b>중문 HSK 5급 180 / 영문 IELTS 6.5·TOEFL 90</b>·보통 55세 이하·학사 이상 · <b>지도교수 서명 + 종합고찰 총설 2027-04-15 전</b> · 서류 12종(추천서 1통·부교수 이상·신청비 800위안 납부 증빙·체검은 장학생만) · 학비 <b>중문 34,000·영·일어 51,000위안/년</b>·신청비 800위안(불환)·보험 800위안/년 · 장학금 중국정부·상하이시정부(A·B)·교급",
      zh_note="<b>2027-05-15 截止</b>·全日制 3 年（最长 5 年）·中文·英文·部分日文 · <b>中文 HSK 5 级 180 / 英文 IELTS 6.5·TOEFL 90</b>·一般 55 周岁以下·学士以上 · <b>导师签名 + 综合考察综述 2027-04-15 前</b> · 材料 12 项（推荐信 1 封·副教授以上·申请费 800 元缴费凭证·体检表仅奖学金申请者） · 学费 <b>中文 34,000·英文·日文 51,000 元/年</b>·申请费 800 元（不退）·保险 800 元/年 · 奖学金 中国政府·上海市政府（A·B）·校级",
      en_note="<b>Deadline 15 May 2027</b> · full-time 3 years (up to 5) · Chinese and English, some Japanese · <b>Chinese HSK Level 5 180 / English IELTS 6.5, TOEFL 90</b> · generally under 55 · bachelor's or above · <b>supervisor's signature + literature review by 15 April 2027</b> · 12 documents (1 recommendation letter, associate professor+; 800 RMB fee receipt; medical form for scholarship applicants only) · tuition <b>Chinese 34,000, English and Japanese 51,000 RMB a year</b> · application fee 800 RMB (non-refundable) · insurance 800 RMB a year · scholarships Chinese Government, Shanghai Municipal (A, B), university"),
 dict(slug="sues-grad-2027", cafe=228, order=228, date="2027-06-15",
      ko_rot="상하이공정기술대 2027 대학원", zh_rot="上海工程技术大学 2027 研究生", en_rot="Shanghai University of Engineering Science 2027 Graduate",
      ko_date="2027년 6월 15일", zh_date="2027年6月15日", en_date="15 June 2027",
      ko="상하이공정기술대 2027 국제학생 석사(23개 전공·중문 수업 22·영문 수업 1·2~3년·자비 2027-01-01~06-15·SUES 장학금 01-01~05-20·비중국 국적·건강·학사 이상·22~35세·중문 HSK 4급 180/영문 IELTS 6.0·TOEFL iBT 70·서류 13종(학습계획서 500단어·추천서 2통(부교수 이상)·여권 2028-02-28 이후·재정보장·출생·가족관계 증명·디자인 포트폴리오(영문 수업만)·체검)·학비 25,000위안/학년·MBA 전 과정 168,000·공정관리 전문석사 98,000·등록비 400 불환·보험 800/학년·기숙 4인 1,200/학년·SUES 장학금 학비·보험 전액·1978년·1985년 설립·상하이시 공립·9개 학원)",
      zh="上海工程技术大学 2027 年国际学生硕士（23 个专业·中文授课 22·英文授课 1·2~3 年·自费 2027-01-01~06-15·SUES 奖学金 01-01~05-20·非中国国籍·健康·学士以上·22~35 周岁·中文 HSK 4 级 180 / 英文 IELTS 6.0·TOEFL iBT 70·材料 13 项（学习计划书 500 词·推荐信 2 封（副教授以上）·护照 2028-02-28 以后·财务保证·出生·亲属关系证明·设计作品集（仅英文授课）·体检表）·学费 25,000 元/学年·MBA 全程 168,000·工程管理专业硕士 98,000·注册费 400 不退·保险 800/学年·宿舍 4 人间 1,200/学年·SUES 奖学金 学费·保险全免·1978 年起步·1985 年建校·上海市政府公立·9 个学院）",
      en="Shanghai University of Engineering Science 2027 international master's (23 majors · 22 Chinese-taught, 1 English-taught · 2–3 years · self-funded 1 January – 15 June 2027 · SUES Scholarship 1 January – 20 May · non-Chinese nationality · healthy · bachelor's or above · aged 22–35 · Chinese HSK Level 4 180 / English IELTS 6.0, TOEFL iBT 70 · 13 documents (study plan 500 words, 2 recommendation letters, associate professor+; passport valid after 28 February 2028; financial guarantee; birth/family proof; design portfolio (English-taught only); medical form) · tuition 25,000 RMB a year · MBA 168,000 total · Engineering Management professional master's 98,000 · registration fee 400 non-refundable · insurance 800 a year · quadruple dormitory 1,200 a year · SUES Scholarship covers tuition and insurance · roots 1978 · founded 1985 · Shanghai public university · 9 schools)",
      ko_note="<b>자비 2027-01-01~06-15 마감</b>·2~3년·9개 학원 23개 전공(중문 22·영문 1) · <b>SUES 장학금 2027-01-01~05-20</b> · 학사 이상·22~35세·중문 HSK 4급 180/영문 IELTS 6.0·TOEFL iBT 70 · 서류 13종(학습계획서 500단어·추천서 2통·여권 2028-02-28 이후·재정 보증·무범죄·체검·영문 수업만 포트폴리오) · 학비 <b>25,000위안/학년</b>·MBA 전 과정 168,000·공정관리 전문석사 98,000·등록비 400위안(불환)·보험 800·기숙 4인 1,200위안/학년 · <b>SUES 장학금 학비·종합보험 전액</b>",
      zh_note="<b>自费 2027-01-01~06-15 截止</b>·2~3 年·9 个学院 23 个专业（中文 22·英文 1） · <b>SUES 奖学金 2027-01-01~05-20</b> · 学士以上·22~35 周岁·中文 HSK 4 级 180 / 英文 IELTS 6.0·TOEFL iBT 70 · 材料 13 项（学习计划书 500 词·推荐信 2 封·护照 2028-02-28 以后·财务保证·无犯罪记录·体检表·仅英文授课需作品集） · 学费 <b>25,000 元/学年</b>·MBA 全程 168,000·工程管理专业硕士 98,000·注册费 400 元（不退）·保险 800·宿舍 4 人间 1,200 元/学年 · <b>SUES 奖学金 学费·综合保险全免</b>",
      en_note="<b>Self-funded 1 January – 15 June 2027</b> · 2–3 years · 23 majors in 9 schools (22 Chinese-taught, 1 English-taught) · <b>SUES Scholarship 1 January – 20 May 2027</b> · bachelor's or above · aged 22–35 · Chinese HSK Level 4 180 / English IELTS 6.0, TOEFL iBT 70 · 13 documents (study plan 500 words · 2 recommendation letters · passport valid after 28 February 2028 · financial guarantee · non-criminal record · medical form · portfolio for English-taught only) · tuition <b>25,000 RMB a year</b> · MBA 168,000 total · Engineering Management professional master's 98,000 · registration fee 400 RMB (non-refundable) · insurance 800 · quadruple dormitory 1,200 RMB a year · <b>SUES Scholarship covers tuition and comprehensive insurance in full</b>"),
 dict(slug="ynau-grad-2027", cafe=229, order=229, date="2027-05-30",
      ko_rot="윈난농업대 2027 대학원", zh_rot="云南农业大学 2027 研究生", en_rot="Yunnan Agricultural University 2027 Graduate",
      ko_date="2027년 5월 30일", zh_date="2027年5月30日", en_date="30 May 2027",
      ko="윈난농업대 2027—2028 학년도 자비 국제학생(전일제 학부·석·박사·석사 82개·박사 10개 전공·학제 석 3년·박 4년·2027-05-30 마감·2027년 9월 입학·2027-01-31 기준 학부 25·석 35·박 40세 이하·이공계 학사·석사 HSK 3급 250·문과 학사·석사와 이공계 박사 HSK 4급 220·서류 12종(학습·연구계획 500자·추천서 2통(교수·부교수)·무범죄·체검 6개월·경제보증·CSCA는 학부만)·학비 학부 14,000·석 18,000·박 22,000위안/학년·보험 800위안/학년 의무·입학허가서 2027년 8월 초·1938년·쿤밍·성 속 중점·22개 학원·학부 73개·박사점 6·석사점 14·중국—ASEAN 교육훈련센터)",
      zh="云南农业大学 2027—2028 学年自费国际学生（全日制 本科·硕士·博士·硕士 82 个·博士 10 个专业·学制 硕士 3 年·博士 4 年·2027-05-30 截止·2027 年 9 月入学·2027-01-31 基准 本科 25·硕士 35·博士 40 周岁以下·理工科 本科·硕士 HSK 3 级 250·文科 本科·硕士与理工科博士 HSK 4 级 220·材料 12 项（学习·研究计划 500 字·推荐信 2 封（教授·副教授）·无犯罪记录·体检 6 个月·经济担保·CSCA 仅本科）·学费 本科 14,000·硕士 18,000·博士 22,000 元/学年·保险 800 元/学年 强制·录取通知书 2027 年 8 月初·1938 年·昆明·云南省属重点·22 个学院·本科 73 个·博士点 6·硕士点 14·中国—东盟教育培训中心）",
      en="Yunnan Agricultural University 2027–2028 self-funded international students (full-time bachelor's, master's, doctorate · 82 master's and 10 doctoral majors · master's 3 years, doctorate 4 years · deadline 30 May 2027 · September 2027 entry · as of 31 January 2027: bachelor's under 25, master's under 35, doctorate under 40 · science and engineering bachelor's/master's HSK Level 3 250 · humanities bachelor's/master's and science and engineering doctorate HSK Level 4 220 · 12 documents (study/research plan 500 characters, 2 recommendation letters (professor or associate professor), non-criminal record, medical check 6 months, financial guarantee, CSCA bachelor's only) · tuition bachelor's 14,000, master's 18,000, doctorate 22,000 RMB a year · insurance 800 RMB a year compulsory · admission notice early August 2027 · 1938 · Kunming · Yunnan provincial key university · 22 schools · 73 undergraduate majors · 6 doctoral and 14 master's disciplines · China–ASEAN Education and Training Centre)",
      ko_note="<b>2027-05-30 마감</b>·2027년 9월 입학·전일제 학부·석·박사(자비) · <b>석사 82개·박사 10개 전공</b>·석 3년·박 4년 · 2027-01-31 기준 <b>석 35·박 40세 이하</b> · <b>이공계 학사·석사 HSK 3급 250·문과 학사·석사와 이공계 박사 HSK 4급 220</b> · 서류 12종(학습·연구계획 500자·추천서 2통·무범죄·체검 6개월·경제보증) · 학비 <b>석 18,000·박 22,000·학부 14,000위안/학년</b>·보험 800위안/학년(의무) · 입학허가서·JW202 2027년 8월 초 · 장학금 중국정부·윈난성(별도 공고)",
      zh_note="<b>2027-05-30 截止</b>·2027 年 9 月入学·全日制 本科·硕士·博士（自费） · <b>硕士 82 个·博士 10 个专业</b>·硕士 3 年·博士 4 年 · 2027-01-31 基准 <b>硕士 35·博士 40 周岁以下</b> · <b>理工科 本科·硕士 HSK 3 级 250·文科 本科·硕士与理工科博士 HSK 4 级 220</b> · 材料 12 项（学习·研究计划 500 字·推荐信 2 封·无犯罪记录·体检 6 个月·经济担保） · 学费 <b>硕士 18,000·博士 22,000·本科 14,000 元/学年</b>·保险 800 元/学年（强制） · 录取通知书·JW202 2027 年 8 月初 · 奖学金 中国政府·云南省政府（另行公告）",
      en_note="<b>Deadline 30 May 2027</b> · September 2027 entry · full-time bachelor's, master's, doctorate (self-funded) · <b>82 master's and 10 doctoral majors</b> · master's 3 years, doctorate 4 years · as of 31 January 2027 <b>master's under 35, doctorate under 40</b> · <b>science and engineering bachelor's/master's HSK Level 3 250; humanities bachelor's/master's and science and engineering doctorate HSK Level 4 220</b> · 12 documents (study/research plan 500 characters · 2 recommendation letters · non-criminal record · medical check 6 months · financial guarantee) · tuition <b>master's 18,000, doctorate 22,000, bachelor's 14,000 RMB a year</b> · insurance 800 RMB a year (compulsory) · admission notice and JW202 early August 2027 · scholarships Chinese Government, Yunnan provincial (separate notices)"),
 dict(slug="shcm-grad-2027", cafe=230, order=230, date="2027-01-22",
      ko_rot="상하이음악학원 2027 대학원", zh_rot="上海音乐学院 2027 研究生", en_rot="Shanghai Conservatory of Music 2027 Graduate",
      ko_date="2027년 1월 22일", zh_date="2027年1月22日", en_date="22 January 2027",
      ko="상하이음악학원 2027 외국인 석·박사(전일제·석 3년·박 3~6년·온라인 접수 2027-01-04~01-22·등록비 600위안·시험 2027년 3월 중순 초시 서류 종합평의·복시 온라인 면접·석 신HSK 4급 210·박 신HSK 5급 180·18세 이상·동등학력 불가·추천서 2통(박 정교수 2·석 부교수 이상 2)·서류 13종(개인진술서 1,000자·여권 2027-09 이후·HSK·전 단계 논문·작품·종합평의 자료·연구계획서·무범죄·경제보장)·학비 석 40,000·박 48,000위안/년·등록비 600 불환·1927년 국립음악원·쉬후이구·문화관광부·상하이시 공동건설·2017년 쌍일류·음악무용학 A+)",
      zh="上海音乐学院 2027 年外国留学生硕士·博士（全日制·硕士 3 年·博士 3~6 年·网上报名 2027-01-04~01-22·注册费 600 元·考试 2027 年 3 月中旬 初试 材料综合评议·复试 线上综合面试·硕士 新 HSK 4 级 210·博士 新 HSK 5 级 180·18 周岁以上·同等学力不可·推荐信 2 封（博士 正教授 2·硕士 副教授以上 2）·材料 13 项（个人陈述 1,000 字·护照 2027-09 以后·HSK·前一学历论文·作品·综合评议材料·研究计划书·无犯罪记录·经济担保）·学费 硕士 40,000·博士 48,000 元/年·注册费 600 不退·1927 年国立音乐院·徐汇区·文化和旅游部与上海市共建·2017 年双一流·音乐与舞蹈学 A+）",
      en="Shanghai Conservatory of Music 2027 international master's and doctorate (full-time · master's 3 years, doctorate 3–6 years · online application 4–22 January 2027 · registration fee 600 RMB · exams mid-March 2027: first stage document review, second stage online interview · master's new HSK Level 4 210 · doctorate new HSK Level 5 180 · aged 18+ · no equivalent qualifications · 2 recommendation letters (doctorate 2 full professors, master's 2 associate professors+) · 13 documents (personal statement 1,000 characters, passport valid after September 2027, HSK, previous thesis/work, review materials, research plan, non-criminal record, financial guarantee) · tuition master's 40,000, doctorate 48,000 RMB a year · registration fee 600 non-refundable · 1927 National Conservatory of Music · Xuhui · co-built by the Ministry of Culture and Tourism and Shanghai · Double First-Class 2017 · music and dance A+)",
      ko_note="<b>온라인 접수 2027-01-04~01-22</b>·<b>등록비 600위안 불환</b>(송금+서류 모두 완료돼야 인정)·전일제 석·박사 · <b>석 신HSK 4급 210·박 신HSK 5급 180</b>·18세 이상·동등학력 불가 · <b>시험 2027년 3월 중순</b>(초시 서류 종합평의·복시 온라인 면접·PPT 8분·Q&A 7분) · 서류 13종(개인진술서 1,000자·여권 2027-09 이후·종합평의 자료·연구계획서·추천서 2통) · 학비 <b>석 40,000·박 48,000위안/년</b> · 장학금은 별도 공고",
      zh_note="<b>网上报名 2027-01-04~01-22</b>·<b>注册费 600 元不退</b>（缴费+材料两步均完成才算报名）·全日制 硕士·博士 · <b>硕士 新 HSK 4 级 210·博士 新 HSK 5 级 180</b>·18 周岁以上·同等学力不可 · <b>考试 2027 年 3 月中旬</b>（初试 材料综合评议·复试 线上综合面试·PPT 8 分钟·问答 7 分钟） · 材料 13 项（个人陈述 1,000 字·护照 2027-09 以后·综合评议材料·研究计划书·推荐信 2 封） · 学费 <b>硕士 40,000·博士 48,000 元/年</b> · 奖学金另行公告",
      en_note="<b>Online application 4–22 January 2027</b> · <b>registration fee 600 RMB non-refundable</b> (fee plus documents both complete the application) · full-time master's and doctorate · <b>master's new HSK Level 4 210 · doctorate new HSK Level 5 180</b> · aged 18+ · no equivalent qualifications · <b>exams mid-March 2027</b> (first stage document review; second stage online interview, PPT 8 minutes, Q&amp;A 7 minutes) · 13 documents (personal statement 1,000 characters · passport valid after September 2027 · review materials · research plan · 2 recommendation letters) · tuition <b>master's 40,000, doctorate 48,000 RMB a year</b> · scholarships separately announced"),
 dict(slug="cad-grad-2027", cafe=231, order=231, date="2027-03-13",
      ko_rot="중앙희극학원 2027 대학원", zh_rot="中央戏剧学院 2027 研究生", en_rot="Central Academy of Drama 2027 Graduate",
      ko_date="2027년 3월 13일", zh_date="2027年3月13日", en_date="13 March 2027",
      ko="중앙희극학원 2027 외국인 석사(전일제 전문형 135400 연극영상·6개 학과 7개 방향·3년·서류 접수 2027-03-09~03-13 17시 이메일·중국 연구생모집정보망 미이용·시험 2027년 4월 초시·복시 베이징 교내·외국 일반 여권·학사 이상·최근 2년 내 HSK 5급 210 또는 6급·서류 7종(여권·HSK·학위 인증·성적표·체검·무범죄·2인치 사진)·학비 42,000위안/학년·등록비 480위안 불환·1938년 옌안·1950년 창립·교육부 직속·쌍일류·둥청·창핑 캠퍼스·연기·연출·무대미술·연극문학·뮤지컬·오페라·무용극·영화TV 등 12개 학과)",
      zh="中央戏剧学院 2027 年外国留学生硕士（全日制 专业型 135400 戏剧与影视·6 个系 7 个方向·3 年·材料接收 2027-03-09~03-13 17 时 邮件提交·不经中国研究生招生信息网·考试 2027 年 4 月 初试·复试 北京校内·外国普通护照·学士以上·近 2 年内 HSK 5 级 210 或 6 级·材料 7 项（护照·HSK·学位认证·成绩单·体检·无犯罪记录·2 寸照片）·学费 42,000 元/学年·报名费 480 元不退·1938 年延安·1950 年建院·教育部直属·双一流·东城·昌平校区·表演·导演·舞台美术·戏剧文学·音乐剧·歌剧·舞剧·电影电视等 12 个系部）",
      en="Central Academy of Drama 2027 international master's (full-time professional 135400 Theatre and Film · 7 directions in 6 departments · 3 years · documents 9–13 March 2027 until 17:00 by email · not via the China Graduate Admissions Network · exams April 2027, first and second stage on campus in Beijing · ordinary foreign passport · bachelor's or above · HSK Level 5 210 or Level 6 within the last 2 years · 7 documents (passport, HSK, degree authentication, transcripts, medical, non-criminal record, 2-inch photo) · tuition 42,000 RMB a year · registration fee 480 RMB non-refundable · 1938 Yan'an · founded 1950 · directly under the Ministry of Education · Double First-Class · Dongcheng and Changping campuses · acting, directing, stage design, dramatic literature, musical theatre, opera, dance drama, film and television — 12 departments)",
      ko_note="<b>서류 접수 2027-03-09~03-13 17시(베이징 시간)·이메일 제출</b>·중국 연구생모집정보망 미이용 · 전일제 전문형 135400 연극영상·<b>6개 학과 7개 방향</b>·3년 · 학사 이상·<b>최근 2년 내 HSK 5급 210 또는 6급</b> · <b>시험 2027년 4월 초시·복시(베이징 교내)</b>·응시 언어 중국어 · 서류 7종(여권·HSK·학위 인증·성적표·체검·무범죄·2인치 사진) · 학비 <b>42,000위안/학년</b>·등록비 480위안(불환·통지 후 3일 내)",
      zh_note="<b>材料接收 2027-03-09~03-13 17 时（北京时间）·邮件提交</b>·不经中国研究生招生信息网 · 全日制 专业型 135400 戏剧与影视·<b>6 个系 7 个方向</b>·3 年 · 学士以上·<b>近 2 年内 HSK 5 级 210 或 6 级</b> · <b>考试 2027 年 4 月 初试·复试（北京校内）</b>·考试语言中文 · 材料 7 项（护照·HSK·学位认证·成绩单·体检·无犯罪记录·2 寸照片） · 学费 <b>42,000 元/学年</b>·报名费 480 元（不退·通知后 3 日内）",
      en_note="<b>Documents 9–13 March 2027 until 17:00 (Beijing time), by email</b> · not via the China Graduate Admissions Network · full-time professional 135400 Theatre and Film · <b>7 directions in 6 departments</b> · 3 years · bachelor's or above · <b>HSK Level 5 210 or Level 6 within the last 2 years</b> · <b>exams April 2027, first and second stage on campus in Beijing</b>, in Chinese · 7 documents (passport · HSK · degree authentication · transcripts · medical · non-criminal record · 2-inch photo) · tuition <b>42,000 RMB a year</b> · registration fee 480 RMB (non-refundable, within 3 days of notice)"),
]

U = []

SHORT = {
    'shutcm-grad-2027': ('상하이중의약대 대학원', '上海中医药大学 研究生', 'Shanghai University of TCM Graduate'),
    'sues-grad-2027': ('상하이공정기술대 대학원', '上海工程技术大学 研究生', 'Shanghai University of Engineering Science Graduate'),
    'ynau-grad-2027': ('윈난농업대 대학원', '云南农业大学 研究生', 'Yunnan Agricultural University Graduate'),
    'shcm-grad-2027': ('상하이음악학원 대학원', '上海音乐学院 研究生', 'Shanghai Conservatory of Music Graduate'),
    'cad-grad-2027': ('중앙희극학원 대학원', '中央戏剧学院 研究生', 'Central Academy of Drama Graduate'),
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
        d['version'] = '2026-12-29c'
        d['updated'] = '2026-12-29 17:00'
        json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('banner items', len(d['items']), 'removed past', removed, 'added', len(add))
    print('done')


if __name__ == '__main__':
    main()
