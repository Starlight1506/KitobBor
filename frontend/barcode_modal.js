(() => {
  const API_BASE = "https://kitobbor.onrender.com";
  let scanner = null;
  let currentOpts = { mode: "student", studentId: null };
  let lastCode = "", lastTime = 0;

  function ensureModal() {
    if (document.getElementById("kb-barcode-modal")) return;
    const modal = document.createElement("div");
    modal.id = "kb-barcode-modal";
    modal.style.cssText = "display:none;position:fixed;inset:0;z-index:9999;background:rgba(2,6,23,0.85);align-items:center;justify-content:center;padding:16px;font-family:sans-serif;";
    modal.innerHTML = `
      <div style="width:100%;max-width:440px;background:#0f172a;color:#f8fafc;border:1px solid #334155;border-radius:14px;padding:18px;box-shadow:0 20px 50px rgba(0,0,0,0.5);">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <h3 id="kb-modal-title" style="margin:0;font-size:17px;">📷 Kitob shtrix-kodini skanerlang</h3>
          <button onclick="closeBarcodeModal()" style="background:#334155;color:#fff;border:none;border-radius:6px;padding:6px 10px;cursor:pointer;">✕</button>
        </div>
        <div id="kb-barcode-reader" style="width:100%;border-radius:10px;overflow:hidden;background:#000;"></div>
        <div style="margin-top:12px;display:flex;gap:8px;">
          <input id="kb-manual-code" type="text" placeholder="ISBN / Shtrix-kod..." style="flex:1;padding:9px;border-radius:8px;border:1px solid #475569;background:#1e293b;color:#fff;">
          <button onclick="submitBarcodeCheckout(document.getElementById('kb-manual-code').value)" style="padding:9px 14px;background:#22c55e;color:#000;font-weight:bold;border:none;border-radius:8px;cursor:pointer;">Tasdiqlash</button>
        </div>
        <div id="kb-scan-status" style="margin-top:12px;padding:10px;border-radius:8px;background:#1e293b;font-size:13px;">Kamerani kitob shtrix-kodiga tuting...</div>
      </div>`;
    document.body.appendChild(modal);
  }

  function playBeep() {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator();
    osc.type = "sine"; osc.frequency.setValueAtTime(1000, ctx.currentTime);
    osc.connect(ctx.destination); osc.start(); osc.stop(ctx.currentTime + 0.12);
  }

  window.openBarcodeModal = async function (opts = {}) {
    ensureModal();
    currentOpts = { mode: opts.mode || "student", studentId: opts.studentId || null };
    document.getElementById("kb-modal-title").innerText =
      currentOpts.mode === "admin" ? "📷 Kutubxonachi Skaneri" : "📷 Kitobni rasmiylashtirish";
    document.getElementById("kb-barcode-modal").style.display = "flex";
    document.getElementById("kb-scan-status").innerText = "📷 Kamera ishga tushmoqda...";

    if (!scanner) {
      scanner = new Html5Qrcode("kb-barcode-reader", {
        formatsToSupport: [
          Html5QrcodeSupportedFormats.EAN_13,
          Html5QrcodeSupportedFormats.EAN_8,
          Html5QrcodeSupportedFormats.CODE_128,
          Html5QrcodeSupportedFormats.QR_CODE
        ]
      });
    }
    try {
      await scanner.start(
        { facingMode: "environment" },
        { fps: 12, qrbox: { width: 280, height: 120 }, aspectRatio: 1.5 },
        (code) => {
          const now = Date.now();
          if (code === lastCode && now - lastTime < 2500) return;
          lastCode = code; lastTime = now;
          playBeep();
          document.getElementById("kb-manual-code").value = code;
          submitBarcodeCheckout(code);
        }
      );
      document.getElementById("kb-scan-status").innerText = "Shtrix-kodni ramkaga tuting...";
    } catch (e) {
      document.getElementById("kb-scan-status").innerText = "❌ Kamera xatosi: " + e;
    }
  };

  window.closeBarcodeModal = async function () {
    if (scanner && scanner.isScanning) {
      await scanner.stop();
    }
    const modal = document.getElementById("kb-barcode-modal");
    if (modal) modal.style.display = "none";
  };

  window.submitBarcodeCheckout = async function (code) {
    const clean = (code || "").trim();
    const box = document.getElementById("kb-scan-status");
    if (!clean) return;
    if (!currentOpts.studentId) {
      box.innerText = "⚠️ Avval talaba akkauntiga kiring (NFC orqali).";
      return;
    }
    box.innerText = "⏳ Rasmiylashtirilmoqda: " + clean + "...";
    try {
      const res = await fetch(`${API_BASE}/api/loans/checkout`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          barcode: clean,
          student_id: Number(currentOpts.studentId),
          mode: currentOpts.mode
        })
      });
      const data = await res.json();
      if (!res.ok) {
        box.innerText = "❌ " + (data.detail || "Xatolik yuz berdi");
        return;
      }
      box.innerText = "✅ " + data.message;
    } catch (e) {
      box.innerText = "❌ Tarmoq xatosi: " + e.message;
    }
  };
})();
