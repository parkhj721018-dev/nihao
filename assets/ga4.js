/* 니하오유학 홈페이지 — GA4 방문자 집계 (설치 준비만 된 상태)
 *
 * 쓰는 법: 아래 NIHAO_GA4_ID 의 빈 따옴표 안에 구글 애널리틱스 4 측정 ID
 *          (G-XXXXXXXXXX)를 넣는 것만으로 이 파일을 불러오는 모든 페이지에서 집계가 켜집니다.
 *          비어 있는 동안에는 아무 것도 내려받지도, 보내지도 않습니다.
 */
var NIHAO_GA4_ID = "";

(function () {
  if (!NIHAO_GA4_ID) return;
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(NIHAO_GA4_ID);
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("js", new Date());
  gtag("config", NIHAO_GA4_ID, { anonymize_ip: true });
})();
