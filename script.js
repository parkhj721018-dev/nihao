/* 니하오유학 1999 — 메인 화면 샘플 스크립트
   1) 오늘 날짜로 D-day 계산  2) 상단 마감 알림 회전  3) 알림 닫기
   4) 모바일 메뉴  5) 상담 ID 복사 (한국어·중국어·영어 페이지 공통)        */
(function () {
  "use strict";

  /* ---------- 페이지 언어 ---------- */
  var rawLang = (document.documentElement.lang || "ko").toLowerCase();
  var LANG = rawLang.indexOf("zh") === 0 ? "zh" : (rawLang.indexOf("en") === 0 ? "en" : "ko");

  var TXT = {
    ko: {
      end: "마감", today: "오늘 마감", day: function (d) { return "D-" + d; },
      open: "메뉴 열기", close: "메뉴 닫기",
      copy: function (label, val) { return label + " " + val + " 을 복사했습니다. 상담 창에 붙여넣어 주세요."; }
    },
    zh: {
      end: "已截止", today: "今天截止", day: function (d) { return "D-" + d; },
      open: "打开菜单", close: "关闭菜单",
      copy: function (label, val) { return label + " " + val + " 已复制，请粘贴到咨询窗口。"; }
    },
    en: {
      end: "Closed", today: "Closes today", day: function (d) { return "D-" + d; },
      open: "Open menu", close: "Close menu",
      copy: function (label, val) { return label + " " + val + " copied. Please paste it into the chat."; }
    }
  }[LANG];

  /* ---------- 오늘(한국 시간) ---------- */
  var todayUTC;
  try {
    var parts = new Intl.DateTimeFormat("en-CA", {
      timeZone: "Asia/Seoul", year: "numeric", month: "2-digit", day: "2-digit"
    }).format(new Date()).split("-");
    todayUTC = Date.UTC(+parts[0], +parts[1] - 1, +parts[2]);
  } catch (e) {
    var n = new Date();
    todayUTC = Date.UTC(n.getFullYear(), n.getMonth(), n.getDate());
  }

  function dday(iso) {
    var p = iso.split("-");
    return Math.round((Date.UTC(+p[0], +p[1] - 1, +p[2]) - todayUTC) / 86400000);
  }

  function ddText(d) {
    if (d < 0) return TXT.end;
    if (d === 0) return TXT.today;
    return TXT.day(d);
  }

  function ddClass(d) {
    if (d < 0) return "d-end";
    if (d === 0 || d <= 7) return "d-hot";
    if (d <= 30) return "d-soon";
    return "d-far";
  }

  var nodes = document.querySelectorAll(".dd[data-date]");
  for (var i = 0; i < nodes.length; i++) {
    var el = nodes[i];
    var d = dday(el.getAttribute("data-date"));
    el.textContent = ddText(d);
    el.classList.add(ddClass(d));
  }

  /* ---------- 상단 알림 회전 ---------- */
  var items = document.querySelectorAll(".rot-item");
  if (items.length > 1) {
    var idx = 0;
    setInterval(function () {
      items[idx].classList.remove("is-on");
      idx = (idx + 1) % items.length;
      items[idx].classList.add("is-on");
    }, 4500);
  }

  /* ---------- 알림 닫기 ---------- */
  var bar = document.getElementById("daybar");
  var barClose = document.getElementById("daybarClose");
  if (barClose) {
    barClose.addEventListener("click", function () {
      bar.classList.add("is-closed");
    });
  }

  /* ---------- 상단 마감 공지 배너 (지난 항목 숨김 · 닫기 기억) ---------- */
  var notice = document.getElementById("dlnotice");
  if (notice) {
    var nItems = notice.querySelectorAll(".dlnotice-item");
    var nMax = parseInt(notice.getAttribute("data-max"), 10) || 8;
    var nAlive = 0;
    for (var n = 0; n < nItems.length; n++) {
      var ndd = nItems[n].querySelector(".dd[data-date]");
      if (ndd && (dday(ndd.getAttribute("data-date")) < 0 || nAlive >= nMax)) {
        nItems[n].style.display = "none";
      } else {
        nAlive++;
      }
    }
    var nKey = "dlnotice-" + (notice.getAttribute("data-version") || "v1");
    var nClosed = false;
    try { nClosed = window.localStorage.getItem(nKey) === "1"; } catch (e) {}
    if (nClosed || nAlive === 0) notice.classList.add("is-closed");
    var nClose = notice.querySelector(".dlnotice-x");
    if (nClose) {
      nClose.addEventListener("click", function () {
        notice.classList.add("is-closed");
        try { window.localStorage.setItem(nKey, "1"); } catch (e) {}
      });
    }
  }

  /* ---------- 모바일 메뉴 ---------- */
  var burger = document.getElementById("burger");
  var mobileNav = document.getElementById("mobileNav");
  if (burger && mobileNav) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? TXT.close : TXT.open);
    });
    var links = mobileNav.querySelectorAll("a");
    for (var j = 0; j < links.length; j++) {
      links[j].addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        burger.setAttribute("aria-expanded", "false");
        burger.setAttribute("aria-label", TXT.open);
      });
    }
  }

  /* ---------- FAQ 아코디언 (한 번에 하나만 열기) ---------- */
  var faqItems = document.querySelectorAll(".faq-item");
  for (var f = 0; f < faqItems.length; f++) {
    faqItems[f].addEventListener("toggle", function () {
      if (!this.open) return;
      for (var g = 0; g < faqItems.length; g++) {
        if (faqItems[g] !== this) faqItems[g].open = false;
      }
    });
  }

  /* ---------- 상담 ID 복사 (카톡·위챗) ---------- */
  function copyText(text) {
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.top = "-1000px";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); } catch (e) {}
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).catch(fallback);
    } else {
      fallback();
    }
  }

  var toast = document.getElementById("toast");
  var toastTimer = null;
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove("is-on"); }, 2600);
  }

  var copyBtns = document.querySelectorAll("[data-copy]");
  for (var c = 0; c < copyBtns.length; c++) {
    copyBtns[c].addEventListener("click", function () {
      var val = this.getAttribute("data-copy");
      var label = this.getAttribute("data-copy-label") || "ID";
      copyText(val);
      say(TXT.copy(label, val));
    });
  }

  /* ---------- 언어 전환 ----------
     상단·푸터의 한국어 / 中文 / English 는 각 언어 정적 페이지로 이동하는 링크입니다.
     (index.html → en/, zh/ · en/index.html · zh/index.html 상호 링크)              */
})();
