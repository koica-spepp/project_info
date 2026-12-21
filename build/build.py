#!/usr/bin/env python3
"""Generate the SPEPP evaluation site (landing page and one PDM page per country).

Run from the repository root:  python3 build/build.py
Content lives in build/pdm_data.py; styles in build/pdm.css and build/home.css.
"""
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
from pdm_data import COUNTRIES  # noqa: E402

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700'
    '&family=IBM+Plex+Mono:wght@400;500&family=Noto+Sans+KR:wght@400;500;700&display=swap">'
)
SWITCH = (
    '<div class="lang-switch" role="group" aria-label="Language / 언어">'
    '<button type="button" data-set="en" aria-pressed="true">EN</button>'
    '<button type="button" data-set="ko" aria-pressed="false">한국어</button></div>'
)
EXTRA_CSS = """
/* three-column indicator tables (indicator, target, verification) */
.ind-t{min-width:560px}
.ind-t.two{min-width:0}
td.ind{width:52%;min-width:260px}
.ind-t.two td.ind{width:68%;min-width:0}
td.tg{width:24%;font-size:13px}
.ind-t.two td.tg{width:32%}
.viewbar{padding-right:132px}
.viewbar .hint2 a{white-space:nowrap}
@media (max-width:600px){.ind-t{min-width:0;table-layout:fixed}td.ind{min-width:0;width:auto}.ind-t:not(.two) th:nth-child(1){width:46%}td.mv{width:auto}th{white-space:normal}.viewbar{padding-right:0;padding-top:46px}}
td.tg.e{color:var(--faint)}
.acts .more{grid-column:2;color:var(--faint);font-size:12.5px}
.acts .pg{font-family:var(--f-mono);font-size:11.5px;color:var(--faint);white-space:nowrap}
.frame{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.frame > div{background:var(--paper);border:1px solid var(--line);padding:14px 16px}
.src{font-size:12.5px;color:var(--muted);max-width:none}
@media (max-width:860px){.frame{grid-template-columns:1fr}}
"""


HOME_HREF = "../../index.html"
LINKS = {"laos": "laos/pdm/index.html", "bangladesh": "bangladesh/pdm/index.html"}
PFX = ""  # id prefix; set only while building the single-file preview


def e(s):
    return html.escape(s, quote=True)


def B(pair, ko_lang=True):
    """Bilingual pair -> two spans."""
    en, ko = pair
    return f'<span class="l-en">{e(en)}</span><span class="l-ko" lang="ko">{e(ko)}</span>'


def ind_table(rows, mov=None):
    """Indicator table. The PDMs give means of verification per level, not per indicator:
    outcome tables show them in a merged column, output tables leave them to the framework section."""
    head = (
        "<thead><tr>"
        f"<th>{B(('Indicator', '지표'))}</th>"
        f"<th>{B(('Target', '목표치'))}</th>"
        + (f"<th>{B(('Means of verification', '검증수단'))}</th>" if mov else "")
        + "</tr></thead>"
    )
    body = []
    for i, r in enumerate(rows):
        tgt = f'<td class="tg">{B(r["target"])}</td>' if r.get("target") else (
            f'<td class="tg e">{B(("Not stated in the PDM", "PDM에 미기재"))}</td>')
        mv = f'<td class="mv" rowspan="{len(rows)}">{mov}</td>' if (mov and i == 0) else ""
        body.append(
            f'<tr><td class="ind"><span class="code">{e(r["code"])}</span> {B(r["text"])}</td>{tgt}{mv}</tr>')
    cls = "ind-t" if mov else "ind-t two"
    return f'<div class="tbl"><table class="{cls}">{head}<tbody>{"".join(body)}</tbody></table></div>'


def ul(items, cls):
    return f'<ul class="{cls}">' + "".join(f"<li>{B(x)}</li>" for x in items) + "</ul>"


def activity(a):
    bits = [B(a["who"])]
    if a.get("when"):
        bits.append(B(a["when"]))
    who = " · ".join(bits)
    out = [f'<li><span class="code">{e(a["code"])}</span><span class="at">{B(a["title"])}</span>',
           f'<span class="who">{who} <span class="pg">· p. {e(a["p"])}</span></span>']
    if a.get("what"):
        out.append(f'<span class="who">{B(a["what"])}</span>')
    if a.get("more"):
        out.append(f'<span class="more">{B(a["more"])}</span>')
    out.append("</li>")
    return "".join(out)


def output_block(o):
    n_ind = len(o["indicators"])
    n_act = len(o["activities"])
    asm = o.get("assumptions") or []
    oid = PFX + "output-" + o["code"].replace(".", "-")
    if asm:
        label = (f"Activities ({n_act}) and assumptions ({len(asm)})", f"활동 {n_act}개 · 중요 가정 {len(asm)}개")
        right = f'<div><h5>{B(("Assumptions", "중요 가정"))}</h5>{ul(asm, "asm")}</div>'
        ab_style = ""
    else:
        label = (f"Activities ({n_act})", f"활동 {n_act}개")
        right = ""
        ab_style = ' style="grid-template-columns:1fr"'
    note = f'<p class="note">{B(o["note"])}</p>' if o.get("note") else ""
    acts = "".join(activity(a) for a in o["activities"])
    return (
        f'<details class="output" id="{oid}" open><summary><span class="chev" aria-hidden="true"></span>'
        f'<h4><span class="lvl">{B((f"Output {o["code"]}", f"산출물 {o["code"]}"))}</span> {B(o["title"])}</h4>'
        f'<span class="cnt">{B((f"{n_ind} indicator" + ("s" if n_ind != 1 else "") + f" · {n_act} " + ("activities" if n_act != 1 else "activity"), f"지표 {n_ind}개 · 활동 {n_act}개"))}</span></summary>'
        f'<div class="ob">{ind_table(o["indicators"])}{note}'
        f'<details class="actd" open><summary><span class="chev" aria-hidden="true"></span>{B(label)}</summary>'
        f'<div class="ab"{ab_style}><div><h5>{B(("Activities", "활동"))} <span class="hint">{B(("with implementing agency, period, coverage and source page", "수행 주체, 기간, 대상, 출처 쪽"))}</span></h5>'
        f'<ul class="acts">{acts}</ul></div>{right}</div></details></div></details>'
    )


def outcome_block(oc, c):
    n_ind = len(oc["indicators"])
    n_out = len(oc["outputs"])
    lead = f'<p class="src">{B(oc["lead"])}</p>' if oc.get("lead") else ""
    outs = "".join(output_block(o) for o in oc["outputs"])
    return (
        f'<details class="outcome" id="{PFX}outcome-{oc["n"]}" open><summary><span class="chev" aria-hidden="true"></span>'
        f'<span class="lvl" style="font-family:var(--f-mono);font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--treat)">{B((f"Outcome {oc["n"]}", f"성과 {oc["n"]}"))}</span>'
        f'<h3>{B(oc["title"])}</h3>'
        f'<span class="cnt">{B((f"{n_ind} indicator" + ("s" if n_ind != 1 else "") + f" · {n_out} outputs", f"지표 {n_ind}개 · 산출물 {n_out}개"))}</span></summary>'
        f'<div class="obody">{lead}{ind_table(oc["indicators"], B(c["outcome_mov"]))}<div class="outs">{outs}</div></div></details>'
    )


def chain(c):
    imp = c["impact"]
    iv = " · ".join(x[0] for x in imp["indicators"]), " · ".join(x[1] for x in imp["indicators"])
    iv_html = f'<span class="iv">{B(iv)}</span>' if imp["indicators"] else ""
    cards = []
    for oc in c["outcomes"]:
        lis = "".join(f'<li><b>{e(o["code"])}</b> {B(o["title"])}</li>' for o in oc["outputs"])
        cards.append(
            f'<a class="oc" href="#{PFX}outcome-{oc["n"]}"><span class="lvl">{B((f"Outcome {oc["n"]}", f"성과 {oc["n"]}"))}</span>'
            f'<span class="tt">{B(oc["title"])}</span><ul>{lis}</ul></a>')
    return (
        '<section class="chain" aria-label="Results chain">'
        f'<a class="impact" href="#{PFX}impact" style="text-decoration:none"><span class="lvl">{B(("Impact", "영향"))}</span>'
        f'<span class="tt">{B(imp["title"])}</span>{iv_html}</a>'
        f'<div class="ocs">{"".join(cards)}</div></section>'
    )


def impact_block(c):
    imp = c["impact"]
    inds = imp["indicators"] or [("No indicator is given at impact level in the PDM", "PDM에 영향 수준 지표 미기재")]
    asm = "<br>".join(B(a) for a in imp["assumptions"])
    rows = []
    for i, ind in enumerate(inds):
        extra = (f'<td rowspan="{len(inds)}">{B(imp["mov"])}</td><td rowspan="{len(inds)}">{asm}</td>') if i == 0 else ""
        rows.append(f"<tr><td>{B(ind)}</td>{extra}</tr>")
    return (
        f'<section class="outcome" id="{PFX}impact">'
        f'<header class="oh"><span class="lvl">{B(("Impact", "영향"))}</span><h3>{B(imp["title"])}</h3></header>'
        '<div class="tbl"><table class="imp-t"><thead><tr>'
        f'<th>{B(("Indicator", "지표"))}</th><th>{B(("Means of verification", "검증수단"))}</th><th>{B(("Assumption", "중요 가정"))}</th>'
        f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
        f'<p class="src">{B(c["source_note"])}</p></section>'
    )


def frame_block(c):
    parts = [(("Outcome-level assumptions", "성과 수준 중요 가정"), c["outcome_assumptions"])]
    if c["output_assumptions"]:
        parts.append((("Output-level assumptions", "산출물 수준 중요 가정"), c["output_assumptions"]))
    parts.append((("Means of verification, output level", "산출물 수준 검증수단"), c["output_mov"]))
    parts.append((("Pre-conditions", "선행조건"), c["preconditions"]))
    parts.append((("Inputs", "투입물"), c["inputs"]))
    divs = "".join(f'<div><h5>{B(h)}</h5>{ul(items, "asm")}</div>' for h, items in parts)
    return (
        f'<section class="outcome" id="{PFX}assumptions">'
        f'<header class="oh"><span class="lvl">{B(("Framework conditions", "전제 조건"))}</span>'
        f'<h3>{B(("Assumptions, verification, pre-conditions and inputs", "중요 가정, 검증수단, 선행조건, 투입물"))}</h3></header>'
        f'<div class="frame">{divs}</div></section>'
    )


VIEW_JS = """
(function () {
  var KEY = "%s";
  var root = document.getElementById("%s") || document;
  var btns = root.querySelectorAll(".viewbar button");
  function setView(v, save) {
    var outcome = { outline: false, outcome: true, output: true, full: true }[v];
    var output = { outline: false, outcome: false, output: true, full: true }[v];
    var acts = v === "full";
    root.querySelectorAll("details.outcome").forEach(function (d) { d.open = outcome; });
    root.querySelectorAll("details.output").forEach(function (d) { d.open = output; });
    root.querySelectorAll("details.actd").forEach(function (d) { d.open = acts; });
    btns.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.view === v)); });
    if (save) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { setView(b.dataset.view, true); }); });
  root.querySelectorAll(".levels summary").forEach(function (s) {
    s.addEventListener("click", function () { btns.forEach(function (b) { b.setAttribute("aria-pressed", "false"); }); });
  });
  var v = "full";
  try { var s = localStorage.getItem(KEY); if (s) v = s; } catch (e) {}
  setView(v, false);
  function reveal(id) {
    var el = id && document.getElementById(id);
    if (!el) return;
    for (var n = el; n; n = n.parentElement) { if (n.tagName === "DETAILS") n.open = true; }
    el.scrollIntoView({ block: "start" });
  }
  window.addEventListener("hashchange", function () { reveal(location.hash.slice(1)); });
  if (location.hash) reveal(location.hash.slice(1));
})();
"""


def pdm_inner(c):
    """Everything inside the page wrapper of a PDM page."""
    views = [("outline", ("Outcomes only", "성과 제목만")), ("outcome", ("Outcome indicators", "성과 지표까지")),
             ("output", ("Output indicators", "산출물 지표까지")), ("full", ("Everything", "활동·가정까지 전체"))]
    seg = "".join(
        f'<button type="button" data-view="{k}" aria-pressed="{"true" if k == "full" else "false"}">{B(lab)}</button>'
        for k, lab in views)
    jumps = " · ".join(
        [f'<a href="#{PFX}impact">{B(("Impact", "영향"))}</a>'] +
        [f'<a href="#{PFX}outcome-{oc["n"]}">{B((f"Outcome {oc["n"]}", f"성과 {oc["n"]}"))}</a>' for oc in c["outcomes"]] +
        [f'<a href="#{PFX}assumptions">{B(("Assumptions", "중요 가정"))}</a>'])
    levels = "".join(outcome_block(oc, c) for oc in c["outcomes"])
    return f"""  <header class="top">
    <div class="topbar">
      <a class="back" href="{HOME_HREF}">{B(c['back'])}</a>
      {SWITCH if not PFX else ""}
    </div>
    <div class="eyebrow" style="margin-top:14px">{B(c['eyebrow'])}</div>
    <h1>{B(("Project Design Matrix", "사업 설계 일람표(PDM)"))}</h1>
    <p class="lede">{B(c['lede'])}</p>
  </header>

  {chain(c)}

  {impact_block(c)}

  <div class="viewbar" role="toolbar" aria-label="View level">
    <span class="vl">{B(("Show", "보기"))}</span>
    <div class="seg">{seg}</div>
    <span class="hint2">{B(("Click any heading to open or close it.", "제목을 누르면 하나씩 접고 펼 수 있음."))} {jumps}</span>
  </div>

  <div class="levels">{levels}</div>

  {frame_block(c)}

  <footer>{B(("Maintained by the evaluation research team. English text was translated for this site; the Korean follows the source document.", "평가 연구팀 관리. 국문은 출처 문서를 따르며, 영문은 사이트용으로 번역함."))}</footer>
"""


def pdm_page(c):
    css = (ROOT / "build" / "pdm.css").read_text(encoding="utf-8") + EXTRA_CSS
    return f"""<!doctype html>
<html lang="en" data-title-en="{e(c['title'][0])}" data-title-ko="{e(c['title'][1])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{e(c['title'][0])}</title>
{FONTS}
<script src="../../assets/lang.js"></script>
<link rel="stylesheet" href="../../assets/lang.css">
<style>
{css}</style>
</head>
<body>
<div class="wrap">
{pdm_inner(c)}</div>
<script>{VIEW_JS % (c['store'], "")}</script>
</body>
</html>
"""


def _home_parts():
    def dl(rows):
        return "<dl>" + "".join(f"<dt>{B(k)}</dt><dd>{B(v)}</dd>" for k, v in rows) + "</dl>"

    def item(href, t, d, m):
        return (f'<a class="item" href="{href}"><span class="t">{B(t)}</span><span class="d">{B(d)}</span>'
                f'<span class="m">{B(m)}</span></a>')

    laos = dl([
        (("Period and budget", "기간·예산"), ("2026–2031; KOICA USD 20 million, with MOIS and Korea RDA", "2026–2031, KOICA 2,000만불(행정안전부·농촌진흥청 참여)")),
        (("Sites", "대상지"), ("100 villages in Champasak (30), Sekong (40) and Attapeu (30)", "참파삭 30, 세콩 40, 아따쁘 30 등 100개 마을")),
        (("Partners", "수원기관"), ("Ministry of Agriculture and Environment (MAE), provincial and district offices (PAEO, DAEO)", "농업환경부(MAE), 주·군 농업환경부(PAEO, DAEO)")),
    ])
    bd = dl([
        (("Period and budget", "기간·예산"), ("2026–2034; KOICA USD 30 million, with MOIS and Korea RDA", "2026–2034, KOICA 3,000만불(행정안전부·농촌진흥청 참여)")),
        (("Sites", "대상지"), ("114 villages in Cumilla, Feni and Bogura (19 Upazilas, 38 Unions), to be selected in 2027", "Cumilla·Feni·Bogura 114개 마을(19개 Upazila, 38개 Union), 2027년 선정 예정")),
        (("Partners", "수원기관"), ("MoLGRDC Rural Development and Co-operatives Division, BARD, RDA Bogura, NILG", "MoLGRDC/RDCD, BARD, RDA, NILG")),
    ])
    return laos, bd, item


def home_page():
    css = (ROOT / "build" / "home.css").read_text(encoding="utf-8")
    title = ("SPEPP Laos and Bangladesh Evaluation", "라오스·방글라데시 혁신적 농촌공동체 평가")
    return f"""<!doctype html>
<html lang="en" data-title-en="{e(title[0])}" data-title-ko="{e(title[1])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{e(title[0])}</title>
{FONTS}
<script src="assets/lang.js"></script>
<link rel="stylesheet" href="assets/lang.css">
<style>
{css}section h3{{font-size:19px;margin:0 0 10px}}
.country{{display:grid;gap:14px}}
.country h2,html.ko .country h2{{font-family:var(--f-body);font-weight:700;font-size:26px;line-height:1.2;letter-spacing:-.01em;text-transform:none;color:var(--fg);margin:0 0 2px}}
@media (max-width:520px){{.country h2,html.ko .country h2{{font-size:23px}}}}
</style>
</head>
<body>
<div class="wrap">
{home_inner()}</div>
</body>
</html>
"""


def home_inner():
    laos, bd, item = _home_parts()
    return f"""  <header>
    <div class="topbar">
      <div class="eyebrow">KOICA · SPEPP · 영향평가</div>
      {SWITCH if not PFX else ""}
    </div>
    <h1>{B(("SPEPP Laos and Bangladesh Evaluation", "라오스·방글라데시 혁신적 농촌공동체 개발 프로그램 평가"))}</h1>
    <p class="lede">{B(("Shared materials for the impact evaluation of KOICA's Saemaul Plus End Poverty Program (SPEPP) in Lao PDR and Bangladesh. Programme design documents are posted first; survey and progress material will follow.", "KOICA 라오스·방글라데시 혁신적 농촌공동체 개발 프로그램(SPEPP) 영향평가 공유 자료. 사업 설계 문서를 먼저 게시하며, 조사 및 진행 자료는 추후 추가함."))}</p>
  </header>

  <section class="country">
    <h2>{B(("Laos", "라오스"))}</h2>
    {laos}
    <div class="list">
      {item(LINKS["laos"], ("Project Design Matrix (PDM)", "사업 설계 일람표(PDM)"), ("Impact, outcomes and outputs with indicators, targets and means of verification; 22 activities with agency, period and coverage", "영향·성과·산출물별 지표, 목표치, 검증수단. 활동 22개의 수행 주체, 기간, 대상"), ("Implementation plan, draft", "집행계획 초안"))}
    </div>
  </section>

  <section class="country">
    <h2>{B(("Bangladesh", "방글라데시"))}</h2>
    {bd}
    <div class="list">
      {item(LINKS["bangladesh"], ("Project Design Matrix (PDM)", "사업 설계 일람표(PDM)"), ("Impact, outcomes and outputs with indicators, targets and means of verification; 35 activities with agency, period and coverage", "영향·성과·산출물별 지표, 목표치, 검증수단. 활동 35개의 수행 주체, 기간, 대상"), ("Planning survey report", "기획조사 결과보고서"))}
    </div>
  </section>

  <footer>
    <div>{B(("Maintained by the evaluation research team.", "평가 연구팀 관리."))}</div>
  </footer>
"""


def main():
    (ROOT / "index.html").write_text(home_page(), encoding="utf-8")
    for c in COUNTRIES:
        d = ROOT / c["slug"] / "pdm"
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(pdm_page(c), encoding="utf-8")
        n_out = sum(len(oc["outputs"]) for oc in c["outcomes"])
        n_act = sum(len(o["activities"]) for oc in c["outcomes"] for o in oc["outputs"])
        print(f'{c["slug"]}: {len(c["outcomes"])} outcomes, {n_out} outputs, {n_act} activities')


if __name__ == "__main__":
    main()
