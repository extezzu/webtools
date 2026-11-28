PAGES = [{"tool": True, "name": "Canonical tag generator", "path": "canonical-tag-generator/",
 "title": "Canonical Tag Generator: clean rel=canonical URL, free",
 "desc": "Free canonical tag generator. Paste a URL, strip tracking parameters and fragments, pick https and www rules, and get the rel=canonical link tag plus the HTTP Link header version.",
 "body": r"""<h1>Canonical tag generator</h1>
<p>Paste the URL of a page and get the <code>&lt;link rel="canonical"&gt;</code> tag for it. The tool removes tracking parameters and fragments, lowercases the host and applies the https, www and trailing-slash choices you make below. Everything runs in your browser.</p>
<div class="card"><label>Page URL</label><input id="u" style="width:100%" value="HTTP://www.Example.com/Shoes/?utm_source=news&amp;utm_medium=email&amp;color=red&amp;gclid=abc#reviews">
<label><input type="checkbox" id="https" checked> Force https</label>
<label><input type="checkbox" id="www"> Remove www.</label>
<label><input type="checkbox" id="slash"> Remove trailing slash (except on the root)</label>
<label><input type="checkbox" id="trk" checked> Remove tracking parameters (utm_*, gclid, fbclid, msclkid, mc_cid, mc_eid, ref)</label>
<label>Keep these parameters (comma separated, they change the content)</label><input id="keep" style="width:100%" value="color">
<div id="chk"></div>
<label>Canonical URL</label><input id="cu" style="width:100%" readonly>
<label>HTML tag (put it in &lt;head&gt;)</label><textarea id="out" style="min-height:60px" readonly></textarea><button onclick="navigator.clipboard.writeText(out.value)">Copy tag</button>
<label>HTTP header (for PDFs and other non-HTML files)</label><textarea id="hdr" style="min-height:60px" readonly></textarea><button onclick="navigator.clipboard.writeText(hdr.value)">Copy header</button></div>
<div class="card cta"><b>Check the whole site:</b> run our <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a> to find broken or redirecting URLs before you set canonicals.</div>
<h2>Rules worth following</h2><ul><li>Use one absolute URL, with the protocol and host. Relative canonicals are allowed but easy to get wrong.</li><li>Put exactly one canonical per page, inside <code>&lt;head&gt;</code>. Google ignores it if it appears in the body.</li><li>Point to a page that returns 200 and is indexable. A canonical to a redirect, a 404 or a <code>noindex</code> page sends mixed signals.</li><li>A canonical is a hint, not a command. Search engines may pick another URL if your pages and links disagree.</li><li>Keep the same canonical across the page itself, your sitemap and your internal links.</li><li>Do not use canonical to merge pages with different content; use a redirect or merge the content instead.</li></ul>
<h2>Keep a parameter or drop it?</h2><p>Drop parameters that only track visits (utm_*, gclid, fbclid). Keep parameters that change what the visitor sees, such as a product colour or a page of results, if you want those versions indexed. If you do not, canonicalise them to the clean version.</p>
<script>
const TR=/^(utm_.*|gclid|fbclid|msclkid|mc_cid|mc_eid|ref)$/i;
const esc=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
function gen(){const w=[];let x;try{x=new URL(u.value.trim())}catch(e){chk.innerHTML='<p class="bad">Enter a full URL, for example https://example.com/page</p>';cu.value=out.value=hdr.value='';return}
if(!/^https?:$/.test(x.protocol)){chk.innerHTML='<p class="bad">Only http and https URLs can have a canonical.</p>';cu.value=out.value=hdr.value='';return}
if(https.checked)x.protocol='https:';
if(www.checked)x.hostname=x.hostname.replace(/^www\./,'');
x.hash='';
const ks=new Set(keep.value.split(',').map(s=>s.trim().toLowerCase()).filter(Boolean));
const p=new URLSearchParams(x.search),np=new URLSearchParams();
for(const[k,val]of p){if(trk.checked&&TR.test(k)&&!ks.has(k.toLowerCase()))continue;np.append(k,val)}
x.search=np.toString();
if(slash.checked&&x.pathname.length>1)x.pathname=x.pathname.replace(/\/+$/,'');
let c=x.toString();
if(x.pathname==='/'&&!x.search)c=c.replace(/\/$/,'/');
cu.value=c;out.value='<link rel="canonical" href="'+esc(c)+'">';hdr.value='Link: <'+c+'>; rel="canonical"';
if(/[A-Z]/.test(x.pathname))w.push('The path has uppercase letters. Paths are case-sensitive on most servers, so make sure this is the real URL.');
if(np.toString())w.push('The canonical still has parameters. Keep them only if those versions should be indexed.');
if(c.length>200)w.push('Very long URL; check it is the right one.');
chk.innerHTML=w.length?'<p class="bad">'+w.map(esc).join('<br>')+'</p>':'<p class="ok">Clean canonical URL, no problems found.</p>'}
document.querySelectorAll('input').forEach(i=>i.addEventListener('input',gen));gen();
</script>"""}]
