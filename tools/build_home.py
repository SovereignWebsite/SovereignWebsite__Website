#!/usr/bin/env python3
"""Fills the generated sections of the home pages (site/index.html and site/pt/index.html):
the five designs of one fictional site (from tools/build_invite.py, shown as CSS-only tabs) and the strip of real sites.
Idempotent: the block sits between <!-- showcase:start --> and <!-- showcase:end -->."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_invite import DESIGNS, SYM, site
ROOT = Path(__file__).resolve().parent.parent / "site"
SITES = [  # captions are taken from each site's own page (checked 30 Nov 2026 by the keeper; listed as allowed by outreach.b)
 ("london.agentics-foundation.organisation", "London Agentics Foundation", "The London chapter of the Agentics Foundation, and its coming hackathon showing Sovereign Websites and AgentiCCells."),
 ("startup-grants.tool", "Startup grants in Europe and the UK", "Public startup grants and funding programmes in Europe and the UK, each from its official page with the date checked."),
 ("whois.tool", "Whois", "Who holds a domain or an IP address, from the registries' own RDAP records. No ads, no tracking."),
 ("one-human-nine-agents.dinis.author", "One Human, Nine Agents, Nineteen Hours", "Dinis Cruz's book on how one person and nine AI agents built a talk in nineteen hours, and how to set up your own."),
]
EN = dict(up="", css="home-showcase.css", cssbase="theme.css", h="One site, five designs.",
  lead="The same words and pictures each time; only the design changes. Choose a design to see it large.",
  fict="Example site (fictional). Mara Quill is made up to show the work and is not a real person.",
  aria="The five designs", want="I want one", real="Real sites", reallead="Live sites from the Hub. Open one and look.", names={}, descs={}, capattr="")
PT = dict(up="../", css="home-showcase.css", cssbase="../theme.css", h="Um site, cinco designs.",
  lead="As mesmas palavras e imagens de cada vez; só o design muda. Escolha um design para o ver em grande.",
  fict="Site de exemplo (fictício). A Mara Quill é inventada para mostrar o trabalho e não é uma pessoa real. O texto do site de exemplo está em inglês.",
  aria="Os cinco designs", want="Quero um", real="Sites reais", reallead="Sites publicados no Hub. Abra um e veja. As descrições estão em inglês, como nos próprios sites.",
  names={"ed": "Editorial", "wm": "Acolhedor", "bd": "Ousado", "im": "Imersivo", "mn": "Minimalista"},
  descs={"ed": "Título com serifa, alinhado à esquerda, com espaço para ler. Calmo e seguro; serve a quem escreve sobre o seu trabalho.",
         "wm": "Cartões arredondados, cores de barro e uma voz amigável. Acolhedor; serve a quem recebe clientes cara a cara.",
         "bd": "Fundo escuro, letras enormes, uma cor viva. Primeira impressão forte; serve a quem quer ser lembrado.",
         "im": "As imagens vêm primeiro e as palavras ficam por cima. Visual; serve a quem tem o trabalho nas imagens.",
         "mn": "Quase só o trabalho, em letra pequena. Discreto; serve a quem deixa o trabalho falar."},
  capattr=' lang="en"')
def thumb_pic(s): return f'<svg viewBox="0 0 120 90" aria-hidden="true" focusable="false"><use href="#p-{s}"/></svg>'
def block(L):
    nm = lambda k, n: L["names"].get(k, n)
    radios = "\n".join(f'<input class="vh" type="radio" name="des" id="t-{k}"{" checked" if i == 0 else ""}>' for i, (k, *_) in enumerate(DESIGNS))
    labels = "\n".join(
        f'<li><label class="th f-{k}" for="t-{k}"><span class="th-p"><span class="th-h">Mara Quill</span><span class="th-g">{thumb_pic("bowl")}{thumb_pic("mug")}{thumb_pic("vase")}</span></span><span class="th-n">{nm(k, n)}</span></label></li>'
        for k, n, _, _ in DESIGNS)
    views = "\n".join(
        f'<article class="dz" id="view-{k}" aria-labelledby="dz-{k}"><div class="dz-t"><h3 id="dz-{k}">{nm(k, n)}</h3><p class="dz-d">{L["descs"].get(k, d + " " + b)}</p></div>\n{site(k, n)}</article>'
        for k, n, d, b in DESIGNS)
    sites = "\n".join(
        f'<li><a href="https://{h}.sovereignweb.site/"><strong{L["capattr"]}>{t}</strong><span{L["capattr"]}>{c}</span><em>{h}</em></a></li>' for h, t, c in SITES)
    return f'''<!-- showcase:start -->
{SYM}
  <section class="section" id="designs" aria-labelledby="five-title">
    <div class="wrap">
      <h2 id="five-title">{L["h"]}</h2>
      <p class="prose">{L["lead"]}</p>
      <p class="small muted">{L["fict"]}</p>
      <div class="tabs">
{radios}
<ul class="ths" aria-label="{L["aria"]}">
{labels}
</ul>
<div class="views">
{views}
</div>
      </div>
      <p class="after-views"><a class="button" href="{L["up"]}invite/">{L["want"]}</a></p>
    </div>
  </section>

  <section class="section" aria-labelledby="real-title">
    <div class="wrap">
      <h2 id="real-title">{L["real"]}</h2>
      <p class="prose">{L["reallead"]}</p>
      <ul class="realsites">
{sites}
      </ul>
    </div>
  </section>
<!-- showcase:end -->'''
for rel, L in (("index.html", EN), ("pt/index.html", PT)):
    p = ROOT / rel
    if not p.exists(): continue
    s = p.read_text(encoding="utf-8"); B = block(L)
    if "<!-- showcase:start -->" in s:
        s = re.sub(r"<!-- showcase:start -->.*?<!-- showcase:end -->", lambda m: B, s, flags=re.S)
    else:
        m = re.search(r'\n  <section class="section" aria-labelledby="get-title">', s)
        if not m: print("skipped (no anchor)", rel); continue
        s = s[:m.start()] + "\n  " + B + "\n" + s[m.start():]
    link = f'<link rel="stylesheet" href="{L["up"]}home-showcase.css">'
    if "home-showcase.css" not in s:
        s = s.replace(f'<link rel="stylesheet" href="{L["cssbase"]}">', f'<link rel="stylesheet" href="{L["cssbase"]}">\n{link}', 1)
    p.write_text(s, encoding="utf-8"); print("ok", rel)
