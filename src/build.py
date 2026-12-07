import json, os, sys, subprocess
def lastmod(srcfile):
    # date of the last commit that touched the page's source module
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", srcfile], capture_output=True, text=True,
                             cwd=os.path.dirname(os.path.abspath(srcfile))).stdout.strip()
        return out or "2026-11-22"
    except Exception:
        return "2026-11-22"
BASE = "https://extezzu.github.io/webtools/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
NAV = [("security-headers-generator/", "Security headers"), ("sitemap-validator/", "Sitemap validator"),
       ("robots-txt-tester/", "robots.txt tester"), ("open-graph-meta-tag-generator/", "Meta tags"), ("guides/export-app-store-reviews/", "App Store reviews")]

FOOT = 'Free, private tools: everything runs in your browser, nothing is uploaded. Need it for thousands of sites or on a schedule? See our cloud versions on <a href="https://apify.com/extezzu">Apify</a>. Source: <a href="https://github.com/extezzu/webtools">GitHub</a>.'

def page(path, title, desc, body, schema=None, lang="en", head="", footer=None, canonical=None):
    depth = path.count("/")
    rel = "../" * depth
    nav = "".join(f'<a href="{rel}{h}">{t}</a>' for h, t in NAV)
    sd = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{BASE}{canonical or path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="stylesheet" href="{rel}style.css">{head}{sd}</head><body>
<header><a href="{rel}">SiteCheck Tools</a><nav>{nav}</nav></header><main>{body}</main>
<footer>{footer or FOOT}</footer>
</body></html>"""
    p = os.path.join(OUT, path, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(html)
    return path

def tool_schema(name, desc, path):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc,
            "url": BASE + path, "applicationCategory": "DeveloperApplication", "operatingSystem": "Any",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}

SUB_URL = "https://rainboworlds-newsletter.beehiiv.com/subscribe"
SUB_PATHS = {"security-headers-generator/", "sitemap-validator/", "utm-link-builder/"}
def sub_block(path):
    if path not in SUB_PATHS and not path.startswith("guides/"):
        return ""
    slug = path.strip("/").replace("/", "_").replace("-", "_")
    return (f'<div class="card cta"><b>Free weekly AI prompts for work.</b> Three copy-paste prompts every Tuesday, five minutes to read. '
            f'<a href="{SUB_URL}?utm_source=webtools&amp;utm_medium=referral&amp;utm_campaign=newsletter_{slug}">Subscribe to AI at Work Weekly</a>.</div>')

pages = []
PAGE_LM = {}
canon_only = set()
for mod in sorted(os.listdir(os.path.join(os.path.dirname(__file__), "pages"))):
    ns = {}
    exec(open(os.path.join(os.path.dirname(__file__), "pages", mod)).read(), ns)
    for d in ns["PAGES"]:
        PAGE_LM[d["path"]] = lastmod(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages", mod))
        schema = d.get("schema") or (tool_schema(d["name"], d["desc"], d["path"]) if d.get("tool") else None)
        pages.append(page(d["path"], d["title"], d["desc"], d["body"] + sub_block(d["path"]), schema, d.get("lang","en"), d.get("head",""), d.get("footer"), d.get("canonical")))
    for d in ns["PAGES"]:
        if d.get("canonical"): canon_only.add(d["path"])
LM = PAGE_LM
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in pages:
        if p in canon_only: continue
        f.write(f"  <url><loc>{BASE}{p}</loc><lastmod>{LM[p]}</lastmod></url>\n")
    f.write("</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print(len(pages), "pages")
