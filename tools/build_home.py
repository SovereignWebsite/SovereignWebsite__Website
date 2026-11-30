#!/usr/bin/env python3
"""Fills the generated sections of site/home-preview.html (the new home page, until it is swapped into index.html):
the five designs of one fictional site (from tools/build_invite.py, shown as CSS-only tabs) and the strip of real sites.
Run after editing build_invite.py; idempotent (the block sits between <!-- showcase:start --> and <!-- showcase:end -->)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_invite import DESIGNS, SYM, site, pic
ROOT = Path(__file__).resolve().parent.parent / "site"
SITES = [  # captions are taken from each site's own page (checked 30 Nov 2026 by the keeper; listed as allowed by outreach.b)
 ("london.agentics-foundation.organisation", "London Agentics Foundation", "The London chapter of the Agentics Foundation, and its coming hackathon showing Sovereign Websites and AgentiCCells."),
 ("startup-grants.tool", "Startup grants in Europe and the UK", "Public startup grants and funding programmes in Europe and the UK, each from its official page with the date checked."),
 ("whois.tool", "Whois", "Who holds a domain or an IP address, from the registries' own RDAP records. No ads, no tracking."),
 ("one-human-nine-agents.dinis.author", "One Human, Nine Agents, Nineteen Hours", "Dinis Cruz's book on how one person and nine AI agents built a talk in nineteen hours, and how to set up your own."),
]
def thumb_pic(s): return f'<svg viewBox="0 0 120 90" aria-hidden="true" focusable="false"><use href="#p-{s}"/></svg>'
radios = "\n".join(f'<input class="vh" type="radio" name="des" id="t-{k}"{" checked" if i == 0 else ""}>' for i, (k, *_ ) in enumerate(DESIGNS))
labels = "\n".join(
    f'<li><label class="th f-{k}" for="t-{k}"><span class="th-p"><span class="th-h">Mara Quill</span><span class="th-g">{thumb_pic("bowl")}{thumb_pic("mug")}{thumb_pic("vase")}</span></span><span class="th-n">{n}</span></label></li>'
    for k, n, _, _ in DESIGNS)
views = "\n".join(
    f'<article class="dz" id="view-{k}" aria-labelledby="dz-{k}"><div class="dz-t"><h3 id="dz-{k}">{n}</h3><p class="dz-d">{d} {b}</p></div>\n{site(k, n)}</article>'
    for k, n, d, b in DESIGNS)
sites = "\n".join(
    f'<li><a href="https://{h}.sovereignweb.site/"><strong>{t}</strong><span>{c}</span><em>{h}</em></a></li>' for h, t, c in SITES)
BLOCK = f'''<!-- showcase:start -->
{SYM}
  <section class="section" id="designs" aria-labelledby="five-title">
    <div class="wrap">
      <h2 id="five-title">One site, five designs.</h2>
      <p class="prose">The same words and pictures each time; only the design changes. Choose a design to see it large.</p>
      <p class="small muted">Example site (fictional). Mara Quill is made up to show the work and is not a real person.</p>
      <div class="tabs">
{radios}
<ul class="ths" aria-label="The five designs">
{labels}
</ul>
<div class="views">
{views}
</div>
      </div>
      <p class="after-views"><a class="button" href="invite/">I want one</a></p>
    </div>
  </section>

  <section class="section" aria-labelledby="real-title">
    <div class="wrap">
      <h2 id="real-title">Real sites</h2>
      <p class="prose">Live sites from the Hub. Open one and look.</p>
      <ul class="realsites">
{sites}
      </ul>
    </div>
  </section>
<!-- showcase:end -->'''
p = ROOT / "home-preview.html"; s = p.read_text(encoding="utf-8")
if "<!-- showcase:start -->" in s:
    s = re.sub(r"<!-- showcase:start -->.*?<!-- showcase:end -->", lambda m: BLOCK, s, flags=re.S)
else:
    m = re.search(r'\n  <section class="section" aria-labelledby="get-title">', s); assert m
    s = s[:m.start()] + "\n  " + BLOCK + "\n" + s[m.start():]
if "home-showcase.css" not in s:
    s = s.replace('<link rel="stylesheet" href="theme.css">', '<link rel="stylesheet" href="theme.css">\n<link rel="stylesheet" href="home-showcase.css">', 1)
p.write_text(s, encoding="utf-8"); print("ok")
