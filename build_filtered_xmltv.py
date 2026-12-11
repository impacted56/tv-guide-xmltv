<!DOCTYPE html>
<html lang="fr" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Guide TV — Programme & Direct</title>
  <link rel="manifest" href="./manifest.webmanifest" />
  <meta name="theme-color" content="#090b10" />
  <link rel="apple-touch-icon" href="./icon-192.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #090b10;
      --bg-glow: radial-gradient(circle at 50% -10%, rgba(59, 130, 246, 0.16), transparent 55%);
      --surface: #121620;
      --surface-hover: #181e2c;
      --surface-elevated: #1c2333;
      --border: rgba(255, 255, 255, 0.09);
      --border-strong: rgba(255, 255, 255, 0.18);
      --text-primary: #f8fafc;
      --text-secondary: #94a3b8;
      --text-muted: #64748b;
      --accent: #3b82f6;
      --accent-hover: #2563eb;
      --accent-soft: rgba(59, 130, 246, 0.16);
      --live: #10b981;
      --live-soft: rgba(16, 185, 129, 0.16);
      --fav: #fbbf24;
      --fav-soft: rgba(251, 191, 36, 0.16);
      --progress-bg: rgba(255, 255, 255, 0.1);
      --shadow-card: 0 4px 20px rgba(0, 0, 0, 0.35);
      --shadow-glow: 0 0 0 1px rgba(59, 130, 246, 0.45), 0 8px 28px rgba(37, 99, 235, 0.22);
    }

    html[data-theme="light"] {
      --bg: #eef2f7;
      --bg-glow: radial-gradient(circle at 50% -10%, rgba(37, 99, 235, 0.09), transparent 55%);
      --surface: #ffffff;
      --surface-hover: #f8fafc;
      --surface-elevated: #f1f5f9;
      --border: rgba(15, 23, 42, 0.14);
      --border-strong: rgba(15, 23, 42, 0.24);
      --text-primary: #0b1120;
      --text-secondary: #334155;
      --text-muted: #475569;
      --accent: #1d4ed8;
      --accent-hover: #1e40af;
      --accent-soft: rgba(29, 78, 216, 0.1);
      --live: #047857;
      --live-soft: rgba(4, 120, 87, 0.12);
      --fav: #b45309;
      --fav-soft: rgba(180, 83, 9, 0.12);
      --progress-bg: rgba(15, 23, 42, 0.12);
      --shadow-card: 0 2px 10px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04);
      --shadow-glow: 0 0 0 1.5px rgba(29, 78, 216, 0.4), 0 10px 25px rgba(29, 78, 216, 0.14);
    }

    *, *::before, *::after {
      box-sizing: border-box;
      -webkit-font-smoothing: antialiased;
    }

    body {
      margin: 0;
      font-family: "Inter", system-ui, -apple-system, sans-serif;
      background-color: var(--bg);
      background-image: var(--bg-glow);
      background-attachment: fixed;
      color: var(--text-primary);
      padding: 20px 16px 96px;
      line-height: 1.45;
      transition: background-color 0.25s ease, color 0.25s ease;
    }

    h1, h2, h3, .brand-font {
      font-family: "Plus Jakarta Sans", system-ui, sans-serif;
    }

    .app {
      max-width: 960px;
      margin: 0 auto;
    }

    .header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 18px;
      gap: 12px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-mark {
      width: 36px;
      height: 36px;
      border-radius: 10px;
      background: linear-gradient(135deg, #3b82f6, #1d4ed8);
      display: grid;
      place-items: center;
      color: #ffffff;
      font-weight: 800;
      font-size: 0.95rem;
      box-shadow: 0 4px 14px rgba(59, 130, 246, 0.35);
    }

    .brand-title {
      font-size: 1.25rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      margin: 0;
    }

    .brand-sub {
      font-size: 0.8rem;
      color: var(--text-secondary);
      font-weight: 500;
    }

    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: var(--surface);
      color: var(--text-primary);
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      border-radius: 14px;
      padding: 11px 15px;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.88rem;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.18s ease;
    }

    .btn:hover {
      background: var(--surface-hover);
      border-color: var(--accent);
      transform: translateY(-1px);
    }

    .btn-primary {
      background: var(--accent);
      color: #ffffff;
      border-color: transparent;
    }

    .btn-primary:hover {
      background: var(--accent-hover);
      color: #ffffff;
    }

    .settings-panel {
      display: none;
      flex-direction: column;
      gap: 16px;
      background: var(--surface);
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      border-radius: 18px;
      padding: 18px 20px;
      margin-bottom: 20px;
    }

    .settings-panel.open {
      display: flex;
      animation: fadeIn 0.2s ease;
    }

    .settings-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }

    .xmltv-status-bar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      font-size: 0.8rem;
      color: var(--text-secondary);
      padding-top: 12px;
      border-top: 1px solid var(--border);
    }

    .hubs {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
      margin-bottom: 22px;
    }

    @media (max-width: 560px) {
      .hubs {
        grid-template-columns: 1fr;
      }
    }

    .hub-card {
      position: relative;
      height: 114px;
      border-radius: 18px;
      overflow: hidden;
      cursor: pointer;
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      background-color: #111827;
      display: flex;
      align-items: flex-end;
      transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
    }

    .hub-bg {
      position: absolute;
      inset: 0;
      background-size: cover;
      background-position: center;
      transition: transform 0.4s ease;
    }

    .hub-card.f1 .hub-bg {
      background-image: linear-gradient(135deg, rgba(220, 38, 38, 0.45), rgba(15, 23, 42, 0.78)), url("./f1_background.png");
    }

    .hub-card.ufc .hub-bg {
      background-image: linear-gradient(135deg, rgba(217, 119, 6, 0.45), rgba(15, 23, 42, 0.78)), url("./ufc_background.png");
    }

    .hub-card:hover .hub-bg {
      transform: scale(1.05);
    }

    .hub-card:hover {
      transform: translateY(-2px);
      border-color: var(--accent);
    }

    .hub-card.active {
      border-color: var(--accent);
      box-shadow: var(--shadow-glow);
    }

    .hub-overlay {
      position: relative;
      z-index: 1;
      width: 100%;
      padding: 13px 16px;
      background: linear-gradient(to top, rgba(6, 8, 13, 0.94) 18%, rgba(6, 8, 13, 0.18));
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 10px;
    }

    .hub-kicker {
      display: block;
      font-size: 0.65rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #bfdbfe;
      margin-bottom: 3px;
      white-space: nowrap;
    }

    .hub-name {
      font-family: "Plus Jakarta Sans", sans-serif;
      color: #ffffff;
      font-weight: 800;
      font-size: 1.25rem;
      letter-spacing: -0.02em;
      line-height: 1.1;
      white-space: nowrap;
    }

    .hub-pill {
      color: #ffffff;
      font-size: 0.75rem;
      font-weight: 700;
      background: rgba(255, 255, 255, 0.16);
      backdrop-filter: blur(8px);
      border: 1px solid rgba(255, 255, 255, 0.25);
      padding: 5px 11px;
      border-radius: 999px;
      flex-shrink: 0;
    }

    .hub-card.active .hub-pill {
      background: #3b82f6;
      border-color: #3b82f6;
    }

    .events-panel {
      display: none;
      margin-bottom: 20px;
      background: var(--surface);
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      border-radius: 18px;
      padding: 18px 20px;
    }

    .events-panel.open {
      display: block;
      animation: fadeIn 0.2s ease;
    }

    .events-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 14px;
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border);
    }

    .events-title {
      margin: 0;
      font-size: 1.05rem;
      font-weight: 800;
    }

    .events-subtitle {
      font-size: 0.78rem;
      color: var(--text-secondary);
      margin-top: 2px;
    }

    .event-group-label {
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.75rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-secondary);
      margin: 14px 0 8px;
    }

    .event-group-label:first-child {
      margin-top: 0;
    }

    .event-card {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding: 11px 14px;
      border-radius: 12px;
      background: var(--surface-elevated);
      margin-bottom: 8px;
      border: 1px solid var(--border);
    }

    .event-card:last-child {
      margin-bottom: 0;
    }

    .event-when {
      font-size: 0.8rem;
      font-weight: 700;
      color: var(--accent);
      margin-bottom: 2px;
    }

    .event-name {
      font-family: "Plus Jakarta Sans", sans-serif;
      font-weight: 700;
      font-size: 0.94rem;
    }

    .event-detail {
      font-size: 0.78rem;
      color: var(--text-secondary);
      margin-top: 2px;
    }

    .filter-bar {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 8px;
      margin-bottom: 14px;
      align-items: center;
      scrollbar-width: none;
    }

    .filter-bar::-webkit-scrollbar {
      display: none;
    }

    .fav-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 38px;
      height: 38px;
      border-radius: 12px;
      background: var(--surface);
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      color: var(--fav);
      font-size: 1.05rem;
      cursor: pointer;
      flex-shrink: 0;
      transition: all 0.18s ease;
    }

    .fav-btn.active {
      background: var(--fav-soft);
      border-color: var(--fav);
    }

    .cat-pill {
      background: var(--surface);
      color: var(--text-secondary);
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      border-radius: 12px;
      padding: 8px 16px;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.86rem;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.18s ease;
    }

    .cat-pill:hover {
      color: var(--text-primary);
      background: var(--surface-hover);
    }

    .cat-pill.active {
      background: var(--accent);
      color: #ffffff;
      border-color: transparent;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }

    .channel-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .channel-card {
      display: flex;
      align-items: center;
      gap: 14px;
      background: var(--surface);
      border: 1px solid var(--border);
      box-shadow: var(--shadow-card);
      border-radius: 16px;
      padding: 13px 16px;
      cursor: pointer;
      transition: transform 0.16s ease, background-color 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
    }

    .channel-card:hover {
      background: var(--surface-hover);
      border-color: var(--border-strong);
      transform: translateY(-1px);
    }

    .channel-card.selected {
      border-color: var(--accent);
      box-shadow: var(--shadow-glow);
      background: var(--surface-hover);
    }

    .star-toggle {
      background: transparent;
      border: none;
      padding: 4px;
      font-size: 1.15rem;
      line-height: 1;
      cursor: pointer;
      color: var(--text-muted);
      flex-shrink: 0;
    }

    .star-toggle.is-fav {
      color: var(--fav);
    }

    .channel-identity {
      display: flex;
      align-items: center;
      gap: 12px;
      width: 225px;
      flex-shrink: 0;
    }

    @media (max-width: 640px) {
      .channel-identity {
        width: 156px;
      }
    }

    .ch-logo {
      width: 40px;
      height: 40px;
      border-radius: 11px;
      display: grid;
      place-items: center;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-weight: 800;
      font-size: 0.78rem;
      letter-spacing: -0.02em;
      color: #ffffff;
      flex-shrink: 0;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.25);
    }

    .ch-meta {
      min-width: 0;
    }

    .ch-name {
      font-family: "Plus Jakarta Sans", sans-serif;
      font-weight: 700;
      font-size: 0.95rem;
      color: var(--text-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .ch-cat-label {
      font-size: 0.76rem;
      color: var(--text-secondary);
      font-weight: 600;
    }

    .program-now {
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .program-top-line {
      display: flex;
      align-items: center;
      gap: 8px;
      min-width: 0;
    }

    .live-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: var(--live-soft);
      color: var(--live);
      font-size: 0.68rem;
      font-weight: 800;
      letter-spacing: 0.04em;
      padding: 2px 7px;
      border-radius: 6px;
      flex-shrink: 0;
      text-transform: uppercase;
    }

    .live-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--live);
      animation: pulse 1.8s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.45; transform: scale(0.8); }
    }

    .prog-hour {
      font-size: 0.86rem;
      font-weight: 700;
      color: var(--text-secondary);
      font-variant-numeric: tabular-nums;
      flex-shrink: 0;
    }

    .prog-title {
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.96rem;
      font-weight: 700;
      color: var(--text-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .program-bottom-line {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .progress-track {
      flex: 1;
      max-width: 220px;
      height: 4px;
      border-radius: 999px;
      background: var(--progress-bg);
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      border-radius: 999px;
      background: linear-gradient(90deg, var(--accent), #60a5fa);
    }

    .next-hint {
      font-size: 0.78rem;
      color: var(--text-secondary);
      font-weight: 500;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .chevron {
      color: var(--text-secondary);
      font-size: 0.95rem;
      flex-shrink: 0;
    }

    .day-panel {
      display: none;
      margin-top: 18px;
      background: var(--surface);
      border: 1px solid var(--border-strong);
      box-shadow: var(--shadow-card);
      border-radius: 20px;
      padding: 20px;
    }

    .day-panel.open {
      display: block;
      animation: fadeIn 0.2s ease;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .day-header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }

    .day-title-group {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .day-title {
      margin: 0;
      font-size: 1.15rem;
      font-weight: 800;
      letter-spacing: -0.01em;
    }

    .day-actions {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .slot-list {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .slot-row {
      display: flex;
      align-items: center;
      gap: 14px;
      padding: 12px 14px;
      border-radius: 12px;
      border: 1px solid transparent;
      transition: background-color 0.15s ease;
    }

    .slot-row:hover {
      background: var(--surface-hover);
    }

    .slot-row.is-now {
      background: var(--accent-soft);
      border-color: rgba(37, 99, 235, 0.35);
    }

    .slot-row.is-past {
      opacity: 0.52;
    }

    .slot-time {
      width: 58px;
      font-weight: 700;
      font-size: 0.92rem;
      color: var(--text-primary);
      font-variant-numeric: tabular-nums;
      flex-shrink: 0;
    }

    .slot-body {
      flex: 1;
      min-width: 0;
    }

    .slot-title {
      font-family: "Plus Jakarta Sans", sans-serif;
      font-weight: 700;
      font-size: 0.95rem;
      color: var(--text-primary);
      margin-bottom: 2px;
    }

    .slot-sub {
      font-size: 0.78rem;
      color: var(--text-secondary);
    }

    .empty-state {
      text-align: center;
      color: var(--text-secondary);
      padding: 36px 20px;
      background: var(--surface);
      border-radius: 16px;
      border: 1px dashed var(--border-strong);
      font-weight: 500;
    }

    .bottom-day-bar {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      z-index: 40;
      background: var(--surface);
      border-top: 1px solid var(--border-strong);
      box-shadow: 0 -6px 24px rgba(0, 0, 0, 0.28);
      backdrop-filter: blur(12px);
      padding: 8px 10px calc(8px + env(safe-area-inset-bottom, 0px));
    }

    .bottom-day-inner {
      max-width: 960px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 6px;
    }

    .day-tab {
      background: var(--surface-elevated);
      color: var(--text-secondary);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 8px 4px;
      font-family: "Plus Jakarta Sans", sans-serif;
      font-size: 0.74rem;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 2px;
      line-height: 1.15;
      transition: all 0.16s ease;
      min-width: 0;
    }

    .day-tab:hover {
      color: var(--text-primary);
      border-color: var(--border-strong);
    }

    .day-tab.active {
      background: var(--accent);
      color: #ffffff;
      border-color: transparent;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
    }

    .day-tab-sub {
      font-size: 0.66rem;
      opacity: 0.85;
      font-weight: 600;
    }
  </style>
</head>
<body>
  <div class="app">
    <header class="header">
      <div class="brand">
        <div class="brand-mark">TV</div>
        <div>
          <h1 class="brand-title">Guide TV</h1>
          <div class="brand-sub" id="liveClock">Programmes en direct & soirée</div>
        </div>
      </div>
      <button class="btn" type="button" onclick="toggleSettings()">
        <span>⚙️</span>
        <span>Paramètres</span>
      </button>
    </header>

    <div class="settings-panel" id="settingsPanel">
      <div class="settings-row">
        <div>
          <div class="brand-font" style="font-weight: 700; font-size: 0.98rem;">Thème de l'interface</div>
          <div style="font-size: 0.82rem; color: var(--text-secondary);">Basculer entre le mode sombre cinéma et le mode clair</div>
        </div>
        <button class="btn btn-primary" id="themeBtn" type="button" onclick="toggleTheme()">
          ☀️ Passer en mode clair
        </button>
      </div>
      <div class="xmltv-status-bar">
        <span id="xmltvStatus">Source : ./filtered_tv_guide.xml.gz</span>
        <button class="btn" type="button" style="padding: 6px 12px; font-size: 0.78rem;" onclick="syncXmltvFeed(true)">
          ↻ Actualiser les programmes
        </button>
      </div>
    </div>

    <section class="hubs">
      <div class="hub-card f1" id="hub-f1" onclick="toggleHubEvents('F1')">
        <div class="hub-bg"></div>
        <div class="hub-overlay">
          <div>
            <span class="hub-kicker">Essais · Qualifs · Course</span>
            <div class="hub-name">Formule 1</div>
          </div>
          <span class="hub-pill" id="pill-f1">Séances</span>
        </div>
      </div>

      <div class="hub-card ufc" id="hub-ufc" onclick="toggleHubEvents('UFC')">
        <div class="hub-bg"></div>
        <div class="hub-overlay">
          <div>
            <span class="hub-kicker">Liste de tous les combats</span>
            <div class="hub-name">UFC</div>
          </div>
          <span class="hub-pill" id="pill-ufc">Combats</span>
        </div>
      </div>
    </section>

    <section class="events-panel" id="eventsPanel">
      <div class="events-header">
        <div>
          <h2 class="events-title" id="eventsTitle">Prochains événements</h2>
          <div class="events-subtitle" id="eventsSubtitle">Horaires en heure française (CET)</div>
        </div>
        <button class="btn" type="button" onclick="closeEventsPanel()">✕ Fermer</button>
      </div>
      <div id="eventsList"></div>
    </section>

    <nav class="filter-bar" id="categoriesBar"></nav>

    <main class="channel-list" id="channelList"></main>

    <section class="day-panel" id="dayPanel">
      <div class="day-header">
        <div class="day-title-group">
          <div class="ch-logo" id="dayLogo" style="background:#3b82f6;">TV</div>
          <div>
            <h2 class="day-title" id="dayTitle">Programme de la journée</h2>
            <div style="font-size: 0.78rem; color: var(--text-secondary);" id="daySubtitle">Grille horaire complète</div>
          </div>
        </div>
        <div class="day-actions">
          <button class="btn" id="hidePastBtn" type="button" onclick="toggleHidePast()">
            Masquer terminés
          </button>
          <button class="btn" type="button" onclick="closeDayPanel()">✕ Fermer</button>
        </div>
      </div>
      <div class="slot-list" id="daySlots"></div>
    </section>
  </div>

  <nav class="bottom-day-bar" id="bottomDayBar" aria-label="Sélection du jour"></nav>

  <script>
    const LOCAL_GZ_URL = "./filtered_tv_guide.xml.gz";
    const REMOTE_XML_URL = "https://xmltvfr.fr/xmltv/xmltv_fr.xml";
    const CATEGORIES = ["Généralistes", "Sport", "Cinéma", "Jeunesse"];
    const STORAGE_FAVS_KEY = "tv_fav_channels_v2";
    const STORAGE_THEME_KEY = "tv_theme_v1";
    const STORAGE_XMLTV_CACHE_KEY = "tv_xmltv_fr_cache_v2";
    const XMLTV_REFRESH_MS = 6 * 60 * 60 * 1000;

    const DEFAULT_CHANNELS = [
      { id: "tf1", name: "TF1", aliases: ["tf1", "tf1 hd"], cat: "Généralistes", short: "TF1", gradient: "linear-gradient(135deg, #2563eb, #1d4ed8)" },
      { id: "france2", name: "France 2", aliases: ["france 2", "france2", "f2"], cat: "Généralistes", short: "F2", gradient: "linear-gradient(135deg, #ef4444, #b91c1c)" },
      { id: "france3", name: "France 3", aliases: ["france 3", "france3", "f3"], cat: "Généralistes", short: "F3", gradient: "linear-gradient(135deg, #0ea5e9, #0369a1)" },
      { id: "france4", name: "France 4", aliases: ["france 4", "france4", "f4"], cat: "Généralistes", short: "F4", gradient: "linear-gradient(135deg, #6366f1, #4338ca)" },
      { id: "france5", name: "France 5", aliases: ["france 5", "france5", "f5"], cat: "Généralistes", short: "F5", gradient: "linear-gradient(135deg, #0d9488, #115e59)" },
      { id: "m6", name: "M6", aliases: ["m6", "m6 hd"], cat: "Généralistes", short: "M6", gradient: "linear-gradient(135deg, #f43f5e, #be123c)" },
      { id: "arte", name: "Arte", aliases: ["arte", "arte français"], cat: "Généralistes", short: "ARTE", gradient: "linear-gradient(135deg, #f97316, #c2410c)" },
      { id: "lcp", name: "LCP - Public Sénat", aliases: ["lcp", "public senat", "lcp public senat"], cat: "Généralistes", short: "LCP", gradient: "linear-gradient(135deg, #3b82f6, #1e3a8a)" },
      { id: "w9", name: "W9", aliases: ["w9"], cat: "Généralistes", short: "W9", gradient: "linear-gradient(135deg, #ec4899, #9d174d)" },
      { id: "tmc", name: "TMC", aliases: ["tmc"], cat: "Généralistes", short: "TMC", gradient: "linear-gradient(135deg, #8b5cf6, #5b21b6)" },
      { id: "tfx", name: "TFX", aliases: ["tfx"], cat: "Généralistes", short: "TFX", gradient: "linear-gradient(135deg, #10b981, #047857)" },
      { id: "bfmtv", name: "BFMTV", aliases: ["bfmtv", "bfm tv"], cat: "Généralistes", short: "BFM", gradient: "linear-gradient(135deg, #dc2626, #7f1d1d)" },
      { id: "cnews", name: "CNEWS", aliases: ["cnews", "c news"], cat: "Généralistes", short: "CNW", gradient: "linear-gradient(135deg, #0284c7, #0c4a6e)" },
      { id: "lci", name: "LCI", aliases: ["lci"], cat: "Généralistes", short: "LCI", gradient: "linear-gradient(135deg, #2563eb, #1e40af)" },
      { id: "franceinfo", name: "franceinfo:", aliases: ["franceinfo", "france info"], cat: "Généralistes", short: "INFO", gradient: "linear-gradient(135deg, #f59e0b, #b45309)" },
      { id: "cstar", name: "CStar", aliases: ["cstar", "c star"], cat: "Généralistes", short: "C*", gradient: "linear-gradient(135deg, #e11d48, #881337)" },
      { id: "t18", name: "T18", aliases: ["t18"], cat: "Généralistes", short: "T18", gradient: "linear-gradient(135deg, #06b6d4, #0e7490)" },
      { id: "novo19", name: "NOVO19", aliases: ["novo19", "novo 19"], cat: "Généralistes", short: "N19", gradient: "linear-gradient(135deg, #14b8a6, #0f766e)" },
      { id: "tf1seriesfilms", name: "TF1 Séries Films", aliases: ["tf1 series films", "tf1 séries films"], cat: "Généralistes", short: "TF1S", gradient: "linear-gradient(135deg, #3b82f6, #1d4ed8)" },
      { id: "6ter", name: "6ter", aliases: ["6ter", "6 ter"], cat: "Généralistes", short: "6TER", gradient: "linear-gradient(135deg, #d946ef, #86198f)" },
      { id: "rmcstory", name: "RMC Story", aliases: ["rmc story"], cat: "Généralistes", short: "ST", gradient: "linear-gradient(135deg, #ea580c, #9a3412)" },
      { id: "rmcdecouverte", name: "RMC Découverte", aliases: ["rmc decouverte", "rmc découverte"], cat: "Généralistes", short: "DC", gradient: "linear-gradient(135deg, #16a34a, #166534)" },
      { id: "rmclife", name: "RMC Life", aliases: ["rmc life"], cat: "Généralistes", short: "LF", gradient: "linear-gradient(135deg, #e11d48, #9f1239)" },
      { id: "parispremiere", name: "Paris Première", aliases: ["paris premiere", "paris première"], cat: "Généralistes", short: "P1", gradient: "linear-gradient(135deg, #475569, #0f172a)" },
      { id: "comedieplus", name: "Comédie+", aliases: ["comedie+", "comédie+"], cat: "Généralistes", short: "COM+", gradient: "linear-gradient(135deg, #facc15, #a16207)" },
      { id: "comedycentral", name: "Comedy Central", aliases: ["comedy central"], cat: "Généralistes", short: "CC", gradient: "linear-gradient(135deg, #f97316, #9a3412)" },
      { id: "ab1", name: "AB1", aliases: ["ab1"], cat: "Généralistes", short: "AB1", gradient: "linear-gradient(135deg, #0ea5e9, #1e3a8a)" },
      { id: "rtl9", name: "RTL9", aliases: ["rtl9", "rtl 9"], cat: "Généralistes", short: "RTL9", gradient: "linear-gradient(135deg, #2563eb, #0f172a)" },
      { id: "teva", name: "Téva", aliases: ["teva", "téva"], cat: "Généralistes", short: "TEVA", gradient: "linear-gradient(135deg, #ec4899, #831843)" },
      { id: "tvbreizh", name: "TV Breizh", aliases: ["tv breizh"], cat: "Généralistes", short: "BRZ", gradient: "linear-gradient(135deg, #0284c7, #1e3a8a)" },
      { id: "tv5monde", name: "TV5 Monde", aliases: ["tv5 monde", "tv5monde"], cat: "Généralistes", short: "TV5", gradient: "linear-gradient(135deg, #38bdf8, #0369a1)" },
      { id: "bfmbusiness", name: "BFM Business", aliases: ["bfm business"], cat: "Généralistes", short: "BFMB", gradient: "linear-gradient(135deg, #0f766e, #115e59)" },
      { id: "bfmgrandsreportages", name: "BFM Grands Reportages", aliases: ["bfm grands reportages"], cat: "Généralistes", short: "BFMR", gradient: "linear-gradient(135deg, #b91c1c, #450a0a)" },
      { id: "euronews", name: "Euronews Français", aliases: ["euronews", "euronews francais"], cat: "Généralistes", short: "EURO", gradient: "linear-gradient(135deg, #1d4ed8, #1e3a8a)" },
      { id: "france24", name: "France 24 Français", aliases: ["france 24", "france24"], cat: "Généralistes", short: "F24", gradient: "linear-gradient(135deg, #2563eb, #991b1b)" },
      { id: "lachainemeteo", name: "La Chaîne Météo", aliases: ["la chaine meteo", "la chaîne météo"], cat: "Généralistes", short: "LCM", gradient: "linear-gradient(135deg, #0ea5e9, #0284c7)" },
      { id: "animaux", name: "Animaux", aliases: ["animaux"], cat: "Généralistes", short: "ANIM", gradient: "linear-gradient(135deg, #15803d, #14532d)" },
      { id: "chassepeche", name: "Chasse & Pêche", aliases: ["chasse & peche", "chasse et peche"], cat: "Généralistes", short: "C&P", gradient: "linear-gradient(135deg, #65a30d, #365314)" },
      { id: "crimedistrict", name: "Crime District", aliases: ["crime district"], cat: "Généralistes", short: "CRIME", gradient: "linear-gradient(135deg, #991b1b, #18181b)" },
      { id: "discoverychannel", name: "Discovery Channel", aliases: ["discovery channel", "discovery"], cat: "Généralistes", short: "DISC", gradient: "linear-gradient(135deg, #2563eb, #0f172a)" },
      { id: "histoiretv", name: "Histoire TV", aliases: ["histoire tv", "histoire"], cat: "Généralistes", short: "HIST", gradient: "linear-gradient(135deg, #b45309, #451a03)" },
      { id: "id", name: "ID", aliases: ["id", "investigation discovery"], cat: "Généralistes", short: "ID", gradient: "linear-gradient(135deg, #7c3aed, #312e81)" },
      { id: "kto", name: "KTO", aliases: ["kto"], cat: "Généralistes", short: "KTO", gradient: "linear-gradient(135deg, #4f46e5, #1e1b4b)" },

      { id: "canalplus", name: "Canal+", aliases: ["canal+", "canal plus"], cat: "Cinéma", short: "C+", gradient: "linear-gradient(135deg, #334155, #0f172a)" },
      { id: "canalboxoffice", name: "Canal+ Box Office", aliases: ["canal+ box office", "canal box office"], cat: "Cinéma", short: "C+BO", gradient: "linear-gradient(135deg, #4338ca, #1e1b4b)" },
      { id: "canalcinemas", name: "Canal+ Cinéma(s)", aliases: ["canal+ cinema", "canal+ cinéma", "canal+ cinemas"], cat: "Cinéma", short: "C+C", gradient: "linear-gradient(135deg, #9333ea, #581c87)" },
      { id: "canaldocs", name: "Canal+ Docs", aliases: ["canal+ docs", "canal docs"], cat: "Cinéma", short: "C+D", gradient: "linear-gradient(135deg, #0d9488, #134e4a)" },
      { id: "canalgrandecran", name: "Canal+ Grand Écran", aliases: ["canal+ grand ecran", "canal+ grand écran"], cat: "Cinéma", short: "C+GE", gradient: "linear-gradient(135deg, #be185d, #500724)" },
      { id: "cineplusclassic", name: "Ciné+ Classic", aliases: ["cine+ classic", "ciné+ classic"], cat: "Cinéma", short: "C+CL", gradient: "linear-gradient(135deg, #78350f, #292524)" },
      { id: "cineplusemotion", name: "Ciné+ Émotion", aliases: ["cine+ emotion", "ciné+ émotion"], cat: "Cinéma", short: "C+EM", gradient: "linear-gradient(135deg, #db2777, #831843)" },
      { id: "cineplusfamily", name: "Ciné+ Family", aliases: ["cine+ family", "ciné+ family"], cat: "Cinéma", short: "C+FA", gradient: "linear-gradient(135deg, #2563eb, #1e3a8a)" },
      { id: "cineplusfestival", name: "Ciné+ Festival", aliases: ["cine+ festival", "ciné+ festival"], cat: "Cinéma", short: "C+FE", gradient: "linear-gradient(135deg, #c026d3, #701a75)" },
      { id: "cineplusfrisson", name: "Ciné+ Frisson", aliases: ["cine+ frisson", "ciné+ frisson"], cat: "Cinéma", short: "C+FR", gradient: "linear-gradient(135deg, #b91c1c, #450a0a)" },
      { id: "13erue", name: "13e Rue", aliases: ["13e rue", "13eme rue"], cat: "Cinéma", short: "13E", gradient: "linear-gradient(135deg, #475569, #090b10)" },
      { id: "action", name: "Action", aliases: ["action"], cat: "Cinéma", short: "ACT", gradient: "linear-gradient(135deg, #ea580c, #7c2d12)" },

      { id: "lequipe", name: "La chaîne L'Équipe", aliases: ["la chaine l'equipe", "l'equipe", "l'équipe", "la chaine l equipe"], cat: "Sport", short: "21", gradient: "linear-gradient(135deg, #0284c7, #0c4a6e)" },
      { id: "canalsport", name: "Canal+ Sport", aliases: ["canal+ sport", "canal sport"], cat: "Sport", short: "C+S", gradient: "linear-gradient(135deg, #059669, #064e3b)" },
      { id: "canalsport360", name: "Canal+ Sport 360", aliases: ["canal+ sport 360", "canal sport 360"], cat: "Sport", short: "360", gradient: "linear-gradient(135deg, #10b981, #065f46)" },
      { id: "canalfoot", name: "Canal+ Foot", aliases: ["canal+ foot", "canal foot"], cat: "Sport", short: "FOOT", gradient: "linear-gradient(135deg, #16a34a, #14532d)" },
      { id: "canalpremierleague", name: "Canal+ Premier League", aliases: ["canal+ premier league", "canal premier league"], cat: "Sport", short: "PL", gradient: "linear-gradient(135deg, #6d28d9, #3b0764)" },
      { id: "beinsports1", name: "beIN Sports 1", aliases: ["bein sports 1", "beinsports 1", "bein 1"], cat: "Sport", short: "bIN1", gradient: "linear-gradient(135deg, #6366f1, #312e81)" },
      { id: "beinsports2", name: "beIN Sports 2", aliases: ["bein sports 2", "beinsports 2", "bein 2"], cat: "Sport", short: "bIN2", gradient: "linear-gradient(135deg, #4f46e5, #1e1b4b)" },
      { id: "beinsports3", name: "beIN Sports 3", aliases: ["bein sports 3", "beinsports 3", "bein 3"], cat: "Sport", short: "bIN3", gradient: "linear-gradient(135deg, #4338ca, #1e1b4b)" },
      { id: "eurosport1", name: "Eurosport 1", aliases: ["eurosport 1", "eurosport1"], cat: "Sport", short: "E1", gradient: "linear-gradient(135deg, #2563eb, #1e3a8a)" },
      { id: "eurosport2", name: "Eurosport 2", aliases: ["eurosport 2", "eurosport2"], cat: "Sport", short: "E2", gradient: "linear-gradient(135deg, #1d4ed8, #172554)" },
      { id: "golfplus", name: "Golf+", aliases: ["golf+", "golf plus"], cat: "Sport", short: "GOLF", gradient: "linear-gradient(135deg, #15803d, #052e16)" },
      { id: "infosportplus", name: "Infosport+", aliases: ["infosport+", "infosport plus"], cat: "Sport", short: "INFO+", gradient: "linear-gradient(135deg, #0284c7, #082f49)" },
      { id: "equidia", name: "Equidia", aliases: ["equidia"], cat: "Sport", short: "EQD", gradient: "linear-gradient(135deg, #0d9488, #042f2e)" },
      { id: "automoto", name: "Automoto La Chaîne", aliases: ["automoto", "automoto la chaine"], cat: "Sport", short: "AUTO", gradient: "linear-gradient(135deg, #dc2626, #450a0a)" },

      { id: "gulli", name: "Gulli", aliases: ["gulli"], cat: "Jeunesse", short: "GULLI", gradient: "linear-gradient(135deg, #22c55e, #15803d)" },
      { id: "canalkids", name: "Canal+ Kids", aliases: ["canal+ kids", "canal kids"], cat: "Jeunesse", short: "KIDS", gradient: "linear-gradient(135deg, #ec4899, #831843)" },
      { id: "boomerang", name: "Boomerang", aliases: ["boomerang"], cat: "Jeunesse", short: "BOOM", gradient: "linear-gradient(135deg, #38bdf8, #0369a1)" },
      { id: "canalj", name: "Canal J", aliases: ["canal j", "canalj"], cat: "Jeunesse", short: "CJ", gradient: "linear-gradient(135deg, #f97316, #9a3412)" },
      { id: "cartoonnetwork", name: "Cartoon Network", aliases: ["cartoon network"], cat: "Jeunesse", short: "CN", gradient: "linear-gradient(135deg, #111827, #374151)" },
      { id: "cartoonito", name: "Cartoonito", aliases: ["cartoonito"], cat: "Jeunesse", short: "CITO", gradient: "linear-gradient(135deg, #22c55e, #15803d)" },
      { id: "disneychannel", name: "Disney Channel", aliases: ["disney channel", "disney"], cat: "Jeunesse", short: "DISN", gradient: "linear-gradient(135deg, #3b82f6, #1d4ed8)" },
      { id: "dreamworkstv", name: "DreamWorks TV", aliases: ["dreamworks tv", "dreamworks"], cat: "Jeunesse", short: "DWTV", gradient: "linear-gradient(135deg, #0ea5e9, #1e3a8a)" }
    ];

    const UPCOMING_EVENTS = {
      F1: [
        {
          group: "Prochain Grand Prix · Bahreïn (Sakhir, 12–14 mars 2027)",
          when: "Vendredi 12 mars",
          title: "Essais Libres 1 & Qualifications Sprint",
          detail: "Week-end format Sprint · Ouverture de la saison 2027"
        },
        {
          group: "Prochain Grand Prix · Bahreïn (Sakhir, 12–14 mars 2027)",
          when: "Samedi 13 mars · 13h00",
          title: "Course Sprint — GP de Bahreïn",
          detail: "15h00 heure locale (13h00 heure de Paris)"
        },
        {
          group: "Prochain Grand Prix · Bahreïn (Sakhir, 12–14 mars 2027)",
          when: "Samedi 13 mars · 17h00",
          title: "Qualifications — GP de Bahreïn",
          detail: "19h00 heure locale (17h00 heure de Paris)"
        },
        {
          group: "Prochain Grand Prix · Bahreïn (Sakhir, 12–14 mars 2027)",
          when: "Dimanche 14 mars · 16h00",
          title: "Course — Grand Prix de Bahreïn",
          detail: "18h00 heure locale (16h00 heure de Paris)"
        }
      ],
      UFC: [
        {
          group: "UFC 335 : Oliveira vs. Lopes · Carte Principale",
          when: "Main Event",
          title: "Charles Oliveira vs. Diego Lopes",
          detail: "Poids légers · Ceinture BMF"
        },
        {
          group: "UFC 335 : Oliveira vs. Lopes · Carte Principale",
          when: "Co-Main Event",
          title: "Alex Pereira vs. Sergei Pavlovich",
          detail: "Poids lourds"
        }
      ]
    };

    let channelsData = [...DEFAULT_CHANNELS];
    let xmltvScheduleByChannel = {};
    let favorites = JSON.parse(localStorage.getItem(STORAGE_FAVS_KEY) || "[]");

    let state = {
      category: "Généralistes",
      onlyFavs: false,
      activeEventHub: null,
      selectedChannelId: null,
      hidePast: false,
      dayOffset: 0
    };

    function normalizeChannelName(str = "") {
      return str
        .toLowerCase()
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/[^a-z0-9+]/g, " ")
        .replace(/\s+/g, " ")
        .trim();
    }

    function buildChannelLookupMap(channels) {
      const map = new Map();
      for (const ch of channels) {
        map.set(normalizeChannelName(ch.id), ch.id);
        map.set(normalizeChannelName(ch.name), ch.id);
        for (const alias of ch.aliases || []) {
          map.set(normalizeChannelName(alias), ch.id);
        }
      }
      return map;
    }

    function parseXmltvDate(str) {
      if (!str) return null;
      const match = str.trim().match(/^(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})(\d{2})?\s*([+-]\d{4}|Z)?$/);
      if (!match) return null;
      const [, y, m, d, H, M, S = "00", tz] = match;
      if (tz === "Z") return new Date(Date.UTC(+y, +m - 1, +d, +H, +M, +S));
      if (tz && /^[+-]\d{4}$/.test(tz)) {
        const sign = tz[0] === "-" ? -1 : 1;
        const offMin = sign * (parseInt(tz.slice(1, 3), 10) * 60 + parseInt(tz.slice(3, 5), 10));
        return new Date(Date.UTC(+y, +m - 1, +d, +H, +M, +S) - offMin * 60000);
      }
      return new Date(+y, +m - 1, +d, +H, +M, +S);
    }

    function parseXmltvText(xmlText) {
      const parser = new DOMParser();
      const doc = parser.parseFromString(xmlText, "application/xml");
      if (doc.querySelector("parsererror")) {
        throw new Error("XMLTV invalide");
      }

      const xmlChannelNames = new Map();
      for (const chNode of doc.querySelectorAll("channel")) {
        const rawId = chNode.getAttribute("id") || "";
        const disp = chNode.querySelector("display-name")?.textContent?.trim() || rawId;
        if (rawId) {
          xmlChannelNames.set(rawId, disp);
          xmlChannelNames.set(normalizeChannelName(rawId), disp);
        }
      }

      const lookup = buildChannelLookupMap(channelsData);
      const parsedMap = {};

      for (const pNode of doc.querySelectorAll("programme")) {
        const rawCh = pNode.getAttribute("channel") || "";
        if (!rawCh) continue;

        const dispName = xmlChannelNames.get(rawCh) || xmlChannelNames.get(normalizeChannelName(rawCh)) || rawCh;
        const matchedId =
          lookup.get(normalizeChannelName(rawCh)) ||
          lookup.get(normalizeChannelName(dispName)) ||
          null;

        if (!matchedId) continue;

        const start = parseXmltvDate(pNode.getAttribute("start"));
        const stop = parseXmltvDate(pNode.getAttribute("stop"));
        if (!start) continue;

        const end = stop && stop > start ? stop : new Date(start.getTime() + 60 * 60000);
        const title = pNode.querySelector("title")?.textContent?.trim() || "Programme";
        const cat = pNode.querySelector("category")?.textContent?.trim() || "";
        const desc = pNode.querySelector("desc")?.textContent?.trim() || "";

        if (!parsedMap[matchedId]) parsedMap[matchedId] = [];
        parsedMap[matchedId].push({ start, end, title, cat, desc });
      }

      let totalPrograms = 0;
      for (const chId of Object.keys(parsedMap)) {
        parsedMap[chId].sort((a, b) => a.start - b.start);
        totalPrograms += parsedMap[chId].length;
      }

      if (totalPrograms === 0) {
        throw new Error("Aucun programme exploitable trouvé");
      }

      xmltvScheduleByChannel = parsedMap;
      return totalPrograms;
    }

    async function decodeMaybeGzipResponse(res) {
      const buf = await res.arrayBuffer();
      const bytes = new Uint8Array(buf);
      const isGzip = bytes.length >= 2 && bytes[0] === 0x1f && bytes[1] === 0x8b;
      if (isGzip && typeof DecompressionStream !== "undefined") {
        const ds = new DecompressionStream("gzip");
        const decompressedStream = new Blob([buf]).stream().pipeThrough(ds);
        return await new Response(decompressedStream).text();
      }
      return new TextDecoder("utf-8").decode(buf);
    }

    async function syncXmltvFeed(force = false) {
      const statusEl = document.getElementById("xmltvStatus");
      const now = Date.now();

      try {
        const cachedRaw = localStorage.getItem(STORAGE_XMLTV_CACHE_KEY);
        if (cachedRaw && !force) {
          const cached = JSON.parse(cachedRaw);
          if (cached?.xml && cached.fetchedAt && now - cached.fetchedAt < XMLTV_REFRESH_MS) {
            const count = parseXmltvText(cached.xml);
            const dateTxt = new Date(cached.fetchedAt).toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" });
            if (statusEl) statusEl.textContent = `${cached.source || "XMLTV"} · ${count} programmes (maj ${dateTxt})`;
            render();
            return;
          }
        }
      } catch (e) {}

      if (statusEl) statusEl.textContent = "Mise à jour des programmes...";

      const sources = [
        { url: `${LOCAL_GZ_URL}?t=${now}`, label: "filtered_tv_guide.xml.gz" },
        { url: REMOTE_XML_URL, label: "xmltv_fr.xml" }
      ];

      for (const src of sources) {
        try {
          const res = await fetch(src.url, { cache: "no-store" });
          if (!res.ok) continue;
          const xmlText = await decodeMaybeGzipResponse(res);
          const count = parseXmltvText(xmlText);
          try {
            localStorage.setItem(
              STORAGE_XMLTV_CACHE_KEY,
              JSON.stringify({ fetchedAt: now, source: src.label, xml: xmlText })
            );
          } catch (e) {}
          if (statusEl) statusEl.textContent = `${src.label} actif · ${count} programmes`;
          render();
          return;
        } catch (err) {
          // Essaie la source suivante
        }
      }

      try {
        const cachedRaw = localStorage.getItem(STORAGE_XMLTV_CACHE_KEY);
        if (cachedRaw) {
          const cached = JSON.parse(cachedRaw);
          if (cached?.xml) {
            const count = parseXmltvText(cached.xml);
            if (statusEl) statusEl.textContent = `Cache XMLTV actif · ${count} programmes`;
            render();
            return;
          }
        }
      } catch (e) {}

      if (statusEl) statusEl.textContent = "Grille de secours active (XMLTV non chargé)";
      render();
    }

    function getDayDate(offsetDays = 0, baseDate = new Date()) {
      return new Date(baseDate.getFullYear(), baseDate.getMonth(), baseDate.getDate() + offsetDays);
    }

    function isSameCalendarDay(dateA, dateB) {
      return (
        dateA.getFullYear() === dateB.getFullYear() &&
        dateA.getMonth() === dateB.getMonth() &&
        dateA.getDate() === dateB.getDate()
      );
    }

    function formatShortDayTab(offsetDays, baseDate = new Date()) {
      if (offsetDays === 0) {
        const d = getDayDate(0, baseDate);
        return {
          main: "Aujourd'hui",
          sub: d.toLocaleDateString("fr-FR", { day: "numeric", month: "short" })
        };
      }
      const d = getDayDate(offsetDays, baseDate);
      const weekday = d.toLocaleDateString("fr-FR", { weekday: "short" }).replace(".", "");
      const capWeekday = weekday.charAt(0).toUpperCase() + weekday.slice(1);
      const dayNum = d.toLocaleDateString("fr-FR", { day: "numeric", month: "short" });
      return {
        main: `${capWeekday}.`,
        sub: dayNum
      };
    }

    function formatFullDayLabel(offsetDays, baseDate = new Date()) {
      const d = getDayDate(offsetDays, baseDate);
      const label = d.toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long" });
      return offsetDays === 0 ? `Aujourd'hui · ${label}` : label.charAt(0).toUpperCase() + label.slice(1);
    }

    function buildFallbackDaySchedule(channel, dayOffset = 0, baseDate = new Date()) {
      const targetDay = getDayDate(dayOffset, baseDate);
      const dayStart = new Date(targetDay.getFullYear(), targetDay.getMonth(), targetDay.getDate(), 6, 0, 0);

      const categoryBlocks = {
        Généralistes: [
          [0, 180, "Matinale & Actualités", "Matinale"],
          [180, 180, "Jeux & Magazines du midi", "Magazine"],
          [360, 180, "Séries & Découvertes après-midi", "Fiction"],
          [540, 120, "Avant-soirée & Quotidiennes", "Divertissement"],
          [660, 60, "Journal & Édition du soir", "Journal"],
          [720, 150, "Grand Programme de Soirée", "Prime Time"],
          [870, 150, "Deuxième partie de soirée", "Magazine"],
          [1020, 120, "Programme de nuit", "Nuit"]
        ],
        Cinéma: [
          [0, 180, "Séance du Matin", "Cinéma"],
          [180, 180, "Cinéma de l'Après-Midi", "Cinéma"],
          [360, 180, "Grands Formats & Films", "Cinéma"],
          [540, 120, "Avant-Séance & Mag Cinéma", "Cinéma"],
          [660, 60, "Le Flash Cinéma & Séries", "Cinéma"],
          [720, 150, "Film Prime Time", "Cinéma"],
          [870, 150, "Deuxième Film de la Soirée", "Cinéma"],
          [1020, 120, "Séance Nocturne", "Cinéma"]
        ],
        Sport: [
          [0, 180, "Matinale Sport & Infos", "Sport"],
          [180, 180, "Direct & Compétitions", "Sport"],
          [360, 180, "Après-Midi Multisport", "Sport"],
          [540, 120, "Avant-Match & Analyses", "Sport"],
          [660, 60, "Journal des Sports", "Sport"],
          [720, 150, "Grand Rendez-Vous Sportif", "Sport"],
          [870, 150, "Soirée Sport & Débrief", "Sport"],
          [1020, 120, "Rediffusions Sportives", "Sport"]
        ],
        Jeunesse: [
          [0, 180, "Réveil Jeunesse & Dessins Animés", "Jeunesse"],
          [180, 180, "Aventures & Séries Animées", "Jeunesse"],
          [360, 180, "Après-Midi Kids", "Jeunesse"],
          [540, 120, "Héros & Comédies", "Jeunesse"],
          [660, 60, "Spécial Dessins Animés", "Jeunesse"],
          [720, 150, "Film d'Animation / Soirée Kids", "Jeunesse"],
          [870, 150, "Séries de Soirée", "Jeunesse"],
          [1020, 120, "Rediffusions Jeunesse", "Jeunesse"]
        ]
      };

      const blocks = categoryBlocks[channel.cat] || categoryBlocks.Généralistes;
      return blocks.map(([startOffsetMin, durMin, title, cat]) => {
        const start = new Date(dayStart.getTime() + startOffsetMin * 60000);
        const end = new Date(start.getTime() + durMin * 60000);
        return { title, cat, desc: "", start, end, isFallback: true };
      });
    }

    function getChannelSchedule(channelId, dayOffset = state.dayOffset, now = new Date()) {
      const ch = channelsData.find((c) => c.id === channelId);
      const targetDay = getDayDate(dayOffset, now);
      const allXmlSlots = xmltvScheduleByChannel[channelId] || [];

      const daySlots = allXmlSlots.filter(
        (s) => isSameCalendarDay(s.start, targetDay) || (s.start < targetDay && s.end > targetDay)
      );

      if (daySlots.length > 0) {
        return daySlots;
      }

      return ch ? buildFallbackDaySchedule(ch, dayOffset, now) : [];
    }

    function applyTheme(theme) {
      const normalized = theme === "light" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", normalized);
      localStorage.setItem(STORAGE_THEME_KEY, normalized);
      const btn = document.getElementById("themeBtn");
      if (btn) {
        btn.textContent = normalized === "dark" ? "☀️ Passer en mode clair" : "🌙 Passer en mode sombre";
      }
    }

    function toggleTheme() {
      const current = document.documentElement.getAttribute("data-theme") || "dark";
      applyTheme(current === "dark" ? "light" : "dark");
    }

    function toggleSettings() {
      document.getElementById("settingsPanel").classList.toggle("open");
    }

    function formatTime(date) {
      return date.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" });
    }

    function updateClock() {
      const now = new Date();
      const dateStr = now.toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "short" });
      document.getElementById("liveClock").textContent = `${dateStr} · ${formatTime(now)}`;
    }

    function saveFavorites() {
      localStorage.setItem(STORAGE_FAVS_KEY, JSON.stringify(favorites));
    }

    function toggleFavorite(event, channelId) {
      event.stopPropagation();
      if (favorites.includes(channelId)) {
        favorites = favorites.filter((id) => id !== channelId);
      } else {
        favorites.push(channelId);
      }
      saveFavorites();
      render();
    }

    function getProgramSummaryForDay(slots, dayOffset, now = new Date()) {
      if (!slots.length) {
        return {
          current: { title: "Programme indisponible", cat: "Direct", start: now, end: now },
          next: null,
          pct: 0,
          isLive: false
        };
      }

      if (dayOffset === 0) {
        let current = slots.find((s) => now >= s.start && now < s.end);
        let next = null;
        if (current) {
          next = slots[slots.indexOf(current) + 1] || null;
        } else {
          next = slots.find((s) => s.start > now) || null;
          current = next || slots[slots.length - 1];
        }
        const total = Math.max(1, current.end - current.start);
        const elapsed = Math.min(total, Math.max(0, now - current.start));
        const pct = now >= current.start && now < current.end ? Math.round((elapsed / total) * 100) : 0;
        return { current, next, pct, isLive: now >= current.start && now < current.end };
      }

      const eveningSlot = slots.find((s) => s.start.getHours() >= 20) || slots[0];
      const idx = slots.indexOf(eveningSlot);
      const next = idx >= 0 ? slots[idx + 1] || null : null;
      return { current: eveningSlot, next, pct: 0, isLive: false };
    }

    function selectDay(offset) {
      state.dayOffset = offset;
      if (offset !== 0 && state.hidePast) {
        state.hidePast = false;
        document.getElementById("hidePastBtn").textContent = "Masquer terminés";
      }
      render();
    }

    function renderBottomDayBar() {
      const bar = document.getElementById("bottomDayBar");
      const now = new Date();
      bar.innerHTML = `<div class="bottom-day-inner"></div>`;
      const inner = bar.firstElementChild;

      for (let offset = 0; offset < 5; offset++) {
        const info = formatShortDayTab(offset, now);
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = `day-tab ${state.dayOffset === offset ? "active" : ""}`;
        btn.onclick = () => selectDay(offset);
        btn.innerHTML = `<span>${info.main}</span><span class="day-tab-sub">${info.sub}</span>`;
        inner.appendChild(btn);
      }
    }

    function toggleHubEvents(hub) {
      if (state.activeEventHub === hub) {
        closeEventsPanel();
        return;
      }
      state.activeEventHub = hub;
      renderEventsPanel();
    }

    function closeEventsPanel() {
      state.activeEventHub = null;
      document.getElementById("eventsPanel").classList.remove("open");
      renderHubs();
    }

    function renderEventsPanel() {
      const panel = document.getElementById("eventsPanel");
      const titleEl = document.getElementById("eventsTitle");
      const subtitleEl = document.getElementById("eventsSubtitle");
      const listEl = document.getElementById("eventsList");
      renderHubs();

      if (!state.activeEventHub) {
        panel.classList.remove("open");
        return;
      }

      const items = UPCOMING_EVENTS[state.activeEventHub] || [];
      titleEl.textContent = state.activeEventHub === "F1"
        ? "Formule 1 — Séances & Grands Prix"
        : "UFC — Liste de tous les combats";
      subtitleEl.textContent = "Horaires en heure française (CET)";

      let html = "";
      let lastGroup = "";
      for (const ev of items) {
        if (ev.group && ev.group !== lastGroup) {
          html += `<div class="event-group-label">${ev.group}</div>`;
          lastGroup = ev.group;
        }
        html += `
          <div class="event-card">
            <div>
              <div class="event-when">${ev.when}</div>
              <div class="event-name">${ev.title}</div>
              ${ev.detail ? `<div class="event-detail">${ev.detail}</div>` : ""}
            </div>
          </div>
        `;
      }

      listEl.innerHTML = html;
      panel.classList.add("open");
    }

    function renderCategories() {
      const bar = document.getElementById("categoriesBar");
      bar.innerHTML = "";

      const favBtn = document.createElement("button");
      favBtn.type = "button";
      favBtn.className = `fav-btn ${state.onlyFavs ? "active" : ""}`;
      favBtn.title = "Chaînes favorites";
      favBtn.textContent = state.onlyFavs ? "★" : "☆";
      favBtn.onclick = () => {
        state.onlyFavs = !state.onlyFavs;
        render();
      };
      bar.appendChild(favBtn);

      CATEGORIES.forEach((cat) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = `cat-pill ${!state.onlyFavs && state.category === cat ? "active" : ""}`;
        btn.textContent = cat;
        btn.onclick = () => {
          state.onlyFavs = false;
          state.category = cat;
          render();
        };
        bar.appendChild(btn);
      });
    }

    function renderHubs() {
      const f1Card = document.getElementById("hub-f1");
      const ufcCard = document.getElementById("hub-ufc");
      const f1Pill = document.getElementById("pill-f1");
      const ufcPill = document.getElementById("pill-ufc");

      f1Card.classList.toggle("active", state.activeEventHub === "F1");
      ufcCard.classList.toggle("active", state.activeEventHub === "UFC");
      f1Pill.textContent = state.activeEventHub === "F1" ? "Ouvert" : "Séances";
      ufcPill.textContent = state.activeEventHub === "UFC" ? "Ouvert" : "Combats";
    }

    function render() {
      updateClock();
      renderHubs();
      renderCategories();
      renderBottomDayBar();

      const now = new Date();
      const listEl = document.getElementById("channelList");
      listEl.innerHTML = "";

      const filtered = channelsData.filter((ch) => {
        if (state.onlyFavs && !favorites.includes(ch.id)) return false;
        if (!state.onlyFavs && ch.cat !== state.category) return false;
        return true;
      });

      if (!filtered.length) {
        listEl.innerHTML = `<div class="empty-state">Aucune chaîne ne correspond à ce filtre.</div>`;
        return;
      }

      filtered.forEach((ch) => {
        const slots = getChannelSchedule(ch.id, state.dayOffset, now);
        const { current, next, pct, isLive } = getProgramSummaryForDay(slots, state.dayOffset, now);
        const isFav = favorites.includes(ch.id);
        const isSelected = state.selectedChannelId === ch.id;

        const card = document.createElement("article");
        card.className = `channel-card ${isSelected ? "selected" : ""}`;
        card.onclick = () => openDayPanel(ch.id);

        card.innerHTML = `
          <button
            type="button"
            class="star-toggle ${isFav ? "is-fav" : ""}"
            title="${isFav ? "Retirer des favoris" : "Ajouter aux favoris"}"
            aria-label="Favori"
          >${isFav ? "★" : "☆"}</button>

          <div class="channel-identity">
            <div class="ch-logo" style="background:${ch.gradient};">${ch.short}</div>
            <div class="ch-meta">
              <div class="ch-name">${ch.name}</div>
              <div class="ch-cat-label">${ch.cat}</div>
            </div>
          </div>

          <div class="program-now">
            <div class="program-top-line">
              ${isLive ? `<span class="live-pill"><span class="live-dot"></span>Direct</span>` : ""}
              <span class="prog-hour">${formatTime(current.start)}</span>
              <span class="prog-title" title="${current.title}">${current.title}</span>
            </div>
            <div class="program-bottom-line">
              ${state.dayOffset === 0 && isLive ? `
                <div class="progress-track">
                  <div class="progress-fill" style="width:${pct}%;"></div>
                </div>
              ` : ""}
              <span class="next-hint">${next ? `Ensuite ${formatTime(next.start)} · ${next.title}` : "Fin de grille"}</span>
            </div>
          </div>

          <span class="chevron">›</span>
        `;

        card.querySelector(".star-toggle").onclick = (e) => toggleFavorite(e, ch.id);
        listEl.appendChild(card);
      });

      if (state.selectedChannelId) {
        renderDaySlots(state.selectedChannelId, now);
      }
    }

    function openDayPanel(channelId) {
      state.selectedChannelId = channelId;
      const panel = document.getElementById("dayPanel");
      panel.classList.add("open");
      render();
      renderDaySlots(channelId, new Date());
      panel.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }

    function closeDayPanel() {
      state.selectedChannelId = null;
      document.getElementById("dayPanel").classList.remove("open");
      render();
    }

    function toggleHidePast() {
      state.hidePast = !state.hidePast;
      document.getElementById("hidePastBtn").textContent = state.hidePast
        ? "Afficher terminés"
        : "Masquer terminés";
      if (state.selectedChannelId) {
        renderDaySlots(state.selectedChannelId, new Date());
      }
    }

    function renderDaySlots(channelId, now = new Date()) {
      const ch = channelsData.find((c) => c.id === channelId);
      if (!ch) return;

      const logoEl = document.getElementById("dayLogo");
      logoEl.textContent = ch.short;
      logoEl.style.background = ch.gradient;

      const dayLabel = formatFullDayLabel(state.dayOffset, now);
      document.getElementById("dayTitle").textContent = `${ch.name} — ${dayLabel}`;
      document.getElementById("daySubtitle").textContent = `${ch.cat} · Grille horaire complète`;

      const slotsEl = document.getElementById("daySlots");
      slotsEl.innerHTML = "";

      let slots = getChannelSchedule(channelId, state.dayOffset, now);
      if (state.dayOffset === 0 && state.hidePast) {
        slots = slots.filter((s) => s.end > now);
      }

      if (!slots.length) {
        slotsEl.innerHTML = `<div class="empty-state">Aucun programme restant sur ce créneau.</div>`;
        return;
      }

      slots.forEach((slot) => {
        const isNow = state.dayOffset === 0 && now >= slot.start && now < slot.end;
        const isPast = state.dayOffset === 0 && now >= slot.end;

        const row = document.createElement("div");
        row.className = `slot-row ${isNow ? "is-now" : ""} ${isPast ? "is-past" : ""}`;
        row.innerHTML = `
          <div class="slot-time">${formatTime(slot.start)}</div>
          <div class="slot-body">
            <div class="slot-title">${slot.title}</div>
            <div class="slot-sub">${slot.cat || ch.cat} · ${formatTime(slot.start)} – ${formatTime(slot.end)}</div>
          </div>
          ${isNow ? `<span class="live-pill"><span class="live-dot"></span>En cours</span>` : ""}
        `;
        slotsEl.appendChild(row);
      });
    }

    applyTheme(localStorage.getItem(STORAGE_THEME_KEY) || "dark");
    render();
    syncXmltvFeed(false);
    setInterval(render, 30000);
    setInterval(() => syncXmltvFeed(true), XMLTV_REFRESH_MS);

    if ("serviceWorker" in navigator) {
      window.addEventListener("load", () => {
        navigator.serviceWorker.register("./sw.js").catch(() => {});
      });
    }
  </script>
</body>
</html>
