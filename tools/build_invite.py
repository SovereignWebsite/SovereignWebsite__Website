#!/usr/bin/env python3
"""Builds site/invite/index.html: one fictional site (Mara Quill, potter) in five designs, three steps, what you own, one button.
The email address comes from INVITE_MAILTO (set by the keeper when b.outreach confirms it)."""
import os, urllib.parse
ADDR = os.environ.get("INVITE_MAILTO", "")
SUBJ = os.environ.get("INVITE_SUBJECT", "Yes, make mine")
BODY = "Hello. Yes, please make my site. I will send my CV or story, my links and my photos in this thread."
href = "mailto:%s?subject=%s&body=%s" % (ADDR, urllib.parse.quote(SUBJ), urllib.parse.quote(BODY))
SYM = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="p-bowl" viewBox="0 0 120 90"><rect width="120" height="90" fill="var(--pic)"/><path d="M18 40h84c0 26-18 40-42 40S18 66 18 40z" fill="var(--pot)"/><ellipse cx="60" cy="40" rx="42" ry="8" fill="var(--pot2)"/></symbol>
<symbol id="p-mug" viewBox="0 0 120 90"><rect width="120" height="90" fill="var(--pic)"/><path d="M36 22h40v48a8 8 0 0 1-8 8H44a8 8 0 0 1-8-8z" fill="var(--pot)"/><path d="M76 34h8a10 10 0 0 1 0 24h-8" fill="none" stroke="var(--pot)" stroke-width="6"/><ellipse cx="56" cy="22" rx="20" ry="4" fill="var(--pot2)"/></symbol>
<symbol id="p-vase" viewBox="0 0 120 90"><rect width="120" height="90" fill="var(--pic)"/><path d="M50 10h20c0 14 20 20 20 44 0 16-12 28-30 28S30 70 30 54c0-24 20-30 20-44z" fill="var(--pot)"/><ellipse cx="60" cy="10" rx="10" ry="3" fill="var(--pot2)"/></symbol>
</defs></svg>'''
DESIGNS = [
 ("ed","Editorial","A serif headline, left aligned, with room to read.","Quiet and confident. Suits people who write about their work."),
 ("wm","Warm","Rounded cards, clay colours and a friendly voice.","Welcoming. Suits people who meet customers face to face."),
 ("bd","Bold","Dark ground, very large type, one sharp colour.","Strong first impression. Suits people who want to be remembered."),
 ("im","Immersive","The pictures come first and the words sit on top.","Visual. Suits people whose work is the pictures."),
 ("mn","Minimal","Almost nothing but the work, in small type.","Understated. Suits people who let the work speak."),
]
def pic(s): return '<svg viewBox="0 0 120 90" role="img" aria-label="%s"><use href="#p-%s"/></svg>' % ({"bowl":"A glazed bowl","mug":"A mug with a handle","vase":"A tall vase"}[s], s)
def site(k, name):
    return f'''<div class="fs f-{k}">
<div class="fs-bar"><span class="fs-dot"></span><span class="fs-dot"></span><span class="fs-dot"></span><span class="fs-url">maraquill.example</span></div>
<div class="fs-page">
<div class="fs-nav"><b>Mara Quill</b><span>Work</span><span>About</span><span>Contact</span></div>
<div class="fs-hero"><p class="fs-k">Potter</p><p class="fs-h">Plates, bowls and mugs, thrown by hand.</p><p class="fs-p">A small studio making tableware for daily use. Every piece is glazed in the studio and fired in small batches.</p></div>
<div class="fs-grid">{pic("bowl")}{pic("mug")}{pic("vase")}</div>
<p class="fs-c">Orders and visits: hello@maraquill.example</p>
</div></div>'''
cards = "\n".join(f'''<article class="dz" id="view-{k}" aria-labelledby="dz-{k}"><div class="dz-t"><h3 id="dz-{k}"><span class="dz-n">{i+1}</span> {name}</h3><p class="dz-d">{d} <span class="dz-b">{b}</span></p></div>
{site(k,name)}</article>''' for i,(k,name,d,b) in enumerate(DESIGNS))
def thumb(k,name):
    return f'<li><a class="th f-{k}" href="#view-{k}"><span class="th-p"><span class="th-h">Mara Quill</span><span class="th-g">{pic("bowl")}{pic("mug")}{pic("vase")}</span></span><span class="th-n">{name}</span></a></li>'
thumbs = "\n".join(thumb(k,n) for k,n,_,_ in DESIGNS)
HTML = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Your own website, free for now: Sovereign Website</title>
<meta name="description" content="One finished site in five designs. Send your material, pick a design, and it is yours: the files, their history, the address and the host. Free for now.">
<meta name="author" content="Dinis Cruz">
<meta name="color-scheme" content="light dark">
<meta name="robots" content="noindex">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../designs/round.css">
<link rel="stylesheet" href="invite.css">
</head>
<body class="rd">
{SYM}
<a class="skip" href="#main">Skip to content</a>
<header class="hd quiet"><div class="w"><a class="brand" href="../index.html"><svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect x="2" y="2" width="28" height="28" rx="7" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M10 16.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Sovereign Website</span></a><a class="btn" href="#yes">Yes, make mine</a></div></header>
<main id="main">
<section class="sec" aria-labelledby="hero-title"><div class="w">
<p class="kicker">Free for now</p>
<h1 id="hero-title">Your website. Yours to keep.</h1>
<p class="lead">Send us your story. An AI team turns it into a site, in five designs. You pick one, and it is yours.</p>
<p><a class="btn" href="#yes">Yes, make mine</a> <a class="btn alt" href="#designs">See five designs</a></p>
</div></section>
<section class="sec alt" id="designs" aria-labelledby="dz-title"><div class="w">
<h2 id="dz-title">One site, five designs.</h2>
<p class="lead">The same words and pictures each time; only the design changes.</p>
<p class="fine">Example site (fictional). Mara Quill is made up to show the work and is not a real person.</p>
<ul class="ths" aria-label="The five designs">
{thumbs}
</ul>
<div class="dzs">
{cards}
</div></div></section>
<section class="sec" aria-labelledby="steps-title"><div class="w">
<h2 id="steps-title">How it works</h2>
<ol class="st">
<li><h3>Send your material</h3><p>Your CV, your links, a few photos, a few words about what you do.</p></li>
<li><h3>Pick a design</h3><p>Our agent team makes five. Choose the one that feels like you.</p></li>
<li><h3>It's yours</h3><p>Your site goes live on GitHub Pages, from its own GitHub repository.</p></li>
</ol></div></section>
<section class="sec alt" aria-labelledby="own-title"><div class="w">
<h2 id="own-title">What you own</h2>
<ul class="own">
<li><b>The files:</b> every page, in the site's own repository, which can move to your own GitHub account whenever you want.</li>
<li><b>The history:</b> every change, kept.</li>
<li><b>The address:</b> use your own domain.</li>
<li><b>The host:</b> it runs on GitHub Pages, and you can move it anywhere.</li>
<li><b>Changes:</b> ask Claude to make them.</li>
</ul>
</div></section>
<section class="sec" id="yes" aria-labelledby="yes-title"><div class="w">
<h2 id="yes-title">Free for now.</h2>

<p><a class="btn" href="{href}">Yes, make mine</a></p>
<p class="fine">Reply with your CV, links and photos, or just say yes and we'll ask.</p>
</div></section>
</main>
<footer class="ft ft-short"><div class="w">
<p><a href="../index.html">Sovereign Website</a> &middot; <a href="../how-it-works.html">How it works</a> &middot; <a href="../trust.html">Trust</a></p>
<p class="fine" style="color:inherit">Static files: no scripts, no forms, no cookies, no tracking.</p>
</div></footer>
</body>
</html>
'''
if __name__ == "__main__":
    open("site/invite/index.html","w").write(HTML)
    print("ok")
