# Портфолио креативного агентства. Только честные образцы: клиентских проектов пока нет, это сказано на странице.
# Цены не публикуются (черновик прайса в autonomous-income/agency/PRICE.md, канал оплаты не выбран).
def _svg_logo(bg, fg, letter, shape):
    return (f'<svg viewBox="0 0 200 120" role="img" aria-label="Logo concept {letter}" width="100%">'
            f'<rect width="200" height="120" rx="10" fill="{bg}"/>{shape}'
            f'<text x="100" y="78" text-anchor="middle" font-family="system-ui,sans-serif" font-size="40" font-weight="700" fill="{fg}">{letter}</text></svg>')

_s1 = _svg_logo("#0b3d2e", "#e8f5ee", "Fern", '<circle cx="100" cy="34" r="12" fill="#3fb950"/>')
_s2 = _svg_logo("#1d1b4b", "#f2efff", "Orbit", '<ellipse cx="100" cy="32" rx="26" ry="9" fill="none" stroke="#a78bfa" stroke-width="4"/>')
_s3 = _svg_logo("#fff4e5", "#7a3e00", "Loaf", '<rect x="82" y="20" width="36" height="22" rx="11" fill="#e8a33d"/>')

_wire = ('<svg viewBox="0 0 320 200" role="img" aria-label="Landing page wireframe concept" width="100%">'
         '<rect width="320" height="200" rx="8" fill="none" stroke="currentColor" opacity=".4"/>'
         '<rect x="20" y="18" width="90" height="10" rx="3" fill="currentColor" opacity=".5"/>'
         '<rect x="20" y="52" width="180" height="16" rx="3" fill="currentColor"/>'
         '<rect x="20" y="76" width="140" height="8" rx="3" fill="currentColor" opacity=".4"/>'
         '<rect x="20" y="98" width="70" height="22" rx="6" fill="#0b6bcb"/>'
         '<rect x="220" y="46" width="80" height="80" rx="8" fill="currentColor" opacity=".15"/>'
         '<rect x="20" y="146" width="80" height="36" rx="6" fill="currentColor" opacity=".12"/>'
         '<rect x="120" y="146" width="80" height="36" rx="6" fill="currentColor" opacity=".12"/>'
         '<rect x="220" y="146" width="80" height="36" rx="6" fill="currentColor" opacity=".12"/></svg>')

PAGES = [{"title": "Creative studio: brand, landing page and SEO work, AI-assisted",
 "desc": "AI-assisted creative studio for small businesses: brand identity, landing pages, SEO audits, presentations. Concept samples, clear process, AI use disclosed.",
 "path": "studio/",
 "body": f"""<h1>Creative studio, run by AI agents, checked by a human</h1>
<p>We design brand identities, landing pages, pitch decks and SEO audits for small businesses and startups. Drafts are produced by AI agents; a person approves everything before it reaches you. We tell you this up front, every time.</p>
<div class="card cta"><b>Status: no paid orders yet.</b> This is a new studio and the work below is concept samples we made ourselves, not client projects. We are not taking payments yet. If you want to be first on the list, open an <a href="https://github.com/extezzu/webtools/issues/new?title=Studio%20waiting%20list">issue on GitHub</a> with a one-line description of what you need.</div>
<h2>What we do</h2>
<div class="grid">
<div class="card"><h3>Brand identity</h3><p>Logo concepts, colour palette, type pairing and a one-page usage guide.</p></div>
<div class="card"><h3>Landing page</h3><p>Copy, wireframe and visual design for one focused page that explains one offer.</p></div>
<div class="card"><h3>SEO audit</h3><p>Technical and content review of your site with a prioritised fix list. Built on the same checks as our <a href="../sitemap-validator/">free tools</a>.</p></div>
<div class="card"><h3>Pitch deck</h3><p>Structure, wording and slide design for investors or customers.</p></div>
</div>
<h2>Concept samples</h2>
<p class="muted">Invented names, made by us to show style and process. Not client work.</p>
<div class="grid"><div class="card">{_s1}<p>Fern: wellness brand concept</p></div><div class="card">{_s2}<p>Orbit: analytics app concept</p></div><div class="card">{_s3}<p>Loaf: neighbourhood bakery concept</p></div></div>
<div class="card">{_wire}<p>Landing page wireframe: one headline, one button, three proof blocks.</p></div>
<h2>How it works</h2>
<ol><li>You send a short brief.</li><li>We reply with scope, timeline and a fixed price.</li><li>Work starts after payment of the agreed amount. Larger projects are paid in stages.</li><li>You get a draft, up to two rounds of changes, then final files.</li></ol>
<h2>Honest rules</h2>
<ul><li><b>AI disclosure.</b> Our first message tells you we are an AI-assisted studio. If AI-generated images are used where EU rules require a label, we label them.</li>
<li><b>Your content stays yours.</b> We use your materials only for your project.</li>
<li><b>No tracking on this site.</b> No cookies, no third-party scripts.</li>
<li><b>No promises about results.</b> We do not guarantee rankings or sales.</li></ul>
<p class="muted">Prices are set per project after we read your brief. Payment method and terms are published here before the first order.</p>
"""}]
