def art(title, desc, path):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "datePublished": "2026-12-04", "author": {"@type": "Organization", "name": "SiteCheck Tools"},
            "mainEntityOfPage": "https://extezzu.github.io/webtools/" + path}
t = "Noindex vs robots.txt Disallow: which one removes a page from Google?"
d = "The difference between noindex and a robots.txt Disallow rule, why combining them backfires, and the right way to keep a page out of Google search results."
p = "guides/noindex-vs-robots-txt/"
PAGES = [{"path": p, "title": t, "desc": d, "schema": art(t, d, p), "body": """<h1>Noindex vs robots.txt Disallow</h1>
<p>Both look like "hide this page from Google", but they do different jobs, and using the wrong one is a classic SEO mistake.</p>
<h2>What each one does</h2>
<ul><li><b>robots.txt <code>Disallow</code></b> tells crawlers <i>not to fetch</i> a URL. The page can still appear in search results as a bare URL (no description) if other sites link to it.</li>
<li><b><code>noindex</code></b> (meta robots tag or <code>X-Robots-Tag</code> header) tells search engines <i>not to show</i> the page. To see it, the crawler must be allowed to fetch the page.</li></ul>
<h2>Why combining them backfires</h2>
<p>If a page is blocked in robots.txt, Google cannot read the <code>noindex</code> tag on it. The URL may stay in the index. To remove a page, allow crawling and serve <code>noindex</code> until it drops out; only after that, if you like, block it.</p>
<h2>Which one should I use?</h2>
<table><tr><th>Goal</th><th>Use</th></tr>
<tr><td>Keep a page out of search results</td><td><code>noindex</code> (page must stay crawlable)</td></tr>
<tr><td>Save crawl budget on endless filter or search URLs</td><td>robots.txt <code>Disallow</code></td></tr>
<tr><td>Keep a PDF or image out of results</td><td><code>X-Robots-Tag: noindex</code> header</td></tr>
<tr><td>Protect private data</td><td>Authentication. Neither robots.txt nor noindex is security.</td></tr>
<tr><td>Page was removed for good</td><td>404 or 410</td></tr></table>
<h2>Check your own site</h2>
<ol><li>Test a URL against your robots.txt with the <a href="../../robots-txt-tester/">robots.txt tester</a>.</li>
<li>Build the right directive with the <a href="../../robots-meta-tag-generator/">robots meta tag generator</a>.</li>
<li>Find pages that are in your sitemap but noindexed or blocked: run the <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a>, which checks every URL's status, redirects, noindex and canonical.</li></ol>
<h2>Common mistakes</h2><ul><li>A staging <code>noindex</code> or <code>Disallow: /</code> that ships to production and removes the whole site.</li><li>Listing noindexed URLs in the sitemap: it sends mixed signals.</li><li>Using <code>noindex</code> in robots.txt: Google stopped supporting that in 2019.</li></ul>"""}]
