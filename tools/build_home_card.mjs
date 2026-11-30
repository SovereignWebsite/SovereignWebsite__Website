// Renders site/assets/share/card-home-1200x630.jpg: the home page share card, with no prices (outreach.b / Dinis, 30 Nov).
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const html = `<html><body style="margin:0;width:1200px;height:630px;background:#fbf6ee;font-family:Georgia,'Times New Roman',serif;color:#2a1f17;display:flex;flex-direction:column;justify-content:center;padding:0 90px;box-sizing:border-box;border-left:18px solid #a5432a">
<div style="font:600 26px system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#a5432a;margin-bottom:28px">Sovereign Website</div>
<div style="font-size:104px;line-height:1.02;font-weight:700">Your website.<br>Yours to keep.</div>
<div style="font:34px/1.4 system-ui,sans-serif;color:#5e5148;margin-top:34px;max-width:900px">An AI team builds it. You own the files and choose where it runs.</div>
<div style="font:600 28px system-ui,sans-serif;color:#a5432a;margin-top:40px">sovereignwebsite.ai</div></body></html>`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.setContent(html); await p.screenshot({ path: 'site/assets/share/card-home-1200x630.jpg', type: 'jpeg', quality: 88 }); await b.close();
