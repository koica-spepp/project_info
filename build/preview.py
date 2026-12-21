#!/usr/bin/env python3
"""Write a single-file preview of the whole site (landing page and both PDM pages as tabs).

The preview is for checking content before publishing; it is not part of the site.
Run from the repository root:  python3 build/preview.py [output.html]
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import build  # noqa: E402
from pdm_data import COUNTRIES  # noqa: E402

HOME_ONLY_CSS = """
h2{font-family:var(--f-mono);font-weight:500;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:0 0 10px}
html.ko h2{font-family:var(--f-body);font-weight:600;letter-spacing:0}
dl{display:grid;grid-template-columns:max-content 1fr;gap:6px 20px;margin:0;font-size:14.5px}
dt{color:var(--muted)} dd{margin:0}
.list{display:grid;border-top:1px solid var(--line)}
.item{display:grid;grid-template-columns:1fr auto;gap:4px 16px;padding:16px 4px;border-bottom:1px solid var(--line);color:inherit;text-decoration:none}
.item:hover{background:var(--paper)}
.item .t{font-weight:600;font-size:17px}
.item .d{grid-column:1;color:var(--muted);font-size:14.5px}
.item .m{grid-row:1 / span 2;grid-column:2;align-self:center;font-family:var(--f-mono);font-size:12px;color:var(--muted);white-space:nowrap}
.country{display:grid;gap:14px}
.country h2,html.ko .country h2{font-family:var(--f-body);font-weight:700;font-size:26px;line-height:1.2;letter-spacing:-.01em;text-transform:none;color:var(--fg);margin:0 0 2px}
@media (max-width:520px){.item{grid-template-columns:1fr}.item .m{grid-row:auto;grid-column:1}dl{grid-template-columns:1fr}dt{margin-top:6px}}
/* preview shell */
.pv-bar{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:10px 132px 10px max(16px,env(safe-area-inset-left,0px));border-bottom:1px solid var(--line);background:var(--paper)}
.pv-bar .tag{font-family:var(--f-mono);font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.pv-bar a{font-size:13px;font-weight:500;color:var(--fg);text-decoration:none;border:1px solid var(--line);padding:6px 10px}
.pv-bar a[aria-current="true"]{background:var(--fg);color:var(--bg);border-color:var(--fg)}
.pv-view[hidden]{display:none}
.pv-home .wrap{max-width:880px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

SHELL_JS = """
(function () {
  var views = ["overview", "laos", "bangladesh"];
  function show(v) {
    views.forEach(function (x) { document.getElementById("view-" + x).hidden = x !== v; });
    document.querySelectorAll(".pv-bar a").forEach(function (a) { a.setAttribute("aria-current", String(a.getAttribute("href") === "#" + v)); });
  }
  function route() {
    var h = location.hash.slice(1);
    if (!h) { show("overview"); return; }
    if (views.indexOf(h) >= 0) { show(h); window.scrollTo(0, 0); return; }
    var el = document.getElementById(h);
    if (!el) return;
    var view = el.closest(".pv-view");
    if (view) show(view.id.replace("view-", ""));
    for (var n = el; n; n = n.parentElement) { if (n.tagName === "DETAILS") n.open = true; }
    el.scrollIntoView({ block: "start" });
  }
  window.addEventListener("hashchange", route);
  route();
})();
"""


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "spepp-preview" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    css = (ROOT / "build" / "pdm.css").read_text(encoding="utf-8") + build.EXTRA_CSS + HOME_ONLY_CSS
    lang_css = (ROOT / "assets" / "lang.css").read_text(encoding="utf-8")
    lang_js = (ROOT / "assets" / "lang.js").read_text(encoding="utf-8")

    build.HOME_HREF = "#overview"
    build.LINKS = {"laos": "#laos", "bangladesh": "#bangladesh"}
    build.PFX = "pv-"
    home = build.home_inner()
    sections, scripts = [], []
    for c in COUNTRIES:
        build.PFX = c["slug"][:2] + "-"
        sections.append(f'<main class="pv-view" id="view-{c["slug"]}" hidden><div class="wrap">\n{build.pdm_inner(c)}</div></main>')
        scripts.append(build.VIEW_JS % (c["store"], "view-" + c["slug"]))
    build.PFX = ""

    title = "SPEPP Laos and Bangladesh Evaluation (preview)"
    page = f"""<!DOCTYPE html>
<html lang="en" data-title-en="{title}" data-title-ko="라오스·방글라데시 혁신적 농촌공동체 평가 (미리보기)">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="claude:search" content="Preview of a project information site for the impact evaluation of KOICA's Saemaul Plus End Poverty Program (SPEPP) in Laos and Bangladesh. It shows each programme's Project Design Matrix (PDM, logframe): impact, outcomes, outputs, indicators, targets and activities with implementing agency, period and coverage. Tabs switch between the overview and the two country PDMs; text is in English and Korean.">
{build.FONTS}
<script>{lang_js}</script>
<style>
{lang_css}
{css}</style>
</head>
<body>
{build.SWITCH}
<nav class="pv-bar" aria-label="Preview pages">
  <span class="tag">{build.B(("Preview", "미리보기"))}</span>
  <a href="#overview">{build.B(("Overview", "개요"))}</a>
  <a href="#laos">{build.B(("Laos PDM", "라오스 PDM"))}</a>
  <a href="#bangladesh">{build.B(("Bangladesh PDM", "방글라데시 PDM"))}</a>
</nav>
<main class="pv-view pv-home" id="view-overview"><div class="wrap">
{home}</div></main>
{chr(10).join(sections)}
<script>{''.join(scripts)}</script>
<script>{SHELL_JS}</script>
</body>
</html>
"""
    out.write_text(page, encoding="utf-8")
    print("preview written:", out, len(page), "bytes")


if __name__ == "__main__":
    main()
