PAGES = [{"tool": True, "name": "Noindex checker: meta robots & X-Robots-Tag", "path": "noindex-checker/",
 "title": "Noindex Checker: Is My Page Blocked? Meta Robots & X-Robots-Tag Test (free)",
 "desc": "Free noindex checker. Paste a page's HTML and HTTP response headers to see if meta robots or X-Robots-Tag blocks indexing, following or snippets, and spot conflicting directives. Runs in your browser.",
 "body": r"""<h1>Noindex checker: meta robots &amp; X-Robots-Tag</h1>
<p>Is your page accidentally set to <code>noindex</code>? Paste the HTTP response headers (from <code>curl -I</code> or browser DevTools, Network tab) and the page HTML. The tool reads every robots directive and tells you what search engines will do. Nothing is uploaded.</p>
<div class="card">
<label>HTTP response headers (optional)</label><textarea id="hd" style="min-height:110px" placeholder="HTTP/2 200&#10;content-type: text/html&#10;x-robots-tag: noindex, nofollow"></textarea>
<label>Page HTML (optional, the head is enough)</label><textarea id="ht" style="min-height:160px" placeholder="&lt;meta name=&quot;robots&quot; content=&quot;noindex&quot;&gt;"></textarea>
<div id="res"></div></div>
<div class="card cta"><b>Check a whole sitemap at once:</b> our <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a> tests every URL for status codes, redirects and noindex.</div>
<h2>How to read the result</h2><ul><li>If any source says <code>noindex</code>, the page is dropped from Google, even when another source says <code>index</code>. The most restrictive directive wins.</li><li>Bot-specific tags (<code>googlebot</code>) apply on top of the general <code>robots</code> tag for that bot.</li><li><code>noindex</code> needs the page to be crawlable. If robots.txt blocks it, the tag is never seen; test with the <a href="../robots-txt-tester/">robots.txt tester</a>.</li><li>Need to write the tags? Use the <a href="../robots-meta-tag-generator/">robots meta generator</a>. For other head tags use the <a href="../html-head-seo-checker/">HTML head SEO checker</a>.</li></ul>
<script>
const BAD=['noindex','none','nofollow','nosnippet','noarchive','noimageindex','unavailable_after'];
function parse(v){return v.toLowerCase().split(',').map(s=>s.trim()).filter(Boolean)}
function run(){
const src=[];
hd.value.split(/\r?\n/).forEach(l=>{const m=l.match(/^\s*x-robots-tag\s*:\s*(.*)$/i);if(m){let v=m[1],bot='all';const b=v.match(/^\s*(googlebot|googlebot-news|bingbot|[a-z0-9-]+)\s*:\s*(.*)$/i);if(b&&!/^(noindex|nofollow|none|all|noarchive|nosnippet|noimageindex|max-[a-z-]+|unavailable_after|indexifembedded|notranslate)$/i.test(b[1])){bot=b[1].toLowerCase();v=b[2]}src.push({from:'X-Robots-Tag header',bot,d:parse(v)})}});
if(ht.value.trim()){const doc=new DOMParser().parseFromString(ht.value,'text/html');doc.querySelectorAll('meta[name]').forEach(m=>{const n=m.getAttribute('name').toLowerCase();if(n=='robots'||/bot$/.test(n)&&n!='viewport')src.push({from:'meta '+n,bot:n=='robots'?'all':n,d:parse(m.getAttribute('content')||'')})})}
if(!src.length){res.innerHTML='<p class="muted">No robots directives found yet. Without any, the page is indexable and links are followed.</p>';return}
const all=src.flatMap(s=>s.d);const has=x=>all.includes(x);
const out=[];
const noidx=has('noindex')||has('none');const nofol=has('nofollow')||has('none');
out.push(noidx?'<p class="bad"><b>Not indexable:</b> noindex found. Google will drop this page.</p>':'<p class="ok"><b>Indexable:</b> no noindex directive found.</p>');
out.push(nofol?'<p class="bad"><b>Links not followed:</b> nofollow found for this page.</p>':'<p class="ok"><b>Links followed:</b> no nofollow found.</p>');
const w=[];
if(all.includes('index')&&noidx)w.push('Conflict: both index and noindex are present. The restrictive one (noindex) wins.');
if(all.includes('follow')&&nofol)w.push('Conflict: both follow and nofollow are present. nofollow wins.');
if(has('nosnippet')&&all.some(x=>/^max-snippet/.test(x)))w.push('nosnippet overrides max-snippet.');
if(noidx&&all.some(x=>/^(max-|nosnippet|noarchive)/.test(x)))w.push('Snippet and archive directives have no effect on a noindexed page.');
if(src.filter(s=>s.from=='meta robots').length>1)w.push('More than one meta robots tag. Merge them into one to avoid surprises.');
if(has('unavailable_after'))w.push('unavailable_after: the page drops out of the index after the given date.');
const unk=all.filter(x=>!/^(index|noindex|follow|nofollow|none|all|noarchive|nosnippet|noimageindex|notranslate|indexifembedded|max-snippet:-?\d+|max-image-preview:(none|standard|large)|max-video-preview:-?\d+|unavailable_after.*)$/.test(x));
if(unk.length)w.push('Unknown or malformed directive: '+unk.map(x=>x.replace(/</g,'&lt;')).join(', '));
if(w.length)out.push('<p class="bad">'+w.join('<br>')+'</p>');
let t='<table><tr><th>Source</th><th>Applies to</th><th>Directives</th></tr>';
src.forEach(s=>{t+='<tr><td>'+s.from+'</td><td>'+s.bot+'</td><td><code>'+(s.d.join(', ')||'(empty)').replace(/</g,'&lt;')+'</code></td></tr>'});
out.push(t+'</table>');res.innerHTML=out.join('')}
[hd,ht].forEach(e=>e.addEventListener('input',run));run();
</script>"""}]
