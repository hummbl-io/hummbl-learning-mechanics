#!/usr/bin/env python3
"""
Build script for hummbl-learning-mechanics edge surface (learning-mechanics.hummbl.dev).
Compiles research environment, swarm lanes (A-F), 10 canonical open questions of deep learning theory,
and interactive theory explorer into a zero-dependency static SPA with JSON CDN endpoints.
"""

import json
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = REPO_ROOT / "public"
API_DIR = PUBLIC_DIR / "api"

SWARM_LANES = [
    {
        "id": "lane-A",
        "name": "Lane A: Canonical Deep Read",
        "focus": "Verbatim mathematical claims, theorem structure, solvable limits, and precise section extractions.",
        "status": "Active"
    },
    {
        "id": "lane-B",
        "name": "Lane B: Pillar Audit",
        "focus": "5 core pillars: Solvable Settings, Tractable Limits, Empirical Laws, Hyperparameters, and Universality.",
        "status": "Active"
    },
    {
        "id": "lane-C",
        "name": "Lane C: Adjacency Map",
        "focus": "Connecting DL theory to Statistical Physics, Differential Geometry, NTK theory, and Dynamical Systems.",
        "status": "Active"
    },
    {
        "id": "lane-D",
        "name": "Lane D: Skeptic Case & Falsification",
        "focus": "Counter-theories, empirical breakdown edge-cases, and strict falsification criteria for theoretical claims.",
        "status": "Active"
    },
    {
        "id": "lane-E",
        "name": "Lane E: HUMMBL Architectural Implications",
        "focus": "Applying theoretical findings to zero-marginal-cost edge inference, model routing, and token distillation.",
        "status": "Active"
    },
    {
        "id": "lane-F",
        "name": "Lane F: Watch List & Upstream Tracker",
        "focus": "Tracking upstream author publications, learningmechanics.pub updates, and follow-on preprints.",
        "status": "Active"
    }
]

OPEN_QUESTIONS = [
    {
        "num": 1,
        "title": "Simple, solvable models of genuinely deep, nonlinear learning?",
        "summary": "Unify deep linear net dynamics with kernel methods' function-learning nonlinearity. Apply to SSL, RL, and diffusion.",
        "cross_ref": "§2.1-§2.2 (Solvable settings & tractable limits)",
        "domain": "Solvability"
    },
    {
        "num": 2,
        "title": "Theory capable of capturing natural data?",
        "summary": "What minimal data statistics drive learning? Do they vary predictably by model architecture and training stage?",
        "cross_ref": "§2.5 (Universality classes)",
        "domain": "Data Statistics"
    },
    {
        "num": 3,
        "title": "Does deep learning implicitly minimize functional complexity?",
        "summary": "Kolmogorov, circuit complexity, or weight norm? Do mechanistic interpretability sparse features arise as solutions?",
        "cross_ref": "§3.1 (Mechanistic interpretability)",
        "domain": "Complexity"
    },
    {
        "num": 4,
        "title": "Formally define learned features.",
        "summary": "Can linear representability, locality, sparsity, and compositionality be rigorously derived from training dynamics?",
        "cross_ref": "§3.1 (Feature theory)",
        "domain": "Features"
    },
    {
        "num": 5,
        "title": "The Discretization Hypothesis.",
        "summary": "Finite networks as discretized approximations to infinite limits; what does the limiting continuum look like?",
        "cross_ref": "§2.1-§2.2 (Infinite limits)",
        "domain": "Continuum Limits"
    },
    {
        "num": 6,
        "title": "Eliminate all hyperparameters.",
        "summary": "Can we systematically reach zero hyperparameters via self-tuning dynamics, or are some fundamentally irreducible?",
        "cross_ref": "§2.4 (Hyperparameters)",
        "domain": "Optimization"
    },
    {
        "num": 7,
        "title": "Predict scaling law exponents a priori.",
        "summary": "No current framework can robustly predict power-law exponents across realistic transformer settings from first principles.",
        "cross_ref": "§2.3 (Empirical laws)",
        "domain": "Scaling Laws"
    },
    {
        "num": 8,
        "title": "Loss curvature ⇄ architecture, features, generalization.",
        "summary": "Progressive sharpening, edge of stability, and why curvature regularization sometimes dramatically aids generalization.",
        "cross_ref": "§2.3 (Loss landscape)",
        "domain": "Geometry"
    },
    {
        "num": 9,
        "title": "What makes a good optimizer?",
        "summary": "Why Adam and Muon consistently outperform SGD on large-scale language models; geometric and preconditioning foundations.",
        "cross_ref": "§2.4 (Optimization theory)",
        "domain": "Optimizers"
    },
    {
        "num": 10,
        "title": "Representation universality classes.",
        "summary": "When and why do distinct architectures converge to geometrically similar representations? Defining canonical metrics.",
        "cross_ref": "§2.5 (Universality)",
        "domain": "Universality"
    }
]

def generate_index_html() -> str:
    lanes_json = json.dumps(SWARM_LANES)
    questions_json = json.dumps(OPEN_QUESTIONS)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL Learning Mechanics | learning-mechanics.hummbl.dev</title>
  <meta name="description" content="Research environment for 'There Will Be a Scientific Theory of Deep Learning' (Simon, Kunin et al.) at learning-mechanics.hummbl.dev">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🧠</text></svg>">
  <style>
    :root {{
      --bg: #090d16;
      --bg-panel: #111827;
      --bg-hover: #172238;
      --border: #1f293d;
      --border-accent: #2e3e5f;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --purple: #8b5cf6;
      --purple-glow: rgba(139, 92, 246, 0.2);
      --cyan: #06b6d4;
      --emerald: #10b981;
      --amber: #f59e0b;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      line-height: 1.5;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}

    header {{
      background: rgba(17, 24, 39, 0.85);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 50;
      padding: 1rem 1.5rem;
    }}

    .header-content {{
      max-width: 1200px;
      margin: 0 auto;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }}

    .brand {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .logo-badge {{
      width: 40px;
      height: 40px;
      border-radius: 8px;
      background: linear-gradient(135deg, #8b5cf6, #06b6d4);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.25rem;
      box-shadow: 0 0 15px var(--purple-glow);
    }}

    .brand-title {{
      font-size: 1.15rem;
      font-weight: 700;
      letter-spacing: -0.02em;
    }}

    .brand-sub {{
      font-size: 0.8rem;
      color: var(--text-muted);
      font-family: var(--font-mono);
    }}

    .status-badge {{
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      background: rgba(139, 92, 246, 0.1);
      border: 1px solid var(--purple);
      color: #c4b5fd;
      padding: 0.25rem 0.75rem;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 600;
      font-family: var(--font-mono);
    }}

    .pulse-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background-color: var(--purple);
      box-shadow: 0 0 8px var(--purple);
      animation: pulse 2s infinite;
    }}

    @keyframes pulse {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.4; transform: scale(0.85); }}
    }}

    main {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 2rem 1.5rem;
      flex: 1;
      width: 100%;
    }}

    .hero {{
      margin-bottom: 2.5rem;
    }}

    .hero-badge {{
      display: inline-block;
      font-size: 0.75rem;
      font-family: var(--font-mono);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--cyan);
      background: rgba(6, 182, 212, 0.1);
      border: 1px solid rgba(6, 182, 212, 0.3);
      padding: 0.2rem 0.6rem;
      border-radius: 4px;
      margin-bottom: 0.75rem;
    }}

    .hero h1 {{
      font-size: 2.25rem;
      font-weight: 800;
      letter-spacing: -0.03em;
      margin-bottom: 0.75rem;
      background: linear-gradient(135deg, #ffffff 60%, #c4b5fd);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}

    .hero p {{
      color: var(--text-muted);
      font-size: 1.05rem;
      max-width: 820px;
    }}

    .section-title {{
      font-size: 1.35rem;
      font-weight: 700;
      margin-bottom: 1.25rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }}

    /* Paper Reference Box */
    .paper-card {{
      background: var(--bg-panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 1.5rem;
      margin-bottom: 2.5rem;
    }}

    .paper-meta {{
      display: flex;
      gap: 1.5rem;
      flex-wrap: wrap;
      margin-top: 0.75rem;
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    .meta-tag {{
      color: var(--cyan);
    }}

    /* Swarm Lanes Grid */
    .lanes-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.25rem;
      margin-bottom: 2.5rem;
    }}

    .lane-card {{
      background: var(--bg-panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.2s ease;
    }}

    .lane-card:hover {{
      border-color: var(--purple);
      transform: translateY(-2px);
    }}

    .lane-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.5rem;
    }}

    .lane-name {{
      font-weight: 700;
      font-size: 1rem;
      color: var(--text);
    }}

    .lane-status {{
      font-family: var(--font-mono);
      font-size: 0.7rem;
      background: rgba(16, 185, 129, 0.1);
      color: var(--emerald);
      padding: 0.15rem 0.5rem;
      border-radius: 4px;
      border: 1px solid rgba(16, 185, 129, 0.3);
    }}

    .lane-focus {{
      font-size: 0.8rem;
      color: var(--text-muted);
      line-height: 1.4;
    }}

    /* Questions Table / List */
    .questions-container {{
      background: var(--bg-panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow: hidden;
      margin-bottom: 2.5rem;
    }}

    .q-item {{
      padding: 1.25rem 1.5rem;
      border-bottom: 1px solid var(--border);
      transition: background 0.2s;
    }}

    .q-item:last-child {{
      border-bottom: none;
    }}

    .q-item:hover {{
      background: var(--bg-hover);
    }}

    .q-top {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 0.5rem;
    }}

    .q-num {{
      font-family: var(--font-mono);
      font-size: 0.8rem;
      font-weight: 700;
      color: var(--purple);
      background: rgba(139, 92, 246, 0.1);
      border: 1px solid rgba(139, 92, 246, 0.3);
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
    }}

    .q-title {{
      font-weight: 700;
      font-size: 1rem;
      color: var(--text);
    }}

    .q-domain {{
      margin-left: auto;
      font-family: var(--font-mono);
      font-size: 0.75rem;
      color: var(--cyan);
      background: rgba(6, 182, 212, 0.1);
      padding: 0.15rem 0.5rem;
      border-radius: 4px;
    }}

    .q-summary {{
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-bottom: 0.5rem;
      line-height: 1.4;
    }}

    .q-crossref {{
      font-family: var(--font-mono);
      font-size: 0.75rem;
      color: var(--text-muted);
    }}

    .cdn-box {{
      background: #060911;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      font-family: var(--font-mono);
      font-size: 0.85rem;
      margin-bottom: 2rem;
    }}

    .cdn-links {{
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
      margin-top: 0.75rem;
    }}

    .cdn-link {{
      color: #a78bfa;
      text-decoration: none;
      background: rgba(139, 92, 246, 0.1);
      padding: 0.3rem 0.6rem;
      border-radius: 4px;
      border: 1px solid rgba(139, 92, 246, 0.3);
      font-size: 0.8rem;
    }}

    .cdn-link:hover {{
      background: rgba(139, 92, 246, 0.2);
    }}

    footer {{
      background: #060911;
      border-top: 1px solid var(--border);
      padding: 1.5rem;
      font-size: 0.8rem;
      color: var(--text-muted);
      text-align: center;
    }}
  </style>
</head>
<body>
  <header>
    <div class="header-content">
      <div class="brand">
        <div class="logo-badge">🧠</div>
        <div>
          <div class="brand-title">HUMMBL Learning Mechanics</div>
          <div class="brand-sub">learning-mechanics.hummbl.dev • Deep Learning Scientific Theory Swarm</div>
        </div>
      </div>
      <div class="status-badge">
        <div class="pulse-dot"></div>
        <span>SWARM LANES A-F ACTIVE</span>
      </div>
    </div>
  </header>

  <main id="app">
    <section class="hero">
      <div class="hero-badge">Research Synthesis Engine</div>
      <h1>Toward a Scientific Theory of Deep Learning</h1>
      <p>Research environment and multi-agent swarm analyzing Simon, Kunin et al. (2026), systematically investigating solvable limits, loss geometry, scaling exponents, and representation universality.</p>
    </section>

    <!-- Upstream Reference -->
    <div class="paper-card">
      <h3 style="font-size: 1.15rem; font-weight: 700; margin-bottom: 0.5rem;">Paper Overview &amp; Upstream Canonical Source</h3>
      <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.5;">
        <em>"There Will Be a Scientific Theory of Deep Learning"</em> — James B. Simon, Daniel Kunin, et al. (arXiv:2604.21691v1, 41 pages). Formulates the five empirical pillars and ten core open problems bridging the gap between empirical engineering and predictive physics.
      </p>
      <div class="paper-meta">
        <div>arXiv: <span class="meta-tag">2604.21691</span></div>
        <div>Companion Site: <span class="meta-tag">learningmechanics.pub</span></div>
        <div>Swarm Lead: <span class="meta-tag">HUMMBL Fleet Research</span></div>
      </div>
    </div>

    <!-- Swarm Lanes -->
    <h2 class="section-title">Multi-Agent Swarm Research Lanes</h2>
    <div class="lanes-grid" id="lanes-container">
      <!-- Injected by JS -->
    </div>

    <!-- 10 Open Questions -->
    <h2 class="section-title">The 10 Canonical Open Questions of Deep Learning Theory</h2>
    <div class="questions-container" id="questions-container">
      <!-- Injected by JS -->
    </div>

    <!-- CDN Endpoints -->
    <div class="cdn-box">
      <div style="font-weight: 700; color: var(--text); margin-bottom: 0.5rem;">⚡ Machine-Readable JSON CDN Endpoints</div>
      <p style="color: var(--text-muted); font-size: 0.8rem; margin-bottom: 0.75rem;">
        Structured endpoints delivering paper metadata, open theoretical directions, and swarm lane state.
      </p>
      <div class="cdn-links">
        <a class="cdn-link" href="/api/data.json" target="_blank">GET /api/data.json</a>
        <a class="cdn-link" href="/api/questions.json" target="_blank">GET /api/questions.json</a>
        <a class="cdn-link" href="/api/lanes.json" target="_blank">GET /api/lanes.json</a>
      </div>
    </div>
  </main>

  <footer>
    <p>HUMMBL Learning Mechanics • Zero Marginal Cost Edge Architecture • Published at learning-mechanics.hummbl.dev</p>
    <p style="margin-top: 0.35rem; font-family: var(--font-mono); font-size: 0.75rem; color: var(--text-muted);">
      Node: Anvil • Corpus: arXiv:2604.21691 • Strategy: Zero-Dependency Pure Edge Client
    </p>
  </footer>

  <script>
    const lanes = {lanes_json};
    const questions = {questions_json};

    function initLanes() {{
      const container = document.getElementById('lanes-container');
      container.innerHTML = lanes.map(l => `
        <div class="lane-card">
          <div class="lane-head">
            <span class="lane-name">${{l.name}}</span>
            <span class="lane-status">${{l.status}}</span>
          </div>
          <div class="lane-focus">${{l.focus}}</div>
        </div>
      `).join('');
    }}

    function initQuestions() {{
      const container = document.getElementById('questions-container');
      container.innerHTML = questions.map(q => `
        <div class="q-item">
          <div class="q-top">
            <span class="q-num">Q${{q.num}}</span>
            <span class="q-title">${{q.title}}</span>
            <span class="q-domain">${{q.domain}}</span>
          </div>
          <div class="q-summary">${{q.summary}}</div>
          <div class="q-crossref">Paper Mapping: <span style="color: var(--purple);">${{q.cross_ref}}</span></div>
        </div>
      `).join('');
    }}

    document.addEventListener('DOMContentLoaded', () => {{
      initLanes();
      initQuestions();
    }});
  </script>
</body>
</html>
"""

def main():
    print("[*] Building hummbl-learning-mechanics static SPA and JSON CDN endpoints...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    API_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Generate index.html
    html_content = generate_index_html()
    (PUBLIC_DIR / "index.html").write_text(html_content.strip() + "\n", encoding="utf-8")
    print(f"    - public/index.html ({len(html_content)} bytes)")

    # 2. JSON CDN Endpoints
    master_data = {
        "name": "hummbl-learning-mechanics",
        "title": "HUMMBL Learning Mechanics",
        "subdomain": "learning-mechanics.hummbl.dev",
        "version": "1.0.0",
        "paper": {
            "title": "There Will Be a Scientific Theory of Deep Learning",
            "authors": "James B. Simon, Daniel Kunin, et al.",
            "arxiv_id": "2604.21691",
            "pages": 41
        },
        "lanes": SWARM_LANES,
        "questions_count": len(OPEN_QUESTIONS),
        "questions": OPEN_QUESTIONS
    }
    (API_DIR / "data.json").write_text(json.dumps(master_data, indent=2) + "\n", encoding="utf-8")
    print("    - public/api/data.json")

    (API_DIR / "questions.json").write_text(json.dumps(OPEN_QUESTIONS, indent=2) + "\n", encoding="utf-8")
    print("    - public/api/questions.json")

    (API_DIR / "lanes.json").write_text(json.dumps(SWARM_LANES, indent=2) + "\n", encoding="utf-8")
    print("    - public/api/lanes.json")

    # 3. Security headers & manifest
    headers_content = """/*
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: document-domain=(), geolocation=(), microphone=(), camera=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self';
  Cache-Control: public, max-age=3600

/api/*
  Access-Control-Allow-Origin: *
  Access-Control-Allow-Methods: GET, HEAD, OPTIONS
  Access-Control-Allow-Headers: Content-Type
"""
    (PUBLIC_DIR / "_headers").write_text(headers_content.strip() + "\n", encoding="utf-8")

    manifest = {
        "name": "HUMMBL Learning Mechanics",
        "short_name": "LearningMechanics",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#090d16",
        "theme_color": "#8b5cf6",
        "description": "Research environment for the scientific theory of deep learning at learning-mechanics.hummbl.dev"
    }
    (PUBLIC_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("    - public/_headers and public/manifest.json")

    print("[+] hummbl-learning-mechanics build complete.")

if __name__ == "__main__":
    main()
