CODES = [
(200,"OK","Success","The request worked and the response has the content.","Nothing to fix. For SEO this is the status every indexable page should return."),
(201,"Created","Success","A new resource was created, usually after a POST or PUT.","Return a Location header that points to the new resource."),
(204,"No Content","Success","The request worked and there is no body to return.","Common for DELETE and for API calls that only save data."),
(206,"Partial Content","Success","Only part of the file was sent because a Range was requested.","Used for video and PDF streaming; crawlers rarely care."),
(301,"Moved Permanently","Redirect","The URL has moved for good. Clients and search engines should use the new URL.","Use it for permanent moves such as http to https or a renamed page. Ranking signals pass to the new URL."),
(302,"Found","Redirect","A temporary redirect. The old URL is still the main one.","Use for short-lived moves. For a permanent move use 301 instead."),
(303,"See Other","Redirect","Redirect to another URL that must be fetched with GET, often after a form POST.","Treated like a temporary redirect."),
(304,"Not Modified","Redirect","The cached copy is still valid, so no body is sent.","Comes from ETag or Last-Modified checks. It is normal and good for speed."),
(307,"Temporary Redirect","Redirect","A temporary redirect that keeps the HTTP method (a POST stays a POST).","Use when the method must not change. Often sent for HSTS upgrades."),
(308,"Permanent Redirect","Redirect","A permanent redirect that keeps the HTTP method.","Like 301 but safe for POST and PUT requests."),
(400,"Bad Request","Client error","The server could not understand the request because it is malformed.","Check the URL, headers, cookies size and request body."),
(401,"Unauthorized","Client error","Authentication is missing or wrong.","Send valid credentials. Search engines cannot crawl pages that answer 401."),
(403,"Forbidden","Client error","The server understood the request but refuses it.","Check file permissions, firewall and bot-blocking rules. A 403 for Googlebot keeps the page out of the index."),
(404,"Not Found","Client error","The server has no page at this URL.","Fix the link or redirect it to the best matching page. Keep 404 for pages that are really gone."),
(405,"Method Not Allowed","Client error","The URL exists but does not accept this HTTP method.","Check the Allow header to see which methods are accepted."),
(408,"Request Timeout","Client error","The server gave up waiting for the request.","Often a slow connection or a proxy limit; retry the request."),
(410,"Gone","Client error","The page is gone for good and will not come back.","Use it to tell search engines to drop a removed page a little faster than 404."),
(429,"Too Many Requests","Client error","Too many requests were sent in a short time (rate limit).","Slow down and respect the Retry-After header."),
(451,"Unavailable For Legal Reasons","Client error","Access is blocked because of a legal demand.","Nothing to fix on your side unless the block is a mistake."),
(500,"Internal Server Error","Server error","A generic failure on the server.","Read the server error log. Usually a code bug or a bad config."),
(501,"Not Implemented","Server error","The server does not support the request method or feature.","Treated as a server error by crawlers."),
(502,"Bad Gateway","Server error","A gateway or proxy got an invalid answer from the upstream server.","Check that the upstream app is running and that the proxy settings are right."),
(503,"Service Unavailable","Server error","The server is overloaded or down for maintenance.","Add a Retry-After header. Googlebot treats 503 as temporary and will retry."),
(504,"Gateway Timeout","Server error","A gateway or proxy waited too long for the upstream server.","Speed up the slow backend or raise the proxy timeout."),
]
import json as _j
rows = "".join(f'<tr data-q="{c} {n} {k} {d}".lower()><td><b>{c}</b></td><td>{n}</td><td>{k}</td><td>{d}<br><small>{f}</small></td></tr>'.replace('data-q="'+f'{c} {n} {k} {d}'+'".lower()', 'data-q="'+f'{c} {n} {k} {d}'.lower()+'"') for c,n,k,d,f in CODES)
faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":f"What does HTTP {c} {n} mean?","acceptedAnswer":{"@type":"Answer","text":f"{d} {f}"}} for c,n,k,d,f in CODES if c in (301,302,403,404,410,500,503)]}
PAGES = [{"tool": True, "name": "HTTP status code lookup", "path": "http-status-code-lookup/",
 "title": "HTTP Status Code Lookup: meaning and SEO fix, free",
 "desc": "Free HTTP status code lookup. Search 200, 301, 302, 404, 410, 500, 503 and more: what each code means, what to do about it and how it affects SEO.",
 "schema": faq,
 "body": f"""<h1>HTTP status code lookup</h1>
<p>Type a code (for example 404) or a word (redirect, timeout) to see what the status means and what to do about it. Everything runs in your browser.</p>
<div class="card"><label>Search</label><input id="q" style="width:100%" placeholder="404, redirect, timeout..." autofocus></div>
<table id="t"><thead><tr><th>Code</th><th>Name</th><th>Class</th><th>Meaning and what to do</th></tr></thead><tbody>{rows}</tbody></table>
<p id="none" class="bad" style="display:none">No status code matches. Try a number such as 301 or a word such as gateway.</p>
<div class="card cta"><b>Find broken URLs across a whole site:</b> run our <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a> to see the status code of every URL in your sitemap.</div>
<h2>Which codes matter most for SEO</h2><ul><li><b>200</b> for every page you want indexed.</li><li><b>301</b> for permanent moves; avoid redirect chains of more than one hop.</li><li><b>404 or 410</b> for removed pages; do not return 200 with a "not found" message (a soft 404).</li><li><b>503</b> with Retry-After for short maintenance; long 5xx errors make crawlers visit less.</li></ul>
<script>
const rs=[...document.querySelectorAll('#t tbody tr')];
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();let n=0;rs.forEach(r=>{{const s=!v||r.dataset.q.includes(v);r.style.display=s?'':'none';if(s)n++}});none.style.display=n?'none':''}});
</script>"""}]
