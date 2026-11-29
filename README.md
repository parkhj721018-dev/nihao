# 니하오유학 홈페이지

1999년부터 베이징 현지에서 함께해 온 중국 유학 전문 **니하오유학**의 공식 홈페이지입니다.
현재는 **메인 화면 한 장**이 실제로 동작하는 반응형 HTML로 올라와 있습니다.

![데스크톱 첫 화면](docs/preview-desktop.jpg)
<img src="docs/preview-mobile.jpg" alt="모바일 첫 화면" width="260">

## 보는 방법

- `index.html`을 브라우저로 열면 바로 보입니다. 외부 인터넷 없이 동작합니다(글꼴·이미지 모두 저장소 안에 있음).
- 서버 설정 없이 열리므로, GitHub Pages·Netlify 같은 정적 호스팅에 그대로 올려도 됩니다.

## 파일 구조

| 경로 | 내용 |
|---|---|
| `index.html` | 화면 구조와 글 |
| `style.css` | 디자인 — 색·여백·반응형(모바일 메뉴 포함) |
| `script.js` | 마감 D-day 계산, 상단 알림 회전, 알림 닫기, 모바일 메뉴, 언어 토글 |
| `assets/hero-banner.png` | 히어로 배경 컷 (1492×941) |
| `assets/banner-original.png` | 카페 배너 원본 (1672×941) — 화면에는 쓰지 않는 소스 원본 |
| `fonts/` | Pretendard Regular·Medium·SemiBold·Bold (woff2) — 오프라인에서도 같은 글꼴 |
| `docs/preview-*.jpg` | 위 미리보기 이미지 |
| `tools/capture.py` | 미리보기 4장(`preview-*.png`)을 다시 만드는 스크립트 |

## 화면에 들어간 실제 데이터 (기준일 2026-11-28)

- **상단 D-day 알림**: HSK 12/3 IBT 접수 마감, 복단대 석·박사 12/10, 베이징대(본과) 12/25, 베이징사범대 CSC 1/25. D-day는 저장값이 아니라 **오늘 날짜로 자바스크립트가 계산**합니다(`script.js`).
- **마감일 표 8개 대학**: 복단대 · 베이징대 · 베이징항공항천대 · 절강대 · 인민대 · 베이징사범대 · 중앙민족대 · 베이징이공대 — 원문에서 확인한 값만 실었습니다.
- **연락처**: 위챗 `parkhj1018` / `nihao1999china`, 카톡 `97zhen` / `parkhj1018`, 중국 `135-0100-8924`, 한국 `010-3019-6990`, 메일 `97zhen@hanmail.net` / `nihaouhak01@naver.com`.
- **채널 링크**: 네이버 카페 · 다음 카페 · 유학블로그(parkhj1018) · 문화블로그(nihaouhak01) · 유튜브 · 인스타그램.

## 아직 넣지 않은 것

- 사업자등록번호·주소·연혁 연차·상담 후기·상담비 정책 → 값이 확정되면 추가. 연차는 "1999년부터"로만 표기.
- **페이스북**: 주소가 없어 링크 없이 `페이지 준비 중` 타일로만 둠.
- **카톡 바로 문의 버튼**: 카카오톡 채널 주소가 없어 `#consult`(연락처 블록)로 연결. 실제 주소를 받으면 링크만 바꾸면 됨.
- 다른 페이지(석·박사 안내, 상담 신청 등)는 이번 범위가 아니라서 메뉴가 이 한 장의 해당 구역으로 이동.

## 이어서 작업할 때

- 화면을 고친 뒤 미리보기를 다시 만들려면:
  ```bash
  pip install playwright && playwright install chromium
  python3 tools/capture.py     # preview-desktop(-full).png, preview-mobile(-full).png 재생성
  ```
  (`tools/capture.py`는 `index.html`을 `file://`로 열어 캡처하므로 서버가 필요 없습니다.)
- 색·타이포는 `style.css` 맨 위 `:root` 변수에 모여 있습니다.
