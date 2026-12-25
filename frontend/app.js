// ============================================================
// KITOBBOR — TÖLIQ OPTIMALLASHTIRILGAN APP.JS
// SRS talablariga mos: 4 rol, Smart Queue, Bron limiti, NFC, PDF Read
// ============================================================
(function () {
  'use strict';

  // ================= API KONFIGURATSIYA =================
  const API_BASE = (window.location.hostname === "127.0.0.1" || window.location.hostname === "localhost")
    ? "http://127.0.0.1:8000/api"
    : "https://kitobbor.onrender.com/api";

  // ================= YORDAMCHI: Global stateʼga kirish =================
  function getState() {
    return window.state || null;
  }

  // ================= YORDAMCHI: Global funksiyalarni chaqirish =================
  function callGlobal(fnName, ...args) {
    if (typeof window[fnName] === "function") {
      return window[fnName](...args);
    }
    return null;
  }

  // ================= NFC AVTOMATIK LOGIN =================
  function nfcAutoLogin() {
    const params = new URLSearchParams(window.location.search);
    const token = params.get("token");
    if (!token) return;

    console.log("[NFC] Token topildi, login boshlanadi...");

    fetch(API_BASE + "/auth/me", {
      method: "GET",
      headers: { "Authorization": "Bearer " + token }
    })
      .then(res => {
        if (!res.ok) throw new Error("token yoki server xatosi (" + res.status + ")");
        return res.json();
      })
      .then(user => {
        console.log("[NFC] Foydalanuvchi:", user);
        window.history.replaceState({}, document.title, window.location.pathname);
        localStorage.setItem("student_id", user.id);

        callGlobal("finishLogin", user, token);

        if (!getState()) {
          localStorage.setItem("kb_user", JSON.stringify(user));
          localStorage.setItem("kb_token", token);
        }

        callGlobal("showToast", "NFC orqali xush kelibsiz, " + (user.full_name || user.username) + "!", "success");

        setTimeout(() => {
          console.log("[NFC] Barcode skaner ochilmoqda...");
          callGlobal("openBarcodeModal", { mode: "student", studentId: user.id });
        }, 1500);
      })
      .catch(err => {
        console.error("[NFC] Login xatosi:", err);
        callGlobal("showToast", "NFC login xatosi: " + err.message, "error");
      });
  }

  window.startNfcLogin = function () {
    const status = document.getElementById("nfc-login-status");
    if (status) {
      status.classList.remove("hidden");
      status.textContent = "📡 Kartani NFC oʼquvchiga tekkizing — tizim avtomatik kiritadi.";
    }
    callGlobal("showToast", "Kartani tekkizing, avtomatik kirish boshlandi...", "info");
  };

  // ================= RÖYXATDAN ÖTISH =================
  window.openRegisterModal = function () {
    const errEl = document.getElementById("register-error");
    const succEl = document.getElementById("register-success");
    const modal = document.getElementById("register-modal");
    if (errEl) errEl.classList.add("hidden");
    if (succEl) succEl.classList.add("hidden");
    if (modal) modal.classList.remove("hidden");
    setTimeout(() => {
      const inp = document.getElementById("reg-fullname");
      if (inp) inp.focus();
    }, 50);
  };

  window.closeRegisterModal = function () {
    const modal = document.getElementById("register-modal");
    if (modal) modal.classList.add("hidden");
  };

  window.toggleRegPasswordVisibility = function () {
    const inp = document.getElementById("reg-password");
    if (inp) inp.type = inp.type === "password" ? "text" : "password";
  };

  window.handleRegisterSubmit = async function (e) {
    e.preventDefault();

    const fullname = document.getElementById("reg-fullname").value.trim();
    const username = document.getElementById("reg-username").value.trim().toLowerCase();
    const email = document.getElementById("reg-email").value.trim().toLowerCase();
    const studentId = document.getElementById("reg-student-id").value.trim();
    const password = document.getElementById("reg-password").value;
    const passwordConfirm = document.getElementById("reg-password-confirm").value;

    const errBox = document.getElementById("register-error");
    const successBox = document.getElementById("register-success");
    const btn = document.getElementById("register-submit-btn");

    if (errBox) errBox.classList.add("hidden");
    if (successBox) successBox.classList.add("hidden");

    if (password.length < 6) {
      if (errBox) { errBox.textContent = "Parol kamida 6 belgidan iborat boʼlishi kerak!"; errBox.classList.remove("hidden"); }
      return;
    }

    if (password !== passwordConfirm) {
      if (errBox) { errBox.textContent = "Parollar mos kelmadi!"; errBox.classList.remove("hidden"); }
      return;
    }

    if (!/^[a-zA-Z0-9_]+$/.test(username)) {
      if (errBox) { errBox.textContent = "Username faqat harf, raqam va _ belgisidan iborat boʼlishi kerak!"; errBox.classList.remove("hidden"); }
      return;
    }

    if (!/^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/.test(email)) {
      if (errBox) { errBox.textContent = "Email formati notoʼgʼri!"; errBox.classList.remove("hidden"); }
      return;
    }

    if (btn) {
      btn.disabled = true;
      btn.innerHTML = `<span class="w-4 h-4 border-2 border-white/40 border-t-white rounded-full animate-spin inline-block"></span><span class="ml-2">Yaratilmoqda...</span>`;
    }

    try {
      const res = await fetch(`${API_BASE}/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          full_name: fullname,
          username: username,
          email: email,
          student_id: studentId || null,
          password: password
        })
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.detail || "Roʼyxatdan oʼtishda xatolik");
      }

      if (successBox) {
        successBox.textContent = "✅ Muvaffaqiyatli roʼyxatdan oʼtdingiz!";
        successBox.classList.remove("hidden");
      }

      setTimeout(() => {
        window.closeRegisterModal();
        callGlobal("openLoginModal", "Roʼyxatdan oʼtdingiz! Endi login va parolingiz bilan kiring.");
        const loginUsername = document.getElementById("login-username");
        if (loginUsername) loginUsername.value = username;
      }, 2000);

    } catch (err) {
      if (errBox) { errBox.textContent = "❌ " + err.message; errBox.classList.remove("hidden"); }
    } finally {
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = `<span>Roʼyxatdan oʼtish</span>`;
      }
    }
  };

  // ================= SMART QUEUE (FR-06) =================
  window.joinQueue = async function (bookId) {
    const state = getState();
    if (!state || !state.user) {
      callGlobal("openLoginModal", "Navbatga yozilish uchun tizimga kiring.");
      return;
    }

    const role = state.user.role;
    if (!["user", "admin", "super_admin"].includes(role)) {
      callGlobal("showToast", "Sizning rolingiz navbatga yozilishga ruxsat bermaydi.", "error");
      return;
    }

    try {
      const res = await fetch(`${API_BASE}/queue/join`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": `Bearer ${state.token}`
        },
        body: JSON.stringify({ book_id: bookId })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Xatolik");

      callGlobal("showToast", `✅ Navbatga yozildingiz! Örningiz: ${data.position}`, "success");
      callGlobal("loadBooks");
    } catch (err) {
      callGlobal("showToast", `❌ ${err.message}`, "error");
    }
  };

  window.leaveQueue = async function (bookId) {
    const state = getState();
    if (!state || !state.token) return;

    try {
      const res = await fetch(`${API_BASE}/queue/${bookId}`, {
        method: "DELETE",
        headers: { "Authorization": `Bearer ${state.token}` }
      });
      if (!res.ok) throw new Error("Navbatdan chiqishda xatolik");

      callGlobal("showToast", "Navbatdan chiqdingiz.", "info");
      callGlobal("loadBooks");
    } catch (err) {
      callGlobal("showToast", `❌ ${err.message}`, "error");
    }
  };

  window.loadMyQueue = async function () {
    const state = getState();
    if (!state || !state.token) return;
    // Demo token bilan backend'ga so'rov yubormaslik
    if (state.token.startsWith("demo-")) {
      state.myQueue = [];
      return;
    }
    try {
      const res = await fetch(`${API_BASE}/queue/my`, {
        headers: { "Authorization": `Bearer ${state.token}` }
      });
      if (res.ok) {
        state.myQueue = await res.json();
      }
    } catch (_) {}
  };;

  // ================= BRON QILISH (AC-04.3: Bron limiti) =================
  window.reserveBook = async function (bookId) {
    const state = getState();

    // MUHIM: state yoʼq yoki user yoʼq boʼlsa → login soʼrash
    if (!state || !state.user) {
      if (state) state.pendingBookId = bookId;
      callGlobal("openLoginModal", "Kitob bron qilish uchun universitet tomonidan berilgan akkauntga kirishingiz talab qilinadi.");
      return;
    }

    // Rol tekshiruvi
    const role = state.user.role;
    if (!["user", "admin", "super_admin"].includes(role)) {
      callGlobal("showToast", "Sizning rolingiz bron qilishga ruxsat bermaydi.", "error");
      return;
    }

    const book = state.books.find(b => b.id === bookId);
    if (!book || !book.is_available) return;

    // AC-04.3: Faol bron borligini tekshirish (faqat user uchun)
    if (role === "user") {
      const hasActive = state.books.some(b => b.reserved_by === state.user.username && !b.is_available);
      if (hasActive) {
        callGlobal("showToast", "Sizda faol bron mavjud. Bir vaqtda faqat 1 ta kitobni bron qilish mumkin.", "error");
        return;
      }
    }

    if (state.isOnline && state.token) {
      try {
        const res = await fetch(`${API_BASE}/reserve`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${state.token}`
          },
          body: JSON.stringify({ book_id: bookId })
        });

        if (!res.ok) {
          const err = await res.json();
          callGlobal("showToast", err.detail || "Bron qilishda xatolik", "error");
          return;
        }
      } catch (err) {
        callGlobal("showToast", "Server bilan aloqa yoʼq", "error");
        return;
      }
    }

    book.is_available = false;
    book.reserved_by = state.user.username;
    state.reservationTimers[bookId] = Date.now() + 2 * 60 * 60 * 1000;
    localStorage.setItem("kb_timers", JSON.stringify(state.reservationTimers));

    callGlobal("renderBooks");
    callGlobal("renderDailyRecommendation");
    callGlobal("updateWidgetsAndBadges");
    callGlobal("showToast", `"${book.title}" 2 soatga bron qilindi! NFC terminalda olib keting.`, "success");
  };

  // ================= FR-10 (A): PDF ÖQISH (Yangi tabda) =================
  window.openBookReader = function (bookId) {
    const state = getState();
    const book = state?.books?.find(b => b.id === bookId);

    if (!book) {
      callGlobal("showToast", "Kitob topilmadi.", "error");
      return;
    }

    if (!state || !state.user) {
      callGlobal("openLoginModal", "Kitobni oʼqish uchun tizimga kiring.");
      return;
    }

    const role = state.user.role;
    if (!["user", "admin", "super_admin"].includes(role)) {
      callGlobal("showToast", "Sizning rolingiz kitob oʼqishga ruxsat bermaydi.", "error");
      return;
    }

    const pdfUrl = book.pdf_url || `/pdfs/${book.isbn || book.id}.pdf`;
    callGlobal("showToast", `"${book.title}" ochilmoqda...`, "info");

    const newTab = window.open(pdfUrl, "_blank");
    if (!newTab || newTab.closed) {
      callGlobal("showToast", "Brauzer yangi tabni blokladi. Pop-up ruxsatini bering.", "error");
    }
  };

  // ================= NFC LOGIN ISHGA TUSHIRISH =================
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", nfcAutoLogin);
  } else {
    nfcAutoLogin();
  }

})();
