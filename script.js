/* 니하오유학 1999 — 메인 화면 샘플 스크립트
   1) 오늘 날짜로 D-day 계산  2) 상단 마감 알림 회전  3) 알림 닫기
   4) 모바일 메뉴  5) 언어 토글 안내                                     */
(function () {
  "use strict";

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
    if (d < 0) return "마감";
    if (d === 0) return "오늘 마감";
    return "D-" + d;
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

  /* ---------- 모바일 메뉴 ---------- */
  var burger = document.getElementById("burger");
  var mobileNav = document.getElementById("mobileNav");
  if (burger && mobileNav) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? "메뉴 닫기" : "메뉴 열기");
    });
    var links = mobileNav.querySelectorAll("a");
    for (var j = 0; j < links.length; j++) {
      links[j].addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        burger.setAttribute("aria-expanded", "false");
        burger.setAttribute("aria-label", "메뉴 열기");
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

  var copyBtns = document.querySelectorAll("[data-copy]");
  for (var c = 0; c < copyBtns.length; c++) {
    copyBtns[c].addEventListener("click", function () {
      var val = this.getAttribute("data-copy");
      var label = this.getAttribute("data-copy-label") || "ID";
      copyText(val);
      say(label + " " + val + " 을 복사했습니다. 상담 창에 붙여넣어 주세요.");
    });
  }

  /* ---------- 언어 토글 (중국어·영어는 준비 중) ---------- */
  var toast = document.getElementById("toast");
  var toastTimer = null;
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove("is-on"); }, 2600);
  }

  var langBtns = document.querySelectorAll(".lang-btn");
  for (var k = 0; k < langBtns.length; k++) {
    langBtns[k].addEventListener("click", function () {
      var lang = this.getAttribute("data-lang");
      if (!lang) {
        say("한국어 버전으로 보고 계십니다.");
        return;
      }
      say(lang === "zh"
        ? "중국어 버전은 2단계에서 열립니다. (준비 중)"
        : "English version is coming in stage 2. (준비 중)");
    });
  }
})();
