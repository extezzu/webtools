PAGES = [{"canonical": "http-status-code-lookup/", "tool": True, "name": "HTTP status codes reference", "path": "http-status-codes/",
 "title": "HTTP Status Codes List with SEO Meaning: 200, 301, 404, 410, 503 (searchable)",
 "desc": "Searchable list of HTTP status codes with plain explanations and what each means for SEO and crawling: 200, 301, 302, 304, 404, 410, 429, 500, 503 and more.",
 "body": r"""<h1>HTTP status codes reference</h1>
<p>Search by code or keyword. Each entry says what the code means and how search engines usually treat it.</p>
<div class="card"><input id="q" placeholder="Type a code or word, e.g. 404, redirect, cache" autofocus><div id="list"></div></div>
<div class="card cta"><b>Want the status of every URL in your sitemap?</b> <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a> requests each URL and reports status codes, redirects and noindex.</div>
<script>
const D=[
[200,'OK','Request succeeded.','Normal. The page can be indexed.'],
[201,'Created','A new resource was created (typical for APIs).','Not used for pages.'],
[204,'No Content','Success with an empty body.','No content to index.'],
[206,'Partial Content','Range request answered with part of the file.','Used for video and PDF streaming; crawlers rarely care.'],
[301,'Moved Permanently','The resource has a new permanent URL.','Passes signals to the new URL; use for site moves and URL changes.'],
[302,'Found','Temporary redirect.','Google may keep the old URL indexed; use only for short-term moves.'],
[303,'See Other','Redirect to another URL with GET, often after a form POST.','Treated like a temporary redirect.'],
[304,'Not Modified','Cached copy is still valid (conditional request).','Saves crawl budget; good to support with ETag or Last-Modified.'],
[307,'Temporary Redirect','Temporary redirect that keeps the HTTP method.','Treated like 302.'],
[308,'Permanent Redirect','Permanent redirect that keeps the HTTP method.','Treated like 301.'],
[400,'Bad Request','The server could not understand the request.','Not indexed; check malformed URLs or headers.'],
[401,'Unauthorized','Authentication required.','Crawlers cannot access it; pages are dropped from the index over time.'],
[403,'Forbidden','Server refuses the request.','Not indexed. Blocking Googlebot by firewall or WAF causes this.'],
[404,'Not Found','No page at this URL.','Removed from the index over time; fine for pages that really do not exist. Fix broken internal links.'],
[405,'Method Not Allowed','HTTP method not supported for this URL.','Seen when a crawler hits an endpoint that only accepts POST.'],
[408,'Request Timeout','Server gave up waiting for the request.','Repeated timeouts can reduce crawling.'],
[410,'Gone','The page was removed on purpose and will not return.','Drops from the index slightly faster than 404.'],
[429,'Too Many Requests','Rate limit hit.','Crawlers slow down. Send Retry-After. Do not rate-limit Googlebot too hard.'],
[451,'Unavailable For Legal Reasons','Blocked for legal reasons.','Not indexed in the affected region.'],
[500,'Internal Server Error','Generic server failure.','Persistent 5xx errors make Google crawl less and eventually drop URLs.'],
[501,'Not Implemented','Server does not support the request.','Treated as a server error.'],
[502,'Bad Gateway','Upstream server returned an invalid response.','Typical with proxy or CDN problems; a server error for crawlers.'],
[503,'Service Unavailable','Server temporarily down or overloaded.','Use for maintenance with Retry-After: crawlers come back and keep the page indexed for a while.'],
[504,'Gateway Timeout','Upstream server timed out.','Server error for crawlers.']];
function show(){const t=q.value.trim().toLowerCase();list.innerHTML='<table><tr><th>Code</th><th>Name</th><th>Meaning</th><th>SEO impact</th></tr>'+D.filter(r=>!t||(r[0]+' '+r[1]+' '+r[2]+' '+r[3]).toLowerCase().includes(t)).map(r=>`<tr><td><b>${r[0]}</b></td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join('')+'</table>'}
q.addEventListener('input',show);show();
</script>
<h2>Quick rules</h2><ul><li>Moved a page for good: 301 to the closest equivalent. Test the rules with our <a href="../301-redirect-generator/">301 redirect generator</a>.</li><li>Removed a page for good: 404 or 410, not a redirect to the home page.</li><li>Planned downtime: 503 with Retry-After, never 200 with an error message.</li><li>Pages that look like errors but return 200 are "soft 404s" and waste crawl budget.</li></ul>"""}]
