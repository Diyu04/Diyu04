"""Generates crisp dark & light SVG cards for Diya Bajaj's GitHub Profile README."""

import html
import os

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
os.makedirs(OUT_DIR, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#111827",
        "border": "#263148",
        "title": "#f8fafc",
        "sub": "#94a3b8",
        "pill_bg": "#1e293b",
        "pill_text": "#cbd5e1",
        "pill_border": "#334155",
        "accent": "#818cf8",
        "badge_bg": "#1e1b4b",
        "badge_text": "#c7d2fe",
        "live_bg": "#064e3b",
        "live_text": "#6ee7b7",
        "btn_bg": "#1e293b",
        "btn_border": "#334155",
        "btn_text": "#f1f5f9",
    },
    "light": {
        "bg": "#ffffff",
        "border": "#e2e8f0",
        "title": "#0f172a",
        "sub": "#475569",
        "pill_bg": "#f1f5f9",
        "pill_text": "#334155",
        "pill_border": "#e2e8f0",
        "accent": "#4f46e5",
        "badge_bg": "#eef2ff",
        "badge_text": "#4338ca",
        "live_bg": "#ecfdf5",
        "live_text": "#047857",
        "btn_bg": "#f8fafc",
        "btn_border": "#cbd5e1",
        "btn_text": "#0f172a",
    },
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"


def esc(s):
    return html.escape(s, quote=True)


def write_svg(filename, content):
    with open(os.path.join(OUT_DIR, filename), "w") as f:
        f.write(content.strip() + "\n")


def make_button(slug, label, accent_dot, width=136):
    for mode, t in THEMES.items():
        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="36" viewBox="0 0 {width} 36">
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="34.5" rx="9" fill="{t['btn_bg']}" stroke="{t['btn_border']}" stroke-width="1.2"/>
  <circle cx="18" cy="18" r="4" fill="{accent_dot}"/>
  <text x="30" y="22.5" font-family="{FONT}" font-size="13" font-weight="600" fill="{t['btn_text']}">{esc(label)}</text>
</svg>
"""
        write_svg(f"btn-{slug}-{mode}.svg", svg)


def make_stack_card(slug, category, items, accent):
    w, h = 415, 96
    for mode, t in THEMES.items():
        pills_svg = []
        x, y = 18, 52
        for item in items:
            pw = max(46, len(item) * 7.2 + 18)
            if x + pw > w - 16:
                x = 18
                y += 28
            pills_svg.append(
                f'<rect x="{x:.1f}" y="{y}" width="{pw:.1f}" height="22" rx="6" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="0.9"/>'
                f'<text x="{x + pw / 2:.1f}" y="{y + 15}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="500" fill="{t["pill_text"]}">{esc(item)}</text>'
            )
            x += pw + 7
        final_h = max(h, y + 34)
        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{final_h}" viewBox="0 0 {w} {final_h}">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{final_h - 1.5}" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect x="18" y="18" width="4" height="18" rx="2" fill="{accent}"/>
  <text x="30" y="32" font-family="{FONT}" font-size="14" font-weight="700" fill="{t['title']}">{esc(category)}</text>
  {''.join(pills_svg)}
</svg>
"""
        write_svg(f"stack-{slug}-{mode}.svg", svg)


def make_project_card(slug, title, status, line1, line2, tags, accent, is_live=True):
    w, h = 415, 152
    for mode, t in THEMES.items():
        badge_bg = t["live_bg"] if is_live else t["badge_bg"]
        badge_tx = t["live_text"] if is_live else t["badge_text"]
        bw = max(56, len(status) * 6.8 + 18)
        bx = w - bw - 18

        pills = []
        px = 18
        for tag in tags:
            pw = max(44, len(tag) * 6.8 + 16)
            if px + pw > w - 16:
                break
            pills.append(
                f'<rect x="{px:.1f}" y="114" width="{pw:.1f}" height="21" rx="6" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="0.9"/>'
                f'<text x="{px + pw / 2:.1f}" y="128.5" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="500" fill="{t["pill_text"]}">{esc(tag)}</text>'
            )
            px += pw + 6

        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="13" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="4" rx="2" fill="{accent}" opacity="0.9"/>
  <text x="18" y="34" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{t['title']}">{esc(title)}</text>
  <rect x="{bx:.1f}" y="17" width="{bw:.1f}" height="22" rx="11" fill="{badge_bg}"/>
  <text x="{bx + bw / 2:.1f}" y="31.5" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{badge_tx}">{esc(status)}</text>
  <text x="18" y="64" font-family="{FONT}" font-size="12.5" fill="{t['sub']}">{esc(line1)}</text>
  <text x="18" y="84" font-family="{FONT}" font-size="12.5" fill="{t['sub']}">{esc(line2)}</text>
  {''.join(pills)}
</svg>
"""
        write_svg(f"project-{slug}-{mode}.svg", svg)


def make_edu_card(slug, title, org, meta, accent):
    w, h = 415, 92
    for mode, t in THEMES.items():
        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
  <rect x="18" y="18" width="4" height="56" rx="2" fill="{accent}"/>
  <text x="32" y="35" font-family="{FONT}" font-size="14" font-weight="700" fill="{t['title']}">{esc(title)}</text>
  <text x="32" y="55" font-family="{FONT}" font-size="12.5" fill="{t['sub']}">{esc(org)}</text>
  <text x="32" y="74" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t['accent']}">{esc(meta)}</text>
</svg>
"""
        write_svg(f"card-{slug}-{mode}.svg", svg)


# Top CTA buttons
make_button("portfolio", "Live Portfolio", "#6366f1", 142)
make_button("linkedin", "LinkedIn", "#0ea5e9", 122)
make_button("leetcode", "LeetCode 524+", "#f59e0b", 150)
make_button("email", "Email Me", "#10b981", 120)
make_button("repos", "All Repositories", "#818cf8", 158)

# Tech Stack cards (2x3)
make_stack_card("languages", "Languages", ["JavaScript (ES6+)", "TypeScript", "Python", "Java", "C++", "SQL"], "#6366f1")
make_stack_card("web", "Web & Visualization", ["React", "Node.js", "Express", "Apache ECharts", "Deck.gl", "Tailwind CSS"], "#06b6d4")
make_stack_card("ai", "AI, RAG & Data", ["Grounded RAG", "Okapi BM25", "Gemini API", "DuckDB", "Polars", "Open Data"], "#10b981")
make_stack_card("qa", "Quality, Testing & CI", ["Playwright", "Vitest", "Pytest", "GitHub Actions", "REST API Testing", "Git"], "#f59e0b")
make_stack_card("databases", "Databases & Storage", ["MongoDB", "PostgreSQL", "SQLite", "Parquet", "GeoJSON", "Appwrite"], "#ec4899")
make_stack_card("fundamentals", "CS Fundamentals", ["524+ LeetCode DSA", "OOPS", "DBMS", "System Debugging", "GitHub Pages"], "#8b5cf6")

# Featured Project cards (2x4)
make_project_card(
    "dhann",
    "Dhann (धन्न) — Indian Finance PWA",
    "LIVE",
    "Offline-first 8-Step Dhann Yatra & 10 Indian wealth tools",
    "FY25-26 Tax ₹12L rebate, SIP/XIRR, Home Loan & EN/हिन्दी",
    ["React 19", "TypeScript", "115KB PWA", "20/20 Tests"],
    "#d9a438",
)
make_project_card(
    "finlens-ai",
    "FinLens AI (UPI & SQL Studio)",
    "LIVE",
    "Client-side bank/UPI CSV analyzer & Cashflow Sankey",
    "In-browser read-only SQL Studio + 5-yr SIP leak radar",
    ["In-Browser SQL", "Apache ECharts", "OWASP", "12/12 Tests"],
    "#10b981",
)
make_project_card(
    "kvizzing",
    "KVizzing Arena (Multiplayer Quiz)",
    "LIVE",
    "5x5 Buzzer Grid, Pounce & Bounce & 4-Clue Connect studio",
    "Hono + Zod + Cloudflare D1 API + 520-episode archive",
    ["Hono", "Cloudflare D1", "SQLite", "Full-Stack"],
    "#f43f5e",
)
make_project_card(
    "india-macro-upi",
    "India Macro & UPI Pulse",
    "LIVE",
    "128 months of official NPCI UPI + 36-State & 780-District map",
    "World Bank GDP/CPI + RBI rates + Zero-Key AI Macro Analyst",
    ["Apache ECharts", "GeoJSON", "NPCI Data", "14/14 Tests"],
    "#10b981",
)
make_project_card(
    "india-skies",
    "India Skies (DGCA Aviation)",
    "LIVE",
    "11-year official DGCA domestic market share & route explorer",
    "Animated India airspace map, Solari board & BLR > BOM tracker",
    ["Apache ECharts", "DGCA Data", "5-Page App", "6/6 Tests"],
    "#06b6d4",
)
make_project_card(
    "bengaluru-pulse",
    "Namma Bengaluru Pulse",
    "LIVE",
    "24-hour animated Deck.gl Metro pulse across 83 BMRCL stations",
    "Live AQI neighbourhood comparer, BBMP tax treemap & IISc water",
    ["Deck.gl", "ECharts 5", "Open-Meteo", "10/10 Tests"],
    "#f59e0b",
)
make_project_card(
    "docpilot-ai",
    "DocPilot AI (RAG Copilot)",
    "LIVE",
    "Grounded RAG document copilot with clickable citations",
    "Okapi BM25 inspector, PDF.js parser & 15-case eval suite",
    ["RAG", "BM25", "PDF.js", "Gemini API"],
    "#6366f1",
)
make_project_card(
    "try-this-repo",
    "Try This Repo (5 Visual Guides)",
    "LIVE",
    "Hands-on tutorials & real benchmarks across 355K+ ★ repos",
    "MarkItDown, DuckDB 2.0, Hono v5, Polars & Zero-Copy Arrow",
    ["DuckDB 2.0", "Polars", "Hono v5", "Pydantic v2"],
    "#ec4899",
)
make_project_card(
    "oss-prs",
    "Open-Source Contributions",
    "3 LIVE PRs",
    "Bug fixes & regression tests in high-star OSS repos:",
    "strawberry (#4948), vite-plugin-react (#1684), codegen",
    ["Python", "TypeScript", "React/Vite", "GraphQL"],
    "#8b5cf6",
    is_live=False,
)
make_project_card(
    "leetcode",
    "524+ LeetCode DSA Archive",
    "ACTIVE",
    "Consistent problem-solving across arrays, graphs, DP & trees",
    "100% original C++, Java & JS solutions synced from LeetCode",
    ["524+ Solved", "5-Star HackerRank", "C++", "Java"],
    "#8b5cf6",
    is_live=False,
)

# Education & Achievements (2x2)
make_edu_card("chitkara", "B.E. in Computer Science & Engineering", "Chitkara University, Rajpura, Punjab", "CGPA: 8.66 / 10  |  Class of June 2025", "#6366f1")
make_edu_card("school", "Senior Secondary (CBSE)", "Dyal Singh Public School", "Class XII: 93.2%  |  Class X: 95.8%", "#06b6d4")
make_edu_card("coding", "Competitive Programming", "LeetCode (CodingDiva) & HackerRank", "524+ DSA Problems Solved  |  5-Star Coder", "#f59e0b")
make_edu_card("certs", "Certifications", "Coursera Specializations", "Data Structures  |  Web Development (HTML, CSS, JS)", "#10b981")

print(f"Generated {len(os.listdir(OUT_DIR))} crisp dark/light SVGs in {OUT_DIR}")
