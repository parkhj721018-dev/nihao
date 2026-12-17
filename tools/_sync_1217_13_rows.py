# -*- coding: utf-8 -*-
"""12-17 13시 회차: 3개 언어 첫 화면(카드·회전 알림·마감일 표) 반영 스크립트"""
import re, sys

ROWS = {
"ko": [
 ("2026-12-18","2026. 12. 18",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/Oul4/249" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 학교 2027 입학요강 보기" aria-label="상해중학국제부 2027 초1 입학요강 — 다음 카페에서 새 창으로 열기"><strong>상해중학국제부 초1</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">上海中学国际部</span></td>',
  "2027. 03. 02",
  "1차 **12. 18 13:30** 마감·활동 2027. 01. 09 / 2차 03. 02·활동 03. 20 · 한 학생 1회만 응시 · 학비 초 7만/학기(연 14만)·중 7.5만·고 7.8만 · 등록비 1,000(불환) · **상하이 재직·거주 증명 필수** · 徐汇·张江·临港·虹口·奉贤"),
 ("2026-12-30","2026. 12. 30",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/7jVm/141" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="심천대 2027 봄 중국어 연수 입학요강 — 다음 카페에서 새 창으로 열기"><strong>심천대 중국어 연수</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">深圳大学</span></td>',
  "2026. 12. 30",
  "2027. 03~07 **18주** · 학비 **11,000/학기**(연 22,000) · 신청비 400(불환) · 18~60세 · **교내 기숙 없음** · 沧海캠퍼스 · 정원 차면 조기 마감"),
 ("2026-12-31","2026. 12. 31",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/7jVm/143" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="천진대 2027 봄 중국어 연수 입학요강 — 다음 카페에서 새 창으로 열기"><strong>천진대 중국어 연수</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">天津大学</span></td>',
  "2027. 06. 30",
  "2027. 02 입학 · 학비 **7,000/학기·14,000/년** · 등록비 500(불환) · 보험 400/학기 · 기숙 15~60/일 · 반 15명·하루 4학시·주 20학시·최대 4학기 · 가을 03. 15~06. 30"),
 ("2026-12-31","2026. 12. 31",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/13" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 장학금 요강 보기" aria-label="윈난대 2027 윈난성 정부장학금 — 다음 카페에서 새 창으로 열기"><strong>윈난대 윈난성 장학금</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">云南大学</span></td>',
  "2026. 12. 31",
  "**학비·숙소·생활비·보험 전액** · 학부·석·박(비학위 불가) · HSK 4급 180 / IELTS 6.5·TOEFL 90 · **학부 CSCA 필수** · 서류 13종·계획서 1,000자·추천서 2통 · 성 교육청 승인"),
 ("2027-02-08","2027. 02. 08",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/Oul2/852" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="랴오닝대 2027 국제학생 입학요강 — 다음 카페에서 새 창으로 열기"><strong>랴오닝대</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">辽宁大学</span></td>',
  "2027. 07. 31",
  "02. 08은 **봄 어학연수** · **석·박 06. 30**·**학부 07. 31** · 학비 학부 1.8만·석 2.5만·박 3만·어학 1.3만 · HSK 4급 180 / **IELTS 5.0**·TOEFL 60 · **학부 CSCA 필수** · 등록비 800"),
 ("2027-02-28","2027. 02. 28",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/17" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 장학금 요강 보기" aria-label="절강대 2027 저장성 정부장학금 — 다음 카페에서 새 창으로 열기"><strong>절강대 저장성 장학금</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">浙江大学</span></td>',
  "2027. 02. 28",
  "학부 **2만**·대학원 **3만**/1년 · **중문 수업 전공만** · 다른 장학금 중복 불가 · 신청비 **800(불환)** · 한어언 전공은 05. 31 · 연구생은 무범죄 증명 추가"),
 ("2027-03-10","2027. 03. 10",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/15" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 장학금 요강 보기" aria-label="저장과기대 2027 CSC 고수평 장학금 — 다음 카페에서 새 창으로 열기"><strong>저장과기대 CSC 고수평</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">浙江科技大学</span></td>',
  "2027. 03. 10",
  "**석사만**·전액(학비·숙소·생활비·보험) · 영문 13·중문 5개 방향 · HSK 5 / IELTS 6.0·TOEFL 85 · **기관번호 11057** · **CSC(B류)+학교 두 시스템** 제출"),
 ("2027-03-31","2027. 03. 31",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/V6Iw/14" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 장학금 요강 보기" aria-label="동북대 2027 랴오닝성 장학금 — 다음 카페에서 새 창으로 열기"><strong>동북대 랴오닝성 장학금</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">东北大学</span></td>',
  "2027. 03. 31",
  "**박사만**·전성 **30명** · 학비·숙소·보험 면제 + **월 3,500** · 4년 중 **3년** 지원 · **지도교수 수락서 필수** · HSK 5급 180 · 40세 미만(1987. 09. 01 이후 출생)"),
 ("2027-04-15","2027. 04. 15",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/Oul2/851" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="중국과학원대 2027 국제 연구생 입학요강 — 다음 카페에서 새 창으로 열기"><strong>중국과학원대</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">中国科学院大学</span></td>',
  "2027. 04. 15",
  "석 3년·박 3~4년 · 110여 개 培养单位 · 학비 석 **3만**·박 **4만**(이공)/**3.4만**(문과) · **HSK 5급 180 / TOEFL·IELTS 필수** · 报名费 600(대부분 장학 지원자 면제) · 기숙 300~900/월"),
 ("2027-06-30","2027. 06. 30",
  '<td class="uni" data-label="대학"><a class="uni-link" href="https://cafe.daum.net/nihaoabroad/Oul2/850" target="_blank" rel="noopener" title="다음 카페 「니하오유학」에서 이 대학 2027 입학요강 보기" aria-label="중국약과대 2027 석·박사 입학요강 — 다음 카페에서 새 창으로 열기"><strong>중국약과대 석·박사</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">中国药科大学</span></td>',
  "2027. 06",
  "약학·중약학·생물학·생물의학공학·화학·공공관리 · 학비 석 **2.5만**(중문)/**3.2만**(영문)·박 **3.6만** · HSK 4급 / IELTS 6.5·TOEFL 90 · **CSC B 11. 30~02. 28 별도(기관 10316)**"),
],
"zh": [
 ("2026-12-18","2026. 12. 18",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/shsid-elementary-2027.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>上海中学国际部 一年级</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">SHSID</span></td>',
  "2027. 03. 02",
  "首场 **12. 18 13:30** 截止·入学活动 2027. 01. 09 / 第二场 03. 02·活动 03. 20 · 每位学生只考一次 · 学费小学 **7 万元/学期**（年 14 万元）、初中 7.5 万、高中 7.8 万 · 注册费 1,000 元不退 · **须在沪在职与居住证明**"),
 ("2026-12-30","2026. 12. 30",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/szu-language-2027.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>深圳大学 汉语进修</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">SZU</span></td>',
  "2026. 12. 30",
  "2027. 03~07 **18 周** · 学费 **11,000 元/学期**（年 22,000）· 报名费 400 元不退 · 18~60 周岁 · **校内不提供住宿** · 沧海校区 · 满额提前关闭"),
 ("2026-12-31","2026. 12. 31",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/tju-language-2027.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>天津大学 汉语进修</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">TJU</span></td>',
  "2027. 06. 30",
  "2027 年 2 月入学 · 学费 **7,000 元/学期·14,000 元/学年** · 报名费 500 元不退 · 保险 400 元/学期 · 宿舍 15~60 元/天 · 小班 15 人·每天 4 学时·每周 20 学时·最长 4 学期 · 秋季 03. 15~06. 30"),
 ("2026-12-31","2026. 12. 31",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/ynu-yunnan-scholarship-2027.html" title="在本站阅读该奖学金简章" aria-label="2027 奖学金简章 — 本站中文版"><strong>云南大学 云南省政府奖学金</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">YNU</span></td>',
  "2026. 12. 31",
  "**学费·住宿费·生活费·综合医疗保险全额** · 本科·硕士·博士（非学历不收）· HSK 4 级 180 / IELTS 6.5·TOEFL 90 · **本科须 CSCA** · 材料 13 项·学习计划 1,000 字·推荐信 2 封 · 省教育厅审批"),
 ("2027-02-08","2027. 02. 08",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/lnu-2027.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>辽宁大学</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">LNU</span></td>',
  "2027. 07. 31",
  "02. 08 为**春季汉语进修** · **硕博 06. 30**、**本科 07. 31** · 学费本科 1.8 万·硕士 2.5 万·博士 3 万·进修 1.3 万 · HSK 4 级 180 / **IELTS 5.0**·TOEFL 60 · **本科须 CSCA** · 报名费 800 元"),
 ("2027-02-28","2027. 02. 28",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/zju-zhejiang-scholarship-2027.html" title="在本站阅读该奖学金简章" aria-label="2027 奖学金简章 — 本站中文版"><strong>浙江大学 浙江省政府奖学金</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">ZJU</span></td>',
  "2027. 02. 28",
  "本科 **2 万元**、研究生 **3 万元/学年**，均资助 1 年 · **仅中文授课专业** · 不可与其他奖学金同时获得 · 申请费 **800 元不退** · 汉语言专业 05. 31 · 研究生另交无犯罪记录证明"),
 ("2027-03-10","2027. 03. 10",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/zust-csc-2027.html" title="在本站阅读该奖学金简章" aria-label="2027 奖学金简章 — 本站中文版"><strong>浙江科技大学 CSC 高水平</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">ZUST</span></td>',
  "2027. 03. 10",
  "**仅硕士**·全额（学费·住宿·生活费·保险）· 英文 13 个、中文 5 个方向 · HSK 5 / IELTS 6.0·TOEFL 85 · **机构编号 11057** · **CSC（B 类）+ 学校两处提交**"),
 ("2027-03-31","2027. 03. 31",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/neu-liaoning-scholarship-2027.html" title="在本站阅读该奖学金简章" aria-label="2027 奖学金简章 — 本站中文版"><strong>东北大学 辽宁省政府奖学金</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">NEU</span></td>',
  "2027. 03. 31",
  "**仅博士**·全省 **30 名** · 学费·住宿·保险免费 + **月 3,500 元** · 4 年学制资助 **3 年** · **须先取得导师接收函** · HSK 5 级 180 · 40 周岁以下（1987. 09. 01 以后出生）"),
 ("2027-04-15","2027. 04. 15",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/ucas-grad-2027.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>中国科学院大学</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">UCAS</span></td>',
  "2027. 04. 15",
  "硕士 3 年·博士 3~4 年 · 110 多个培养单位 · 学费硕士 **3 万**、博士 **4 万**（理工）/**3.4 万**（文科）· **HSK 5 级 180 / TOEFL·IELTS 必备** · 报名费 600 元（多数奖学金申请者免）· 宿舍 300~900 元/月"),
 ("2027-06-30","2027. 06. 30",
  '<td class="uni" data-label="学校"><a class="uni-link" href="guide/cpu-grad-2027.html" title="在本站阅读该校 2027 招生简章" aria-label="2027 招生简章 — 本站中文版"><strong>中国药科大学 研究生</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">CPU</span></td>',
  "2027. 06",
  "药学·中药学·生物学·生物医学工程·化学·公共管理 · 学费硕士 **2.5 万**（中文）/**3.2 万**（英文）、博士 **3.6 万** · HSK 4 级 / IELTS 6.5·TOEFL 90 · **CSC B 类 11. 30~02. 28 单独批次（机构号 10316）**"),
],
"en": [
 ("2026-12-18","2026. 12. 18",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/shsid-elementary-2027.html" title="Read this school\'s 2027 guide on this site" aria-label="2027 admissions guide — English edition on this site"><strong>Shanghai High School International Division, Grade 1</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">SHSID</span></td>',
  "2027. 03. 02",
  "First round closes **18 Dec, 13:30**, assessment 9 January 2027; second closes 2 March, assessment 20 March · one sitting per child · tuition **70,000 RMB a semester** for primary (140,000 a year), 75,000 middle, 78,000 high · 1,000 RMB fee not refunded · **Shanghai employment and residence proof required**"),
 ("2026-12-30","2026. 12. 30",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/szu-language-2027.html" title="Read this university\'s 2027 guide on this site" aria-label="2027 admissions guide — English edition on this site"><strong>Shenzhen University, Chinese course</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">SZU</span></td>',
  "2026. 12. 30",
  "March to July 2027, **18 weeks** · tuition **11,000 RMB a semester** (22,000 a year) · 400 RMB fee not refunded · ages 18 to 60 · **no on-campus housing** · Canghai campus · closes early when full"),
 ("2026-12-31","2026. 12. 31",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/tju-language-2027.html" title="Read this university\'s 2027 guide on this site" aria-label="2027 admissions guide — English edition on this site"><strong>Tianjin University, Chinese course</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">TJU</span></td>',
  "2027. 06. 30",
  "February 2027 entry · tuition **7,000 RMB a semester, 14,000 a year** · 500 RMB fee not refunded · insurance 400 a semester · dormitory 15 to 60 RMB a day · classes of 15, four hours a day and 20 a week, up to four semesters · autumn 15 March to 30 June"),
 ("2026-12-31","2026. 12. 31",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/ynu-yunnan-scholarship-2027.html" title="Read this scholarship guide on this site" aria-label="2027 scholarship guide — English edition on this site"><strong>Yunnan University, Yunnan Provincial Scholarship</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">YNU</span></td>',
  "2026. 12. 31",
  "**Tuition, housing, stipend and insurance fully covered** · bachelor's, master's and doctoral, no non-degree students · HSK 4 at 180 / IELTS 6.5 or TOEFL 90 · **CSCA for bachelor's** · 13 documents, a 1,000-character plan and two references · provincial approval"),
 ("2027-02-08","2027. 02. 08",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/lnu-2027.html" title="Read this university\'s 2027 guide on this site" aria-label="2027 admissions guide — English edition on this site"><strong>Liaoning University</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">LNU</span></td>',
  "2027. 07. 31",
  "8 February is the **spring language course**; **graduates 30 June**, **bachelor's 31 July** · tuition 18,000 bachelor's, 25,000 master's, 30,000 doctoral, 13,000 language · HSK 4 at 180 / **IELTS 5.0**, TOEFL 60 · **CSCA for bachelor's** · 800 RMB fee"),
 ("2027-02-28","2027. 02. 28",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/zju-zhejiang-scholarship-2027.html" title="Read this scholarship guide on this site" aria-label="2027 scholarship guide — English edition on this site"><strong>Zhejiang University, Zhejiang Provincial Scholarship</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">ZJU</span></td>',
  "2027. 02. 28",
  "**20,000 RMB** for bachelor's, **30,000 a year** for new graduate students, one year each · **Chinese-taught programmes only** · cannot be held with another scholarship · **800 RMB fee, not refunded** · Chinese language major to 31 May · non-criminal record for graduates"),
 ("2027-03-10","2027. 03. 10",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/zust-csc-2027.html" title="Read this scholarship guide on this site" aria-label="2027 scholarship guide — English edition on this site"><strong>ZUST, CSC High Level Graduate</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">ZUST</span></td>',
  "2027. 03. 10",
  "**Master's only**, fully funded · 13 English and five Chinese directions · HSK 5 / IELTS 6.0 or TOEFL 85 · **agency number 11057** · **filed in both the CSC system (Type B) and the university system**"),
 ("2027-03-31","2027. 03. 31",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/neu-liaoning-scholarship-2027.html" title="Read this scholarship guide on this site" aria-label="2027 scholarship guide — English edition on this site"><strong>Northeastern University, Liaoning Provincial Scholarship</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">NEU</span></td>',
  "2027. 03. 31",
  "**Doctoral only**, **30 places** province-wide · tuition, housing and insurance free plus **3,500 RMB a month** · **three of four years funded** · **supervisor's acceptance letter first** · HSK 5 at 180 · under 40 (born on or after 1 Sept 1987)"),
 ("2027-04-15","2027. 04. 15",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/ucas-grad-2027.html" title="Read this university\'s 2027 guide on this site" aria-label="2027 admissions guide — English edition on this site"><strong>University of Chinese Academy of Sciences</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">UCAS</span></td>',
  "2027. 04. 15",
  "Master's three years, doctorate three to four · more than 110 institutes · tuition **30,000** for master's, **40,000** science or **34,000** humanities for doctorates · **HSK 5 at 180 / TOEFL or IELTS required** · 600 RMB fee waived for most scholarship applicants · rooms 300 to 900 RMB a month"),
 ("2027-06-30","2027. 06. 30",
  '<td class="uni" data-label="University"><a class="uni-link" href="guide/cpu-grad-2027.html" title="Read this university\'s 2027 guide on this site" aria-label="2027 admissions guide — English edition on this site"><strong>China Pharmaceutical University, graduate</strong><i class="ext" aria-hidden="true">↗</i></a><span class="zh">CPU</span></td>',
  "2027. 06",
  "Pharmacy, Chinese materia medica, biology, biomedical engineering, chemistry and public administration · tuition **25,000** Chinese or **32,000** English for master's, **36,000** doctorates · HSK 4 / IELTS 6.5 or TOEFL 90 · **CSC Type B runs separately, 30 Nov to 28 Feb, agency 10316**"),
],
}

UNIROW = '            <tr>\n            {uni}\n            <td class="date" data-label="{dl1}"><b>{d1}</b><span class="dd" data-date="{iso}"></span></td>\n            <td class="date2" data-label="{dl2}">{d2}</td>\n            <td class="note" data-label="{dl3}">{note}</td>\n          </tr>\n'

LBL = {
 "ko": ("가장 먼저 닫히는 문","자비·일반 접수","비고"),
 "zh": ("最早截止的一轮","自费·普通申请","备注"),
 "en": ("First round to close","Self-funded · general","Notes"),
}

def md(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)

def insert_rows(path, lang):
    s = open(path, encoding="utf-8").read()
    b = s.index("<tbody>") + len("<tbody>")
    e = s.index("</tbody>")
    body = s[b:e]
    trs = re.findall(r"\s*<tr>.*?</tr>", body, re.S)
    def dkey(tr):
        m = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tr)
        return m.group(1) if m else "9999"
    new = []
    dl1, dl2, dl3 = LBL[lang]
    for iso, d1, uni, d2, note in ROWS[lang]:
        new.append(UNIROW.format(uni=uni, dl1=dl1, dl2=dl2, dl3=dl3, d1=d1, iso=iso, d2=d2, note=md(note)))
    items = [(dkey(t), t) for t in trs] + [(r[0], n) for r, n in zip(ROWS[lang], new)]
    items.sort(key=lambda x: x[0])
    out = "".join("\n" + t.rstrip() + "\n          " for _, t in items)
    s2 = s[:b] + out + "\n        " + s[e:]
    open(path, "w", encoding="utf-8").write(s2)
    print(path, "rows", len(trs), "->", len(items))

for lang, path in (("ko","index.html"),("zh","zh/index.html"),("en","en/index.html")):
    insert_rows(path, lang)
