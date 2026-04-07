from flask import Flask, request, jsonify, render_template_string
import re

app = Flask(__name__)

HTML_PAGE = open("templates/index.html").read() if False else """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PHISCHAIN AI</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;600;700&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --bg: #060910;
    --surface: #0d1117;
    --surface2: #161b22;
    --border: rgba(255,255,255,0.07);
    --accent: #00d4ff;
    --accent2: #7c3aed;
    --danger: #ff4757;
    --safe: #00e676;
    --text: #e6edf3;
    --muted: #7d8590;
  }

  body {
    font-family: 'Space Grotesk', sans-serif;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }

  .bg-grid {
    position: fixed;
    inset: 0;
    background-image:
      linear-gradient(rgba(0,212,255,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0,212,255,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
  }

  .bg-glow {
    position: fixed;
    width: 600px; height: 600px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(0,212,255,0.05) 0%, transparent 70%);
    top: -200px; left: -200px;
    pointer-events: none;
    z-index: 0;
    animation: drift 12s ease-in-out infinite alternate;
  }

  @keyframes drift {
    to { transform: translate(200px, 300px); }
  }

  .card {
    position: relative;
    z-index: 1;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 48px 40px;
    width: 460px;
    animation: fadeUp 0.8s cubic-bezier(0.16,1,0.3,1) both;
    overflow: hidden;
  }

  .card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--accent), transparent);
    opacity: 0.5;
  }

  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(32px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  .logo-ring {
    width: 64px; height: 64px;
    border-radius: 50%;
    border: 2px solid rgba(0,212,255,0.3);
    display: flex; align-items: center; justify-content: center;
    margin: 0 auto 24px;
    position: relative;
    animation: spin-border 6s linear infinite;
  }

  .logo-ring::after {
    content: '';
    position: absolute;
    inset: -4px;
    border-radius: 50%;
    border: 1px solid rgba(124,58,237,0.3);
    animation: spin-border 4s linear infinite reverse;
  }

  @keyframes spin-border {
    to { transform: rotate(360deg); }
  }

  .logo-icon { font-size: 28px; }

  h1 {
    font-size: 22px;
    font-weight: 700;
    text-align: center;
    letter-spacing: 0.08em;
    background: linear-gradient(135deg, #fff 30%, var(--accent));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 6px;
  }

  .tagline {
    text-align: center;
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 32px;
    font-weight: 400;
    font-family: 'JetBrains Mono', monospace;
  }

  .input-wrap {
    position: relative;
    margin-bottom: 14px;
  }

  .input-icon {
    position: absolute;
    left: 14px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 16px;
    pointer-events: none;
  }

  input[type=text] {
    width: 100%;
    padding: 14px 14px 14px 44px;
    border-radius: 12px;
    border: 1px solid var(--border);
    background: var(--surface2);
    color: var(--text);
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    outline: none;
    transition: border-color 0.3s, box-shadow 0.3s;
  }

  input[type=text]:focus {
    border-color: rgba(0,212,255,0.4);
    box-shadow: 0 0 0 3px rgba(0,212,255,0.08);
  }

  input[type=text]::placeholder { color: var(--muted); }

  button {
    width: 100%;
    padding: 14px;
    border-radius: 12px;
    border: none;
    background: linear-gradient(135deg, var(--accent2), var(--accent));
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 0.04em;
    cursor: pointer;
    transition: transform 0.2s, opacity 0.2s;
    position: relative;
    overflow: hidden;
  }

  button:hover { transform: translateY(-2px); opacity: 0.9; }
  button:active { transform: scale(0.98); }

  button::after {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, transparent 40%, rgba(255,255,255,0.1));
  }

  .loader {
    display: none;
    justify-content: center;
    gap: 6px;
    margin-top: 24px;
  }

  .loader.active { display: flex; }

  .dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--accent);
    animation: pulse 1.2s ease-in-out infinite;
  }

  .dot:nth-child(2) { animation-delay: 0.2s; background: var(--accent2); }
  .dot:nth-child(3) { animation-delay: 0.4s; }

  @keyframes pulse {
    0%, 100% { transform: scale(0.6); opacity: 0.4; }
    50%       { transform: scale(1);   opacity: 1; }
  }

  .result-box {
    margin-top: 24px;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid var(--border);
    background: var(--surface2);
    display: none;
    animation: fadeIn 0.5s ease;
  }

  .result-box.visible { display: block; }

  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  .result-status {
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .result-status.safe  { color: var(--safe); }
  .result-status.phish { color: var(--danger); }

  .result-detail {
    font-size: 12px;
    font-family: 'JetBrains Mono', monospace;
    color: var(--muted);
    word-break: break-all;
  }

  .badge {
    font-size: 10px;
    letter-spacing: 0.08em;
    padding: 3px 8px;
    border-radius: 100px;
    font-weight: 600;
    text-transform: uppercase;
  }

  .badge.safe  { background: rgba(0,230,118,0.12); color: var(--safe); }
  .badge.phish { background: rgba(255,71,87,0.12);  color: var(--danger); }

  .stats-row {
    display: flex;
    gap: 8px;
    margin-top: 14px;
  }

  .stat {
    flex: 1;
    padding: 10px 12px;
    border-radius: 10px;
    background: var(--surface);
    border: 1px solid var(--border);
  }

  .stat-label { font-size: 10px; color: var(--muted); margin-bottom: 2px; text-transform: uppercase; letter-spacing: 0.06em; }
  .stat-val   { font-size: 14px; font-weight: 600; font-family: 'JetBrains Mono', monospace; }

  .footer { text-align: center; margin-top: 28px; font-size: 11px; color: rgba(125,133,144,0.5); }
</style>
</head>
<body>
<div class="bg-grid"></div>
<div class="bg-glow"></div>

<div class="card">
  <div class="logo-ring"><span class="logo-icon">🔐</span></div>
  <h1>PHISCHAIN AI</h1>
  <p class="tagline">// threat intelligence engine v2.0</p>

  <div class="input-wrap">
    <span class="input-icon">🔗</span>
    <input type="text" id="urlInput" placeholder="https://suspicious-link.com/..." />
  </div>

  <button onclick="checkURL()">Scan URL &rarr;</button>

  <div class="loader" id="loader">
    <div class="dot"></div>
    <div class="dot"></div>
    <div class="dot"></div>
  </div>

  <div class="result-box" id="resultBox">
    <div class="result-status" id="resultStatus"></div>
    <div class="result-detail" id="resultDetail"></div>
    <div class="stats-row" id="statsRow"></div>
  </div>

  <p class="footer">PHISCHAIN &bull; Powered URL analysis</p>
</div>

<script>
async function checkURL() {
  const input = document.getElementById("urlInput");
  const loader = document.getElementById("loader");
  const box    = document.getElementById("resultBox");
  const status = document.getElementById("resultStatus");
  const detail = document.getElementById("resultDetail");
  const stats  = document.getElementById("statsRow");
  const url    = input.value.trim();

  if (!url) {
    input.style.borderColor = "rgba(255,71,87,0.5)";
    setTimeout(() => input.style.borderColor = "", 1200);
    return;
  }

  box.classList.remove("visible");
  loader.classList.add("active");

  try {
    const res  = await fetch("/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url })
    });
    const data = await res.json();

    loader.classList.remove("active");

    const isPhish = data.result.includes("Phishing");
    const cls     = isPhish ? "phish" : "safe";
    const icon    = isPhish ? "⛔" : "✅";
    const label   = isPhish ? "Phishing Detected" : "URL Appears Safe";

    status.className = "result-status " + cls;
    status.innerHTML = `${icon} <span>${label}</span> <span class="badge ${cls}">${isPhish ? "THREAT" : "SAFE"}</span>`;
    detail.textContent = url;
    stats.innerHTML = `
      <div class="stat"><div class="stat-label">Risk Score</div><div class="stat-val" style="color:${isPhish ? "var(--danger)" : "var(--safe)"}">${isPhish ? "HIGH" : "LOW"}</div></div>
      <div class="stat"><div class="stat-label">Engine</div><div class="stat-val">v2.0</div></div>
      <div class="stat"><div class="stat-label">Status</div><div class="stat-val">${isPhish ? "BLOCKED" : "CLEAR"}</div></div>
    `;

    box.classList.add("visible");
  } catch (err) {
    loader.classList.remove("active");
    status.className = "result-status phish";
    status.textContent = "⚠ Connection error";
    box.classList.add("visible");
  }
}

document.getElementById("urlInput").addEventListener("keydown", e => {
  if (e.key === "Enter") checkURL();
});
</script>
</body>
</html>"""


# ─── Phishing detection logic ───────────────────────────────────────────────

PHISHING_KEYWORDS = [
    "login", "verify", "bank", "update", "secure", "account",
    "password", "signin", "confirm", "paypal", "ebay", "apple",
    "amazon", "support", "suspended", "unusual", "activity"
]

SUSPICIOUS_TLDS = [".tk", ".ml", ".ga", ".cf", ".gq", ".xyz", ".top"]


def check_phishing(url: str) -> str:
    url_lower = url.lower()

    # Check for IP address URLs (common phishing pattern)
    if re.search(r"https?://\d{1,3}(\.\d{1,3}){3}", url_lower):
        return "⚠️ Phishing Website"

    # Check for multiple subdomains (e.g. paypal.com.evil.com)
    try:
        domain = re.search(r"https?://([^/]+)", url_lower).group(1)
        parts = domain.split(".")
        if len(parts) > 4:
            return "⚠️ Phishing Website"
    except AttributeError:
        return "⚠️ Phishing Website"

    # Check suspicious TLDs
    for tld in SUSPICIOUS_TLDS:
        if url_lower.endswith(tld) or (tld + "/") in url_lower:
            return "⚠️ Phishing Website"

    # Check phishing keywords in URL
    for kw in PHISHING_KEYWORDS:
        if kw in url_lower:
            return "⚠️ Phishing Website"

    return "✅ Safe Website"


# ─── Routes ─────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)


@app.route("/check", methods=["POST"])
def check():
    data = request.get_json(silent=True)
    if not data or "url" not in data:
        return jsonify({"error": "Missing 'url' field"}), 400
    url = str(data["url"]).strip()
    if not url:
        return jsonify({"error": "URL cannot be empty"}), 400
    return jsonify({"result": check_phishing(url)})


# ─── Entry point ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)