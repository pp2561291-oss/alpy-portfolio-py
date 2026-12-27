import json
from http.server import BaseHTTPRequestHandler, HTTPServer

DATA = {
    "meta": {
        "name": "Alparslan Myradow",
        "handle": "Alpy · pp2561291-oss",
        "location_tk": "Türkmenistan, Mary welaýaty",
        "location_en": "Mary Region, Turkmenistan",
        "location_ru": "Марыйский велаят, Туркменистан",
        "email": "pp2561291@gmail.com",
        "github": "https://github.com/pp2561291-oss",
        "stack": [
            {"id": "python", "name": "Python", "color": "#38bdf8"},
            {"id": "ts", "name": "TypeScript", "color": "#3b82f6"},
            {"id": "js", "name": "JavaScript", "color": "#eab308"},
            {"id": "react", "name": "React", "color": "#22d3ee"},
            {"id": "rn", "name": "React Native", "color": "#60a5fa"},
            {"id": "expo", "name": "Expo", "color": "#cbd5e1"},
            {"id": "sqlite", "name": "SQLite", "color": "#38bdf8"},
            {"id": "supabase", "name": "Supabase", "color": "#10b981"},
            {"id": "three", "name": "Three.js", "color": "#a78bfa"},
            {"id": "blender", "name": "Blender", "color": "#f97316"},
            {"id": "git", "name": "Git", "color": "#ef4444"},
            {"id": "cli", "name": "Linux / CLI", "color": "#4ade80"},
        ],
    },
    "i18n": {
        "tk": {
            "lang_label": "Türkmençe",
            "eyebrow": "Inžener Portfoliýosy",
            "role": "Fullstack we Mobil Inžener · 3D Web Gözlegçisi",
            "bio": "Web ulgamlaryny, mobil interfeýsleri, maglumat bazaly gurallary we interaktiw 3D sahnalary döredýärin. Esasy ünsüm — arassa arhitektura, çalt ýükleniş we ädimme-ädim barlag.",
            "about_title": "Men barada giňişleýin",
            "about_items": [
                ("Okuw we tejribe", "11-nji synp okuwçysy; gündelik tejribede HTML/CSS/JS/TS, React, Python we Git bilen işleýärin."),
                ("Diller", "Türkmen (ene dili), Iňlis, Türk, Rus dillerinde kod, resminama we aragatnaşyk."),
                ("Iş gurşawy", "Windows 10, CMD, Git/GitHub Desktop, SQLite we Supabase; taslamalar E:\\dev tertibinde saklanýar."),
                ("Bäsleşik we açyk kod", "Altyn asyryň altyn nesilleri bäsleşigine taýýarlyk we açyk kodly repozitoriýalara goşant."),
                ("3D we oýun dizaýny", "Blender-de robot modelirleme, içki gurluşyna üns berilýän GDD we Three.js tejribeleri."),
                ("Öwreniş usuly", "Kody bölekleýin ýazyp, el bilen synagdan geçirip, arassa netije gazanmak."),
            ],
            "projects_title": "Saýlanan taslamalar",
            "projects": [
                ("Sohbet Barbers", "Web / Booking", "Nobata ýazylmak, hyzmat bahalary we müşderi tertibini dolandyrmak ulgamy."),
                ("Ejegul Teachers", "EdTech UI", "Başlangyç we orta iňlis dili sapaklarynyň tertibi we mugallym paneli."),
                ("Nazar Market", "Fullstack / DB", "Admin paneli, sargyt yzarlamak we QR girişli azyk/tort sargyt ulgamy."),
                ("Virtual Chemistry Lab", "Simulation", "Mekdep synaglary üçin himiki formulalary we reaksiýalary görkezýän interaktiw laboratoriýa."),
                ("3D Robot Companion", "Blender / 3D", "Içki gurluşyna üns berilýän 3D robot modeliri we oýun dizaýn resminamasy."),
                ("GitHub & CLI Tools", "Open Source", "Repozitoriýalara goşantlar, awtomatlaşdyrylan skriptler we portfoliýo gurluşy."),
            ],
            "stack_title": "Tehnologiki gural toplumy",
            "orbit_caption": "Emblemli aýlanýan / süýşýän zolak (kursory üstüne getirende durýar)",
            "contact_title": "Habarlaşmak",
            "contact_note": "Hyzmatdaşlyk, açyk kodly taslamalar ýa-da tehniki meseleler boýunça ýüz tutup bilersiňiz.",
            "footer_left": "Alparslan Myradow (Alpy) — Arassa Python portfoliýo",
            "footer_right": "3 dil goldawy: TK / EN / RU",
        },
        "en": {
            "lang_label": "English",
            "eyebrow": "Engineering Portfolio",
            "role": "Fullstack & Mobile Engineer · 3D Web Explorer",
            "bio": "I build practical web applications, mobile interfaces, database-backed tools, and interactive 3D scenes. Focused on clean architecture, fast delivery, and incremental verification.",
            "about_title": "Detailed Profile",
            "about_items": [
                ("Background", "11th-grade student engineering real-world tools across JS/TS, React, React Native, Python, and Git."),
                ("Languages", "Turkmen (native), English, Turkish, and Russian for codebases, docs, and collaboration."),
                ("Workflow", "CLI-first workflow with Git, GitHub Desktop, SQLite, Supabase, and Blender-to-web pipelines."),
                ("Community", "Active open-source contributor and informatics competition participant."),
                ("3D & Game Design", "Robot modeling in Blender, internal-mechanics GDD drafting, and interactive Three.js."),
                ("Engineering Habit", "Incremental manual coding, verification at each step, and dark-accented UI craft."),
            ],
            "projects_title": "Selected Projects",
            "projects": [
                ("Sohbet Barbers", "Web / Booking", "Service pricing, queue management, and appointment flow for local barbershops."),
                ("Ejegul Teachers", "EdTech UI", "Course scheduling and class management interface for Beginner and Elementary English."),
                ("Nazar Market", "Fullstack / DB", "Grocery ordering platform with admin inventory controls, order tracking, and QR entry."),
                ("Virtual Chemistry Lab", "Simulation", "Browser-based chemistry lab simulating formulas and reactions for classroom use."),
                ("3D Robot Companion", "Blender / 3D", "Stylized robot modeling and game design specification focused on internal mechanics."),
                ("GitHub & CLI Tools", "Open Source", "Pull requests, automation scripts, and clean engineering portfolio builds."),
            ],
            "stack_title": "Technical Stack",
            "orbit_caption": "Animated emblem marquee (pauses on hover)",
            "contact_title": "Contact",
            "contact_note": "Available for engineering collaboration, open-source work, and technical freelance inquiries.",
            "footer_left": "Alparslan Myradow (Alpy) — Pure Python portfolio",
            "footer_right": "3-language support: TK / EN / RU",
        },
        "ru": {
            "lang_label": "Русский",
            "eyebrow": "Инженерное портфолио",
            "role": "Fullstack- и мобильный разработчик · 3D Web",
            "bio": "Создаю практичные веб-приложения, мобильные интерфейсы, инструменты с БД и интерактивные 3D-сцены. Главный фокус — чистая архитектура, скорость и пошаговая проверка.",
            "about_title": "Подробно обо мне",
            "about_items": [
                ("Бэкграунд", "Ученик 11 класса; на практике использую JS/TS, React, React Native, Python и Git."),
                ("Языки", "Туркменский (родной), английский, турецкий и русский для кода, документации и общения."),
                ("Процесс", "Работа через терминал, Git, GitHub Desktop, SQLite, Supabase и связку Blender -> Web."),
                ("Активность", "Участие в open-source репозиториях и подготовка к олимпиадам по информатике."),
                ("3D и геймдизайн", "Моделирование робота в Blender, проработка внутренней архитектуры и Three.js."),
                ("Подход", "Пошаговая ручная сборка, проверка каждого этапа и строгий тёмный интерфейс."),
            ],
            "projects_title": "Избранные проекты",
            "projects": [
                ("Sohbet Barbers", "Web / Booking", "Система записи, прайс-лист и управление очередью для барбершопа."),
                ("Ejegul Teachers", "EdTech UI", "Расписание курсов и управление занятиями английского языка."),
                ("Nazar Market", "Fullstack / DB", "Платформа заказа продуктов с админ-панелью, трекингом заказов и QR-доступом."),
                ("Virtual Chemistry Lab", "Simulation", "Интерактивная лаборатория в браузере для симуляции формул и реакций."),
                ("3D Robot Companion", "Blender / 3D", "3D-модель робота в Blender и проработка внутренней архитектуры в GDD."),
                ("GitHub & CLI Tools", "Open Source", "Вклад в репозитории, скрипты автоматизации и инженерные витрины."),
            ],
            "stack_title": "Технологический стек",
            "orbit_caption": "Анимированная лента эмблем (пауза при наведении)",
            "contact_title": "Контакты",
            "contact_note": "Открыт к инженерному сотрудничеству, open-source задачам и проектной разработке.",
            "footer_left": "Alparslan Myradow (Alpy) — Портфолио на чистом Python",
            "footer_right": "Поддержка 3 языков: TK / EN / RU",
        },
    },
}


def build_html() -> str:
    payload = json.dumps(DATA, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="tk">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Alparslan Myradow — Portfolio</title>
  <style>
    :root {{
      --bg: #07090c;
      --surface: #0e1319;
      --surface-2: #131922;
      --text: #eef2f6;
      --muted: #8e9ba8;
      --line: #1f2733;
      --accent: #38bdf8;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background:
        radial-gradient(900px 420px at 80% -10%, rgba(56, 189, 248, 0.11), transparent 60%),
        var(--bg);
      color: var(--text);
      line-height: 1.6;
    }}
    .wrap {{ max-width: 980px; margin: 0 auto; padding: 36px 22px 64px; }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--line);
      margin-bottom: 42px;
      flex-wrap: wrap;
    }}
    .brand {{ font-size: 13px; color: var(--muted); letter-spacing: 0.08em; text-transform: uppercase; }}
    .lang-switch {{ display: inline-flex; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 3px; gap: 3px; }}
    .lang-btn {{
      background: transparent;
      color: var(--muted);
      border: 0;
      padding: 6px 12px;
      border-radius: 7px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }}
    .lang-btn.active {{ background: var(--accent); color: #051018; }}
    .eyebrow {{ color: var(--accent); font-size: 12px; letter-spacing: 0.14em; text-transform: uppercase; font-weight: 700; }}
    h1 {{ margin: 10px 0 8px; font-size: clamp(34px, 5.5vw, 54px); letter-spacing: -0.03em; line-height: 1.08; }}
    .role {{ margin: 0 0 16px; font-size: 18px; color: var(--muted); }}
    .bio {{ margin: 0 0 24px; max-width: 720px; color: #cfd8e3; font-size: 15.5px; }}
    .pills {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 44px; }}
    .pill {{
      border: 1px solid var(--line);
      background: var(--surface);
      color: var(--muted);
      padding: 7px 13px;
      border-radius: 999px;
      font-size: 13px;
      text-decoration: none;
    }}
    .pill:hover {{ border-color: var(--accent); color: var(--text); }}
    h2 {{
      margin: 44px 0 16px;
      font-size: 12px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--muted);
      border-left: 2px solid var(--accent);
      padding-left: 10px;
    }}
    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 14px; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px; }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 18px 20px;
    }}
    .card:hover {{ border-color: #2f3b4d; }}
    .tag {{ font-size: 11px; color: var(--accent); letter-spacing: 0.1em; text-transform: uppercase; font-weight: 700; }}
    .card h3 {{ margin: 7px 0 6px; font-size: 17px; }}
    .card p {{ margin: 0; color: var(--muted); font-size: 14px; }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    .chip {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--surface-2);
      border: 1px solid var(--line);
      padding: 7px 12px;
      border-radius: 8px;
      font-size: 13px;
      color: #dce4ed;
    }}
    .marquee-box {{
      margin-top: 14px;
      overflow: hidden;
      border: 1px solid var(--line);
      border-radius: 12px;
      background: var(--surface);
      padding: 14px 0;
    }}
    .marquee-track {{
      display: flex;
      width: max-content;
      animation: orbit-scroll 26s linear infinite;
    }}
    .marquee-box:hover .marquee-track {{ animation-play-state: paused; }}
    .marquee-group {{ display: flex; gap: 10px; padding-right: 10px; }}
    .orbit-badge {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 14px;
      border-radius: 999px;
      background: var(--surface-2);
      border: 1px solid var(--line);
      font-size: 13px;
      color: var(--text);
      white-space: nowrap;
    }}
    .spin-ring {{
      width: 20px;
      height: 20px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      animation: spin-emblem 7s linear infinite;
    }}
    @keyframes orbit-scroll {{
      0% {{ transform: translateX(0); }}
      100% {{ transform: translateX(-50%); }}
    }}
    @keyframes spin-emblem {{
      0% {{ transform: rotate(0deg); }}
      100% {{ transform: rotate(360deg); }}
    }}
    .caption {{ margin-top: 8px; font-size: 12px; color: var(--muted); }}
    .contact-box {{
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 22px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
    }}
    .actions {{ display: flex; gap: 10px; flex-wrap: wrap; }}
    .btn {{
      padding: 10px 16px;
      border-radius: 9px;
      font-size: 14px;
      font-weight: 600;
      text-decoration: none;
      border: 1px solid var(--line);
      color: var(--text);
      background: var(--surface-2);
    }}
    .btn.primary {{ background: var(--accent); color: #051018; border-color: var(--accent); }}
    footer {{
      margin-top: 56px;
      padding-top: 18px;
      border-top: 1px solid var(--line);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
      font-size: 12px;
      color: var(--muted);
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="topbar">
      <div class="brand" id="brand"></div>
      <div class="lang-switch" role="group" aria-label="Language switcher">
        <button class="lang-btn active" data-lang="tk" onclick="setLang('tk')">TK</button>
        <button class="lang-btn" data-lang="en" onclick="setLang('en')">EN</button>
        <button class="lang-btn" data-lang="ru" onclick="setLang('ru')">RU</button>
      </div>
    </header>

    <main>
      <div class="eyebrow" id="eyebrow"></div>
      <h1 id="name"></h1>
      <p class="role" id="role"></p>
      <p class="bio" id="bio"></p>

      <div class="pills">
        <span class="pill" id="location"></span>
        <a class="pill" id="github-link" target="_blank" rel="noreferrer">GitHub</a>
        <a class="pill" id="email-link"></a>
      </div>

      <h2 id="about-title"></h2>
      <section class="grid-2" id="about-grid"></section>

      <h2 id="projects-title"></h2>
      <section class="grid-3" id="projects-grid"></section>

      <h2 id="stack-title"></h2>
      <section class="chips" id="stack-chips"></section>
      <section class="marquee-box" aria-label="Rotating stack emblems">
        <div class="marquee-track" id="marquee-track"></div>
      </section>
      <div class="caption" id="orbit-caption"></div>

      <h2 id="contact-title"></h2>
      <section class="contact-box">
        <p id="contact-note" style="margin:0;color:var(--muted);max-width:540px;"></p>
        <div class="actions">
          <a class="btn primary" id="cta-email">Email</a>
          <a class="btn" id="cta-github" target="_blank" rel="noreferrer">GitHub</a>
        </div>
      </section>
    </main>

    <footer>
      <span id="footer-left"></span>
      <span id="footer-right"></span>
    </footer>
  </div>

  <script>
    const DATA = {payload};

    function emblemSvg(id, color) {{
      const shapes = {{
        python: '<circle cx="12" cy="12" r="8" fill="none" stroke="COLOR" stroke-width="2"/><path d="M8 12h8M12 8v8" stroke="COLOR" stroke-width="2"/>',
        ts: '<rect x="3" y="3" width="18" height="18" rx="4" fill="none" stroke="COLOR" stroke-width="2"/><path d="M8 9h8M12 9v8" stroke="COLOR" stroke-width="2"/>',
        js: '<rect x="3" y="3" width="18" height="18" rx="4" fill="none" stroke="COLOR" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="COLOR"/>',
        react: '<ellipse cx="12" cy="12" rx="9" ry="4" fill="none" stroke="COLOR" stroke-width="1.8"/><ellipse cx="12" cy="12" rx="9" ry="4" transform="rotate(60 12 12)" fill="none" stroke="COLOR" stroke-width="1.8"/><ellipse cx="12" cy="12" rx="9" ry="4" transform="rotate(120 12 12)" fill="none" stroke="COLOR" stroke-width="1.8"/>',
        rn: '<circle cx="12" cy="12" r="3" fill="COLOR"/><circle cx="12" cy="12" r="8.5" fill="none" stroke="COLOR" stroke-width="1.6" stroke-dasharray="4 3"/>',
        expo: '<polygon points="12,3 21,19 3,19" fill="none" stroke="COLOR" stroke-width="2"/>',
        sqlite: '<ellipse cx="12" cy="7" rx="8" ry="3.5" fill="none" stroke="COLOR" stroke-width="2"/><path d="M4 7v10c0 2 3.6 3.5 8 3.5s8-1.5 8-3.5V7" fill="none" stroke="COLOR" stroke-width="2"/>',
        supabase: '<polygon points="13,2 4,14 11,14 11,22 20,10 13,10" fill="none" stroke="COLOR" stroke-width="1.8"/>',
        three: '<polygon points="12,3 20,18 4,18" fill="none" stroke="COLOR" stroke-width="2"/><circle cx="12" cy="13" r="2.5" fill="COLOR"/>',
        blender: '<circle cx="12" cy="13" r="6.5" fill="none" stroke="COLOR" stroke-width="2"/><path d="M5 9l14-4" stroke="COLOR" stroke-width="2"/>',
        git: '<circle cx="12" cy="12" r="3" fill="COLOR"/><path d="M12 3v6M12 15v6M6 12h3M15 12h3" stroke="COLOR" stroke-width="2"/>',
        cli: '<rect x="3" y="4" width="18" height="16" rx="3" fill="none" stroke="COLOR" stroke-width="2"/><path d="M7 10l3 2-3 2M12 15h5" stroke="COLOR" stroke-width="2"/>',
      }};
      const body = (shapes[id] || shapes.cli).replaceAll('COLOR', color);
      return `<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true">${{body}}</svg>`;
    }}

    function renderStack() {{
      const stack = DATA.meta.stack;
      document.getElementById('stack-chips').innerHTML = stack.map(item => `
        <span class="chip">
          <span class="spin-ring">${{emblemSvg(item.id, item.color)}}</span>
          <span>${{item.name}}</span>
        </span>
      `).join('');

      const groupHtml = stack.map(item => `
        <span class="orbit-badge">
          <span class="spin-ring">${{emblemSvg(item.id, item.color)}}</span>
          <span>${{item.name}}</span>
        </span>
      `).join('');

      document.getElementById('marquee-track').innerHTML = `
        <div class="marquee-group">${{groupHtml}}</div>
        <div class="marquee-group" aria-hidden="true">${{groupHtml}}</div>
      `;
    }}

    function setLang(lang) {{
      const t = DATA.i18n[lang] || DATA.i18n.tk;
      const m = DATA.meta;
      document.documentElement.lang = lang;

      document.querySelectorAll('.lang-btn').forEach(btn => {{
        btn.classList.toggle('active', btn.dataset.lang === lang);
      }});

      document.getElementById('brand').textContent = m.handle;
      document.getElementById('eyebrow').textContent = t.eyebrow;
      document.getElementById('name').textContent = m.name;
      document.getElementById('role').textContent = t.role;
      document.getElementById('bio').textContent = t.bio;

      const locMap = {{ tk: m.location_tk, en: m.location_en, ru: m.location_ru }};
      document.getElementById('location').textContent = locMap[lang] || m.location_en;
      document.getElementById('github-link').href = m.github;
      document.getElementById('email-link').href = 'mailto:' + m.email;
      document.getElementById('email-link').textContent = m.email;

      document.getElementById('about-title').textContent = t.about_title;
      document.getElementById('about-grid').innerHTML = t.about_items.map(([k, v]) => `
        <article class="card">
          <div class="tag">${{k}}</div>
          <p style="margin-top:8px;color:#dce4ed;">${{v}}</p>
        </article>
      `).join('');

      document.getElementById('projects-title').textContent = t.projects_title;
      document.getElementById('projects-grid').innerHTML = t.projects.map(([title, tag, desc]) => `
        <article class="card">
          <div class="tag">${{tag}}</div>
          <h3>${{title}}</h3>
          <p>${{desc}}</p>
        </article>
      `).join('');

      document.getElementById('stack-title').textContent = t.stack_title;
      document.getElementById('orbit-caption').textContent = t.orbit_caption;

      document.getElementById('contact-title').textContent = t.contact_title;
      document.getElementById('contact-note').textContent = t.contact_note;
      document.getElementById('cta-email').href = 'mailto:' + m.email;
      document.getElementById('cta-github').href = m.github;

      document.getElementById('footer-left').textContent = t.footer_left;
      document.getElementById('footer-right').textContent = t.footer_right;
    }}

    renderStack();
    setLang('tk');
  </script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = build_html().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    host, port = "127.0.0.1", 8080
    print(f"Portfolio running at http://{host}:{port}")
    HTTPServer((host, port), Handler).serve_forever()