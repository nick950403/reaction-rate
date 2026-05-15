from pathlib import Path


PAGE_TITLE = "反應速率"


HTML = r"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>反應速率：碰撞理論互動實驗室</title>
  <style>
    :root {
      color-scheme: light;
      --ink: #18303d;
      --muted: #58717d;
      --paper: #fbf7ec;
      --panel: #fffdf7;
      --line: #d8cfbd;
      --blue: #1777a6;
      --blue-soft: #d9edf4;
      --green: #238662;
      --green-soft: #dff0e8;
      --amber: #d9861f;
      --red: #c94b4b;
      --violet: #7657a8;
      --shadow: 0 18px 45px rgba(41, 48, 51, .14);
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      color: var(--ink);
      font-family: "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", system-ui, sans-serif;
      background:
        radial-gradient(circle at 12% 16%, rgba(35, 134, 98, .16), transparent 25rem),
        radial-gradient(circle at 86% 8%, rgba(217, 134, 31, .14), transparent 24rem),
        linear-gradient(135deg, #f5efe1 0%, #e7f3f1 46%, #f8f1de 100%);
    }

    button,
    input {
      font: inherit;
    }

    .app {
      width: min(1220px, calc(100% - 32px));
      margin: 0 auto;
      padding: 24px 0 34px;
    }

    .hidden {
      display: none !important;
    }

    .login-screen {
      min-height: 100vh;
      display: grid;
      grid-template-columns: minmax(300px, 1fr) minmax(320px, 450px);
      gap: 28px;
      align-items: center;
      width: min(1120px, calc(100% - 32px));
      margin: 0 auto;
      padding: 34px 0;
    }

    .login-visual {
      min-height: 540px;
      position: relative;
      overflow: hidden;
      border-radius: 8px;
      border: 1px solid rgba(24, 48, 61, .13);
      background:
        linear-gradient(135deg, rgba(23, 119, 166, .16), transparent 42%),
        linear-gradient(45deg, rgba(35, 134, 98, .18), transparent 55%),
        #fffdf7;
      box-shadow: var(--shadow);
    }

    .login-visual svg {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
    }

    .login-copy {
      position: absolute;
      left: 28px;
      right: 28px;
      bottom: 28px;
      padding: 18px;
      border-radius: 8px;
      background: rgba(255, 253, 247, .84);
      border: 1px solid rgba(24, 48, 61, .12);
      backdrop-filter: blur(10px);
    }

    .login-copy h1 {
      font-size: clamp(2rem, 4vw, 4rem);
    }

    .login-copy p {
      margin: 10px 0 0;
      color: var(--muted);
      line-height: 1.65;
    }

    .login-card {
      padding: 24px;
    }

    .login-card h2 {
      margin: 0;
      font-size: 1.35rem;
      letter-spacing: 0;
    }

    .login-card .hint {
      margin-bottom: 18px;
    }

    .field {
      margin-top: 14px;
    }

    .field label {
      display: block;
      margin-bottom: 8px;
    }

    .field input {
      width: 100%;
      min-height: 48px;
      border: 1px solid rgba(24, 48, 61, .18);
      border-radius: 8px;
      padding: 0 13px;
      color: var(--ink);
      background: rgba(255, 255, 255, .82);
      outline: none;
    }

    .field input:focus {
      border-color: var(--blue);
      box-shadow: 0 0 0 4px rgba(23, 119, 166, .12);
    }

    .login-submit {
      width: 100%;
      min-height: 50px;
      margin-top: 18px;
      border: 0;
      border-radius: 8px;
      color: white;
      background: linear-gradient(135deg, var(--green), var(--blue));
      font-weight: 850;
      cursor: pointer;
      box-shadow: 0 14px 28px rgba(35, 134, 98, .2);
    }

    .login-error {
      min-height: 24px;
      margin: 12px 0 0;
      color: var(--red);
      font-weight: 750;
    }

    .login-note {
      margin: 16px 0 0;
      padding: 12px;
      border-radius: 8px;
      color: var(--muted);
      background: rgba(24, 48, 61, .06);
      line-height: 1.55;
      font-size: .9rem;
    }

    .topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 12px 0 20px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .brand-mark {
      width: 48px;
      height: 48px;
      display: grid;
      place-items: center;
      border-radius: 8px;
      color: white;
      background: conic-gradient(from 210deg, var(--green), var(--blue), var(--amber), var(--green));
      box-shadow: var(--shadow);
      flex: 0 0 auto;
    }

    .brand svg {
      width: 31px;
      height: 31px;
    }

    h1 {
      margin: 0;
      font-size: clamp(1.65rem, 2.7vw, 3.2rem);
      letter-spacing: 0;
      line-height: 1.05;
    }

    .subtitle {
      margin: 5px 0 0;
      color: var(--muted);
      font-size: .98rem;
    }

    .toolbar {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }

    .icon-button,
    .text-button {
      border: 1px solid rgba(24, 48, 61, .16);
      background: rgba(255, 253, 247, .88);
      color: var(--ink);
      border-radius: 8px;
      box-shadow: 0 8px 20px rgba(38, 57, 61, .08);
      cursor: pointer;
      min-height: 42px;
      transition: transform .18s ease, box-shadow .18s ease, background .18s ease;
    }

    .icon-button {
      width: 44px;
      padding: 0;
      display: grid;
      place-items: center;
    }

    .text-button {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 0 13px;
      font-weight: 750;
      white-space: nowrap;
    }

    .icon-button:hover,
    .text-button:hover {
      transform: translateY(-1px);
      box-shadow: 0 12px 26px rgba(38, 57, 61, .13);
      background: white;
    }

    .icon-button svg,
    .text-button svg {
      width: 20px;
      height: 20px;
    }

    .hero {
      display: grid;
      grid-template-columns: minmax(270px, 380px) 1fr;
      gap: 18px;
      align-items: stretch;
    }

    .panel {
      background: rgba(255, 253, 247, .9);
      border: 1px solid rgba(75, 94, 95, .16);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }

    .controls {
      padding: 20px;
    }

    .controls h2,
    .learn h2,
    .quiz h2 {
      margin: 0 0 12px;
      font-size: 1.16rem;
      letter-spacing: 0;
    }

    .control {
      padding: 14px 0;
      border-top: 1px solid rgba(24, 48, 61, .1);
    }

    .control:first-of-type {
      border-top: 0;
      padding-top: 4px;
    }

    .control-row {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 10px;
    }

    label {
      font-weight: 750;
    }

    .value {
      color: var(--blue);
      font-variant-numeric: tabular-nums;
      font-weight: 850;
      text-align: right;
      white-space: nowrap;
    }

    input[type="range"] {
      width: 100%;
      accent-color: var(--green);
    }

    .hint {
      margin: 8px 0 0;
      color: var(--muted);
      font-size: .88rem;
      line-height: 1.55;
    }

    .toggle-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }

    .switch {
      position: relative;
      display: inline-block;
      width: 62px;
      height: 34px;
      flex: 0 0 auto;
    }

    .switch input {
      opacity: 0;
      width: 0;
      height: 0;
    }

    .slider {
      position: absolute;
      cursor: pointer;
      inset: 0;
      border-radius: 999px;
      background: #c6d0cb;
      transition: .2s;
    }

    .slider:before {
      content: "";
      position: absolute;
      height: 26px;
      width: 26px;
      left: 4px;
      bottom: 4px;
      border-radius: 50%;
      background: white;
      transition: .2s;
      box-shadow: 0 3px 10px rgba(24, 48, 61, .25);
    }

    .switch input:checked + .slider {
      background: var(--violet);
    }

    .switch input:checked + .slider:before {
      transform: translateX(28px);
    }

    .stage {
      display: grid;
      grid-template-rows: auto 1fr auto;
      min-height: 690px;
      overflow: hidden;
    }

    .stage-head {
      padding: 18px 20px 12px;
      display: flex;
      justify-content: space-between;
      gap: 16px;
      align-items: flex-start;
      border-bottom: 1px solid rgba(24, 48, 61, .1);
    }

    .stage-title {
      margin: 0;
      font-size: 1.28rem;
      letter-spacing: 0;
    }

    .stage-note {
      margin: 6px 0 0;
      color: var(--muted);
      line-height: 1.55;
      max-width: 58rem;
    }

    .speed-badge {
      min-width: 128px;
      padding: 10px 12px;
      border-radius: 8px;
      background: var(--green-soft);
      border: 1px solid rgba(35, 134, 98, .24);
      text-align: center;
      font-weight: 850;
    }

    .speed-badge span {
      display: block;
      color: var(--green);
      font-size: 1.45rem;
      font-variant-numeric: tabular-nums;
    }

    .visual-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.22fr) minmax(260px, .78fr);
      gap: 16px;
      padding: 16px;
      align-items: stretch;
    }

    .canvas-wrap,
    .chart-wrap {
      position: relative;
      min-height: 375px;
      border-radius: 8px;
      overflow: hidden;
      border: 1px solid rgba(24, 48, 61, .12);
      background: linear-gradient(180deg, #eef7f5, #fffaf0);
    }

    canvas {
      display: block;
      width: 100%;
      height: 100%;
    }

    .canvas-label {
      position: absolute;
      left: 14px;
      top: 12px;
      display: flex;
      align-items: center;
      gap: 8px;
      color: var(--ink);
      font-weight: 800;
      background: rgba(255, 253, 247, .76);
      border: 1px solid rgba(24, 48, 61, .12);
      border-radius: 8px;
      padding: 8px 10px;
      backdrop-filter: blur(8px);
    }

    .legend-dot {
      width: 11px;
      height: 11px;
      border-radius: 50%;
      background: var(--red);
      box-shadow: 17px 0 0 var(--blue), 34px 0 0 var(--amber);
      margin-right: 34px;
    }

    .insight {
      padding: 0 16px 16px;
    }

    .formula {
      margin: 0;
      padding: 14px 16px;
      border-radius: 8px;
      background: #18303d;
      color: #fffdf7;
      line-height: 1.6;
      font-size: 1rem;
    }

    .formula strong {
      color: #9ee2c7;
    }

    .stats {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 10px;
      padding: 0 16px 16px;
    }

    .stat {
      border-radius: 8px;
      background: rgba(255, 255, 255, .72);
      border: 1px solid rgba(24, 48, 61, .1);
      padding: 12px;
      min-height: 82px;
    }

    .stat span {
      display: block;
      color: var(--muted);
      font-size: .83rem;
      line-height: 1.3;
    }

    .stat b {
      display: block;
      margin-top: 8px;
      color: var(--ink);
      font-size: 1.26rem;
      font-variant-numeric: tabular-nums;
    }

    .lower {
      display: grid;
      grid-template-columns: 1.05fr .95fr;
      gap: 18px;
      margin-top: 18px;
    }

    .learn,
    .quiz {
      padding: 20px;
    }

    .concepts {
      display: grid;
      gap: 12px;
    }

    .concept {
      display: grid;
      grid-template-columns: 46px 1fr;
      gap: 12px;
      align-items: start;
      padding: 14px;
      border-radius: 8px;
      border: 1px solid rgba(24, 48, 61, .1);
      background: rgba(255, 255, 255, .62);
    }

    .concept-icon {
      width: 46px;
      height: 46px;
      border-radius: 8px;
      display: grid;
      place-items: center;
      background: var(--blue-soft);
      color: var(--blue);
    }

    .concept:nth-child(2) .concept-icon {
      background: var(--green-soft);
      color: var(--green);
    }

    .concept:nth-child(3) .concept-icon {
      background: #f7ead5;
      color: var(--amber);
    }

    .concept svg {
      width: 25px;
      height: 25px;
    }

    .concept h3 {
      margin: 0;
      font-size: 1rem;
      letter-spacing: 0;
    }

    .concept p {
      margin: 5px 0 0;
      color: var(--muted);
      line-height: 1.55;
    }

    .challenge {
      margin-top: 14px;
      border-radius: 8px;
      background: #f3f0e3;
      border: 1px solid rgba(24, 48, 61, .12);
      padding: 14px;
      line-height: 1.6;
    }

    .challenge b {
      color: var(--green);
    }

    .quiz-grid {
      display: grid;
      gap: 10px;
    }

    .choice {
      width: 100%;
      text-align: left;
      border: 1px solid rgba(24, 48, 61, .14);
      border-radius: 8px;
      background: rgba(255, 255, 255, .72);
      padding: 12px 13px;
      cursor: pointer;
      line-height: 1.45;
      transition: border-color .18s ease, transform .18s ease, background .18s ease;
    }

    .choice:hover,
    .choice.selected {
      border-color: var(--blue);
      background: var(--blue-soft);
      transform: translateY(-1px);
    }

    .choice.correct {
      border-color: var(--green);
      background: var(--green-soft);
    }

    .choice.wrong {
      border-color: var(--red);
      background: #f8dfdc;
    }

    .feedback {
      min-height: 54px;
      margin: 14px 0 0;
      padding: 12px 13px;
      border-radius: 8px;
      background: rgba(24, 48, 61, .07);
      color: var(--ink);
      line-height: 1.55;
    }

    .footer-note {
      margin: 16px 0 0;
      color: var(--muted);
      text-align: center;
      font-size: .9rem;
    }

    @media (max-width: 980px) {
      .hero,
      .lower,
      .login-screen,
      .visual-grid {
        grid-template-columns: 1fr;
      }

      .login-visual {
        min-height: 380px;
      }

      .stage {
        min-height: auto;
      }

      .canvas-wrap,
      .chart-wrap {
        height: 390px;
      }
    }

    @media (max-width: 700px) {
      .app {
        width: min(100% - 22px, 1220px);
        padding-top: 12px;
      }

      .topbar,
      .stage-head {
        align-items: stretch;
        flex-direction: column;
      }

      .toolbar {
        justify-content: flex-start;
      }

      .stats {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }

      .canvas-wrap,
      .chart-wrap {
        height: 330px;
      }
    }
  </style>
</head>
<body>
  <section class="login-screen" id="loginScreen">
    <div class="login-visual" aria-hidden="true">
      <svg viewBox="0 0 900 620" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect width="900" height="620" fill="transparent"/>
        <path d="M80 455 C180 330 278 514 384 374 C492 232 590 382 790 188" stroke="#1777a6" stroke-width="6" stroke-linecap="round"/>
        <path d="M80 494 C194 390 274 548 386 435 C514 306 630 466 812 294" stroke="#238662" stroke-width="6" stroke-linecap="round" stroke-dasharray="15 18"/>
        <circle cx="174" cy="198" r="42" fill="#c94b4b"/>
        <circle cx="294" cy="150" r="28" fill="#1777a6"/>
        <circle cx="392" cy="240" r="36" fill="#d9861f"/>
        <circle cx="556" cy="170" r="44" fill="#238662"/>
        <circle cx="706" cy="235" r="30" fill="#7657a8"/>
        <path d="M218 189 L270 159" stroke="#18303d" stroke-width="4" stroke-linecap="round"/>
        <path d="M428 230 L514 185" stroke="#18303d" stroke-width="4" stroke-linecap="round"/>
        <path d="M600 182 L674 222" stroke="#18303d" stroke-width="4" stroke-linecap="round"/>
        <rect x="96" y="82" width="176" height="86" rx="8" fill="#fffdf7" stroke="#d8cfbd"/>
        <path d="M126 130 h116" stroke="#238662" stroke-width="9" stroke-linecap="round"/>
        <path d="M126 106 h72" stroke="#1777a6" stroke-width="9" stroke-linecap="round"/>
      </svg>
      <div class="login-copy">
        <h1>反應速率</h1>
        <p>登入後進入互動實驗室，調整濃度、溫度、接觸面積與催化劑，觀察有效碰撞如何改變反應速率。</p>
      </div>
    </div>

    <form class="panel login-card" id="loginForm">
      <h2>課堂登入</h2>
      <p class="hint">請輸入你的姓名與課堂通行碼，登入後才可使用互動網頁。</p>
      <div class="field">
        <label for="studentName">姓名</label>
        <input id="studentName" name="studentName" autocomplete="name" placeholder="例如：王小明" required>
      </div>
      <div class="field">
        <label for="accessCode">通行碼</label>
        <input id="accessCode" name="accessCode" type="password" autocomplete="current-password" placeholder="請輸入老師提供的通行碼" required>
      </div>
      <button class="login-submit" type="submit">進入互動實驗室</button>
      <p class="login-error" id="loginError" aria-live="polite"></p>
      <p class="login-note">請向老師取得通行碼。這是靜態網頁的課堂門檻，適合教學使用。</p>
    </form>
  </section>

  <main class="app hidden" id="appShell">
    <header class="topbar">
      <div class="brand">
        <div class="brand-mark" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 3v5l-5 9a3 3 0 0 0 2.6 4.5h10.8A3 3 0 0 0 20 17L15 8V3"/>
            <path d="M8 3h8"/>
            <path d="M7 14h10"/>
            <path d="M10 18h4"/>
          </svg>
        </div>
        <div>
          <h1>反應速率</h1>
          <p class="subtitle">用碰撞理論看懂「為什麼有些反應突然變快」</p>
        </div>
      </div>
      <div class="toolbar">
        <button class="text-button" id="presetSlow" title="載入慢速反應情境">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>
          </svg>
          慢速
        </button>
        <button class="text-button" id="presetFast" title="載入快速反應情境">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M13 2 3 14h8l-1 8 10-12h-8l1-8z"/>
          </svg>
          快速
        </button>
        <button class="icon-button" id="resetBtn" title="重設模擬">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 3v6h6"/>
          </svg>
        </button>
        <button class="text-button" id="logoutBtn" title="登出並回到登入頁">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
            <path d="M16 17l5-5-5-5"/>
            <path d="M21 12H9"/>
          </svg>
          登出
        </button>
      </div>
    </header>

    <section class="hero">
      <aside class="panel controls" aria-label="反應條件控制">
        <h2>實驗控制台</h2>

        <div class="control">
          <div class="control-row">
            <label for="concentration">反應物濃度</label>
            <span class="value" id="concentrationValue">1.00 倍</span>
          </div>
          <input id="concentration" type="range" min="0.5" max="3" step="0.05" value="1">
          <p class="hint">濃度越高，同一空間中的粒子越多，碰撞次數通常越高。</p>
        </div>

        <div class="control">
          <div class="control-row">
            <label for="temperature">溫度</label>
            <span class="value" id="temperatureValue">35 °C</span>
          </div>
          <input id="temperature" type="range" min="10" max="90" step="1" value="35">
          <p class="hint">溫度提高時，粒子平均動能上升，超過活化能的比例也會增加。</p>
        </div>

        <div class="control">
          <div class="control-row">
            <label for="surface">接觸面積</label>
            <span class="value" id="surfaceValue">1.00 倍</span>
          </div>
          <input id="surface" type="range" min="0.6" max="3.2" step="0.05" value="1">
          <p class="hint">把塊狀物磨成粉末會讓表面積增加，可反應的接觸點變多。</p>
        </div>

        <div class="control">
          <div class="control-row">
            <label for="activation">活化能門檻</label>
            <span class="value" id="activationValue">58 kJ</span>
          </div>
          <input id="activation" type="range" min="35" max="82" step="1" value="58">
          <p class="hint">活化能像一道門檻：碰撞能量不足，就算撞到了也不會成功反應。</p>
        </div>

        <div class="control">
          <div class="toggle-row">
            <div>
              <label for="catalyst">加入催化劑</label>
              <p class="hint">催化劑提供較低活化能的路徑，本身不被消耗。</p>
            </div>
            <label class="switch">
              <input id="catalyst" type="checkbox">
              <span class="slider"></span>
            </label>
          </div>
        </div>
      </aside>

      <section class="panel stage" aria-label="互動反應速率模擬">
        <div class="stage-head">
          <div>
            <h2 class="stage-title">碰撞理論模擬</h2>
            <p class="stage-note" id="explainLine">調整左側條件，觀察粒子碰撞、能量分布與生成物累積如何一起改變。</p>
          </div>
          <div class="speed-badge">相對速率 <span id="rateBadge">1.00×</span></div>
        </div>

        <div class="visual-grid">
          <div class="canvas-wrap">
            <div class="canvas-label"><span class="legend-dot"></span>粒子碰撞區</div>
            <canvas id="simCanvas" aria-label="粒子碰撞動畫"></canvas>
          </div>
          <div class="chart-wrap">
            <div class="canvas-label">能量分布與活化能</div>
            <canvas id="energyCanvas" aria-label="能量分布圖"></canvas>
          </div>
        </div>

        <div class="insight">
          <p class="formula" id="formulaLine">
            反應速率 ≈ <strong>碰撞次數</strong> × <strong>有效碰撞比例</strong>。只有方向合適且能量超過活化能的碰撞，才會變成生成物。
          </p>
        </div>

        <div class="stats">
          <div class="stat"><span>每秒碰撞估計</span><b id="collisionStat">0</b></div>
          <div class="stat"><span>有效碰撞比例</span><b id="effectiveStat">0%</b></div>
          <div class="stat"><span>生成物累積</span><b id="productStat">0%</b></div>
          <div class="stat"><span>活化能</span><b id="eaStat">58</b></div>
        </div>
      </section>
    </section>

    <section class="lower">
      <section class="panel learn">
        <h2>把困難概念拆開</h2>
        <div class="concepts">
          <article class="concept">
            <div class="concept-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M8 18 2 12l6-6"/><path d="m16 6 6 6-6 6"/><path d="M2 12h20"/>
              </svg>
            </div>
            <div>
              <h3>不是每次碰撞都會反應</h3>
              <p>反應速率快，代表單位時間內「成功變成生成物」的次數多；單純碰到還不夠。</p>
            </div>
          </article>
          <article class="concept">
            <div class="concept-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 2v20"/><path d="m17 5-5-3-5 3"/><path d="m17 19-5 3-5-3"/><path d="M4 12h16"/>
              </svg>
            </div>
            <div>
              <h3>溫度改變的是能量分布</h3>
              <p>升溫不只是讓粒子跑更快，更重要的是讓更多粒子跨過活化能門檻。</p>
            </div>
          </article>
          <article class="concept">
            <div class="concept-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M3 12h18"/><path d="M7 8l-4 4 4 4"/><path d="M17 8l4 4-4 4"/><path d="M12 3v18"/>
              </svg>
            </div>
            <div>
              <h3>催化劑不是增加能量</h3>
              <p>催化劑降低活化能路徑，所以在同樣溫度下，有效碰撞比例會變高。</p>
            </div>
          </article>
        </div>
        <div class="challenge" id="challengeBox">
          <b>學習任務：</b>先只提高溫度，不改變濃度。觀察右側能量分布中越過活化能的面積是否變大。
        </div>
      </section>

      <section class="panel quiz">
        <h2>即時小測驗</h2>
        <p class="hint" id="quizQuestion">如果把大理石粉末化，與鹽酸反應通常變快，最直接原因是什麼？</p>
        <div class="quiz-grid" id="quizChoices">
          <button class="choice" data-correct="false">粉末讓活化能自動變成零</button>
          <button class="choice" data-correct="true">接觸面積增加，碰撞機會變多</button>
          <button class="choice" data-correct="false">生成物會被催化劑消耗</button>
        </div>
        <div class="feedback" id="feedback">選一個答案，看看你的碰撞理論理解是否到位。</div>
      </section>
    </section>

    <p class="footer-note">建議玩法：每次只改一個變因，像真正的控制變因實驗一樣觀察反應速率。</p>
  </main>

  <script>
    const ACCESS_CODE = "rate2026";
    const loginScreen = document.getElementById("loginScreen");
    const appShell = document.getElementById("appShell");
    const loginForm = document.getElementById("loginForm");
    const loginError = document.getElementById("loginError");
    const studentNameInput = document.getElementById("studentName");
    const accessCodeInput = document.getElementById("accessCode");

    const controls = {
      concentration: document.getElementById("concentration"),
      temperature: document.getElementById("temperature"),
      surface: document.getElementById("surface"),
      activation: document.getElementById("activation"),
      catalyst: document.getElementById("catalyst")
    };

    const labels = {
      concentration: document.getElementById("concentrationValue"),
      temperature: document.getElementById("temperatureValue"),
      surface: document.getElementById("surfaceValue"),
      activation: document.getElementById("activationValue"),
      rateBadge: document.getElementById("rateBadge"),
      collisionStat: document.getElementById("collisionStat"),
      effectiveStat: document.getElementById("effectiveStat"),
      productStat: document.getElementById("productStat"),
      eaStat: document.getElementById("eaStat"),
      explainLine: document.getElementById("explainLine"),
      challengeBox: document.getElementById("challengeBox")
    };

    const simCanvas = document.getElementById("simCanvas");
    const energyCanvas = document.getElementById("energyCanvas");
    const simCtx = simCanvas.getContext("2d");
    const energyCtx = energyCanvas.getContext("2d");

    let particles = [];
    let flashes = [];
    let product = 0;
    let lastTime = performance.now();
    let appStarted = false;

    function getState() {
      const concentration = Number(controls.concentration.value);
      const temperature = Number(controls.temperature.value);
      const surface = Number(controls.surface.value);
      const baseActivation = Number(controls.activation.value);
      const catalyst = controls.catalyst.checked;
      const activation = Math.max(18, baseActivation - (catalyst ? 18 : 0));
      const tempFactor = Math.pow((temperature + 273) / 308, 2.35);
      const collisionRate = 24 * concentration * concentration * surface * Math.sqrt(tempFactor);
      const effectiveRatio = Math.max(.02, Math.min(.92, Math.exp(-(activation - 22) / (18 + temperature * .34))));
      const rate = collisionRate * effectiveRatio / 5.3;
      return { concentration, temperature, surface, baseActivation, catalyst, activation, tempFactor, collisionRate, effectiveRatio, rate };
    }

    function resizeCanvas(canvas) {
      const ratio = window.devicePixelRatio || 1;
      const rect = canvas.getBoundingClientRect();
      canvas.width = Math.max(1, Math.floor(rect.width * ratio));
      canvas.height = Math.max(1, Math.floor(rect.height * ratio));
      const ctx = canvas.getContext("2d");
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
      return rect;
    }

    function rebuildParticles() {
      const rect = resizeCanvas(simCanvas);
      resizeCanvas(energyCanvas);
      const state = getState();
      const target = Math.round(24 + state.concentration * 22);
      const colors = ["#c94b4b", "#1777a6"];
      particles = Array.from({ length: target }, (_, index) => {
        const speed = (.35 + Math.random() * .85) * Math.sqrt(state.tempFactor);
        const angle = Math.random() * Math.PI * 2;
        return {
          x: 22 + Math.random() * Math.max(40, rect.width - 44),
          y: 46 + Math.random() * Math.max(40, rect.height - 68),
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed,
          r: 4.2 + Math.random() * 2.5,
          color: colors[index % 2],
          phase: Math.random() * Math.PI * 2
        };
      });
    }

    function updateLabels() {
      const state = getState();
      labels.concentration.textContent = state.concentration.toFixed(2) + " 倍";
      labels.temperature.textContent = state.temperature.toFixed(0) + " °C";
      labels.surface.textContent = state.surface.toFixed(2) + " 倍";
      labels.activation.textContent = state.baseActivation.toFixed(0) + " kJ";
      labels.rateBadge.textContent = state.rate.toFixed(2) + "×";
      labels.collisionStat.textContent = Math.round(state.collisionRate);
      labels.effectiveStat.textContent = Math.round(state.effectiveRatio * 100) + "%";
      labels.productStat.textContent = Math.min(100, Math.round(product)) + "%";
      labels.eaStat.textContent = Math.round(state.activation) + " kJ";

      if (state.catalyst) {
        labels.explainLine.textContent = "催化劑已加入：活化能下降，所以同樣的碰撞更容易成為有效碰撞。";
      } else if (state.temperature > 62) {
        labels.explainLine.textContent = "高溫讓粒子移動更快，也讓更多粒子能量越過活化能門檻。";
      } else if (state.concentration > 2.1) {
        labels.explainLine.textContent = "濃度升高使粒子更擁擠，單位時間內碰撞次數明顯增加。";
      } else if (state.surface > 2.2) {
        labels.explainLine.textContent = "接觸面積增加時，更多反應物暴露出來，因此碰撞機會變多。";
      } else {
        labels.explainLine.textContent = "調整左側條件，觀察粒子碰撞、能量分布與生成物累積如何一起改變。";
      }

      labels.challengeBox.innerHTML = getChallenge(state);
    }

    function getChallenge(state) {
      if (!state.catalyst && state.activation > 66) {
        return "<b>學習任務：</b>打開催化劑，觀察活化能線往左移後，有效碰撞比例是否立即增加。";
      }
      if (state.temperature < 28) {
        return "<b>學習任務：</b>把溫度提高到 60 °C 以上，注意粒子速度與能量分布的尾端如何改變。";
      }
      if (state.surface < 1.2) {
        return "<b>學習任務：</b>把接觸面積調高，想像塊狀固體被磨成粉末後，表面可碰撞位置變多。";
      }
      return "<b>學習任務：</b>現在只改一個變因，再用下方數據判斷是碰撞次數變多，還是有效碰撞比例變高。";
    }

    function drawSimulation(dt) {
      const state = getState();
      const rect = resizeCanvas(simCanvas);
      const w = rect.width;
      const h = rect.height;
      simCtx.clearRect(0, 0, w, h);

      const gradient = simCtx.createLinearGradient(0, 0, w, h);
      gradient.addColorStop(0, "#e5f5f1");
      gradient.addColorStop(.55, "#fff8e7");
      gradient.addColorStop(1, "#e7edf6");
      simCtx.fillStyle = gradient;
      simCtx.fillRect(0, 0, w, h);

      drawSurfaceSites(w, h, state);

      const speedScale = Math.sqrt(state.tempFactor);
      for (const p of particles) {
        p.x += p.vx * speedScale * dt * 58;
        p.y += p.vy * speedScale * dt * 58;
        p.phase += dt * 4;
        if (p.x < p.r || p.x > w - p.r) p.vx *= -1;
        if (p.y < 38 + p.r || p.y > h - p.r) p.vy *= -1;
        p.x = Math.max(p.r, Math.min(w - p.r, p.x));
        p.y = Math.max(38 + p.r, Math.min(h - p.r, p.y));
      }

      const tries = Math.floor(state.collisionRate * dt * .7);
      for (let i = 0; i < tries; i++) {
        if (Math.random() < state.effectiveRatio) {
          const p = particles[Math.floor(Math.random() * particles.length)];
          flashes.push({ x: p.x, y: p.y, age: 0, life: .55, success: true });
          product = Math.min(100, product + .26 + state.rate * .014);
        } else if (Math.random() < .38) {
          const p = particles[Math.floor(Math.random() * particles.length)];
          flashes.push({ x: p.x, y: p.y, age: 0, life: .35, success: false });
        }
      }

      for (const p of particles) {
        simCtx.beginPath();
        simCtx.fillStyle = p.color;
        simCtx.globalAlpha = .9;
        simCtx.arc(p.x, p.y + Math.sin(p.phase) * 1.2, p.r, 0, Math.PI * 2);
        simCtx.fill();
        simCtx.globalAlpha = 1;
        simCtx.strokeStyle = "rgba(24, 48, 61, .18)";
        simCtx.stroke();
      }

      flashes = flashes.filter(flash => {
        flash.age += dt;
        const t = flash.age / flash.life;
        const radius = 8 + t * 28;
        simCtx.beginPath();
        simCtx.strokeStyle = flash.success ? `rgba(217, 134, 31, ${1 - t})` : `rgba(24, 48, 61, ${.22 * (1 - t)})`;
        simCtx.lineWidth = flash.success ? 4 : 2;
        simCtx.arc(flash.x, flash.y, radius, 0, Math.PI * 2);
        simCtx.stroke();
        if (flash.success) {
          simCtx.beginPath();
          simCtx.fillStyle = `rgba(217, 134, 31, ${.75 * (1 - t)})`;
          simCtx.arc(flash.x, flash.y, 5, 0, Math.PI * 2);
          simCtx.fill();
        }
        return flash.age < flash.life;
      });

      drawProductGauge(w, h);
    }

    function drawSurfaceSites(w, h, state) {
      const baseY = h - 36;
      simCtx.save();
      simCtx.strokeStyle = "rgba(35, 134, 98, .28)";
      simCtx.lineWidth = 3;
      simCtx.beginPath();
      simCtx.moveTo(20, baseY);
      const peaks = Math.round(8 + state.surface * 8);
      for (let i = 0; i <= peaks; i++) {
        const x = 20 + (w - 40) * (i / peaks);
        const y = baseY - (i % 2) * (8 + state.surface * 2);
        simCtx.lineTo(x, y);
      }
      simCtx.stroke();
      simCtx.fillStyle = "rgba(35, 134, 98, .1)";
      simCtx.lineTo(w - 20, h);
      simCtx.lineTo(20, h);
      simCtx.closePath();
      simCtx.fill();
      simCtx.restore();
    }

    function drawProductGauge(w, h) {
      const width = Math.min(260, w - 34);
      const x = w - width - 16;
      const y = 16;
      simCtx.fillStyle = "rgba(255, 253, 247, .82)";
      simCtx.strokeStyle = "rgba(24, 48, 61, .14)";
      roundRect(simCtx, x, y, width, 18, 8);
      simCtx.fill();
      simCtx.stroke();
      simCtx.fillStyle = "#d9861f";
      roundRect(simCtx, x, y, width * Math.min(1, product / 100), 18, 8);
      simCtx.fill();
    }

    function drawEnergyChart() {
      const state = getState();
      const rect = resizeCanvas(energyCanvas);
      const w = rect.width;
      const h = rect.height;
      energyCtx.clearRect(0, 0, w, h);

      const gradient = energyCtx.createLinearGradient(0, 0, 0, h);
      gradient.addColorStop(0, "#fffdf7");
      gradient.addColorStop(1, "#e9f3ee");
      energyCtx.fillStyle = gradient;
      energyCtx.fillRect(0, 0, w, h);

      const pad = 36;
      const baseY = h - 48;
      const chartW = w - pad * 2;
      const chartH = h - 94;
      const tempSpread = 20 + state.temperature * .55;
      const peak = 22 + state.temperature * .18;
      const points = [];

      for (let i = 0; i <= 150; i++) {
        const energy = i / 150 * 100;
        const yNorm = Math.pow(energy / peak, 1.4) * Math.exp(-energy / tempSpread);
        points.push({ energy, yNorm });
      }
      const maxY = Math.max(...points.map(p => p.yNorm));
      const eaX = pad + chartW * (state.activation / 100);

      energyCtx.strokeStyle = "rgba(24, 48, 61, .45)";
      energyCtx.lineWidth = 1;
      energyCtx.beginPath();
      energyCtx.moveTo(pad, 30);
      energyCtx.lineTo(pad, baseY);
      energyCtx.lineTo(w - pad, baseY);
      energyCtx.stroke();

      energyCtx.beginPath();
      points.forEach((p, index) => {
        const x = pad + chartW * (p.energy / 100);
        const y = baseY - (p.yNorm / maxY) * chartH;
        if (index === 0) energyCtx.moveTo(x, y);
        else energyCtx.lineTo(x, y);
      });
      energyCtx.strokeStyle = "#1777a6";
      energyCtx.lineWidth = 3;
      energyCtx.stroke();

      energyCtx.beginPath();
      let started = false;
      points.forEach(p => {
        if (p.energy < state.activation) return;
        const x = pad + chartW * (p.energy / 100);
        const y = baseY - (p.yNorm / maxY) * chartH;
        if (!started) {
          energyCtx.moveTo(x, baseY);
          energyCtx.lineTo(x, y);
          started = true;
        } else {
          energyCtx.lineTo(x, y);
        }
      });
      energyCtx.lineTo(w - pad, baseY);
      energyCtx.closePath();
      energyCtx.fillStyle = state.catalyst ? "rgba(118, 87, 168, .24)" : "rgba(217, 134, 31, .25)";
      energyCtx.fill();

      energyCtx.strokeStyle = state.catalyst ? "#7657a8" : "#d9861f";
      energyCtx.lineWidth = 3;
      energyCtx.setLineDash([8, 6]);
      energyCtx.beginPath();
      energyCtx.moveTo(eaX, 36);
      energyCtx.lineTo(eaX, baseY);
      energyCtx.stroke();
      energyCtx.setLineDash([]);

      energyCtx.fillStyle = "#18303d";
      energyCtx.font = "700 14px PingFang TC, sans-serif";
      energyCtx.fillText("粒子數量", 14, 26);
      energyCtx.fillText("能量", w - 64, baseY + 28);
      energyCtx.fillText("Ea", Math.min(w - 70, eaX + 8), 54);
      energyCtx.fillStyle = state.catalyst ? "#7657a8" : "#9b5f14";
      energyCtx.font = "800 16px PingFang TC, sans-serif";
      energyCtx.fillText("有效碰撞區", Math.max(pad, eaX - 4), baseY - 18);
    }

    function roundRect(ctx, x, y, width, height, radius) {
      const r = Math.min(radius, width / 2, height / 2);
      ctx.beginPath();
      ctx.moveTo(x + r, y);
      ctx.arcTo(x + width, y, x + width, y + height, r);
      ctx.arcTo(x + width, y + height, x, y + height, r);
      ctx.arcTo(x, y + height, x, y, r);
      ctx.arcTo(x, y, x + width, y, r);
      ctx.closePath();
    }

    function tick(now) {
      const dt = Math.min(.04, (now - lastTime) / 1000);
      lastTime = now;
      product = Math.max(0, product - dt * .95);
      drawSimulation(dt);
      drawEnergyChart();
      updateLabels();
      requestAnimationFrame(tick);
    }

    function setPreset(kind) {
      if (kind === "slow") {
        controls.concentration.value = .75;
        controls.temperature.value = 22;
        controls.surface.value = .75;
        controls.activation.value = 72;
        controls.catalyst.checked = false;
      } else {
        controls.concentration.value = 2.35;
        controls.temperature.value = 68;
        controls.surface.value = 2.55;
        controls.activation.value = 55;
        controls.catalyst.checked = true;
      }
      product = 0;
      rebuildParticles();
      updateLabels();
    }

    for (const [name, input] of Object.entries(controls)) {
      input.addEventListener("input", () => {
        if (name === "concentration" || name === "temperature") rebuildParticles();
        if (name === "catalyst") product = Math.max(0, product - 8);
        updateLabels();
      });
    }

    document.getElementById("presetSlow").addEventListener("click", () => setPreset("slow"));
    document.getElementById("presetFast").addEventListener("click", () => setPreset("fast"));
    document.getElementById("resetBtn").addEventListener("click", () => {
      controls.concentration.value = 1;
      controls.temperature.value = 35;
      controls.surface.value = 1;
      controls.activation.value = 58;
      controls.catalyst.checked = false;
      product = 0;
      rebuildParticles();
      updateLabels();
    });

    document.getElementById("logoutBtn").addEventListener("click", () => {
      sessionStorage.removeItem("reactionRateLogin");
      appShell.classList.add("hidden");
      loginScreen.classList.remove("hidden");
      accessCodeInput.value = "";
      loginError.textContent = "";
      studentNameInput.focus();
    });

    loginForm.addEventListener("submit", event => {
      event.preventDefault();
      const studentName = studentNameInput.value.trim();
      const accessCode = accessCodeInput.value.trim();
      if (!studentName) {
        loginError.textContent = "請先輸入姓名。";
        studentNameInput.focus();
        return;
      }
      if (accessCode !== ACCESS_CODE) {
        loginError.textContent = "通行碼不正確，請再確認一次。";
        accessCodeInput.select();
        return;
      }
      sessionStorage.setItem("reactionRateLogin", JSON.stringify({ studentName, loggedInAt: Date.now() }));
      showApp();
    });

    const feedback = document.getElementById("feedback");
    document.querySelectorAll(".choice").forEach(choice => {
      choice.addEventListener("click", () => {
        document.querySelectorAll(".choice").forEach(button => button.classList.remove("selected", "correct", "wrong"));
        choice.classList.add("selected");
        const correct = choice.dataset.correct === "true";
        choice.classList.add(correct ? "correct" : "wrong");
        feedback.textContent = correct
          ? "答對了。粉末化主要增加接觸面積，讓反應物之間更常碰撞，因此反應速率變快。"
          : "再想想：粉末化不等於把活化能變成零，也不是催化劑。它最直接影響的是接觸面積與碰撞機會。";
      });
    });

    window.addEventListener("resize", () => {
      rebuildParticles();
      drawEnergyChart();
    });

    function showApp() {
      loginScreen.classList.add("hidden");
      appShell.classList.remove("hidden");
      if (!appStarted) {
        appStarted = true;
        lastTime = performance.now();
        rebuildParticles();
        updateLabels();
        requestAnimationFrame(tick);
      } else {
        rebuildParticles();
        updateLabels();
      }
    }

    function restoreLogin() {
      const saved = sessionStorage.getItem("reactionRateLogin");
      if (saved) {
        showApp();
      } else {
        loginScreen.classList.remove("hidden");
        appShell.classList.add("hidden");
        studentNameInput.focus();
      }
    }

    restoreLogin();
  </script>
</body>
</html>
"""


def main() -> None:
    output_path = Path(__file__).with_name("index.html")
    output_path.write_text(HTML, encoding="utf-8")
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
