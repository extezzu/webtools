PAGES = [{"tool": True, "name": "HTML head SEO checker", "path": "html-head-seo-checker/",
 "title": "HTML Head SEO Checker: Title, Meta, Canonical, Open Graph, Robots (free, paste HTML)",
 "desc": "Paste your page HTML and check the head section: title and description length, canonical, robots meta, viewport, lang, Open Graph and Twitter tags, H1 count and duplicate tags. Runs in your browser.",
 "body": r"""<h1>HTML head SEO checker</h1>
<p>Paste the HTML of a page (view source, copy, paste). The checker reads the head and basic body structure and lists what is missing or off. Nothing is uploaded: parsing happens in your browser with <code>DOMParser</code>. To write the tags, use the <a href="../open-graph-meta-tag-generator/">Open Graph generator</a>, <a href="../canonical-tag-generator/">canonical tag generator</a> or <a href="../robots-meta-tag-generator/">robots meta generator</a>.</p>
<div class="card"><label>Page HTML</label><textarea id="h" style="min-height:220px" placeholder="&lt;!doctype html&gt;&lt;html lang=&quot;en&quot;&gt;&lt;head&gt;..."></textarea>
<button onclick="run()">Check</button> <button onclick="h.value=SAMPLE;run()">Load example</button><div id="res"></div></div>
<h2>What is checked</h2><ul><li><b>Title:</b> present, one only, about 30 to 60 characters (longer titles are often truncated in results).</li><li><b>Meta description:</b> present, about 70 to 160 characters.</li><li><b>Canonical:</b> present, one only, absolute URL.</li><li><b>Robots meta:</b> flags <code>noindex</code> and <code>nofollow</code>.</li><li><b>Viewport, charset, lang:</b> basics for mobile and encoding.</li><li><b>Open Graph / Twitter:</b> og:title, og:description, og:image, og:url and twitter:card.</li><li><b>Headings:</b> exactly one H1 is the usual recommendation.</li></ul>
<p>Length limits are guidelines, not rules: search engines rewrite titles and snippets as they see fit.</p>
<script>
const SAMPLE='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Free robots.txt tester</title><meta name="description" content="Test robots.txt rules."><meta name="robots" content="noindex"><link rel="canonical" href="/robots-txt-tester/"><meta property="og:title" content="Robots.txt tester"></head><body><h1>Tester</h1><h1>Second</h1></body></html>';
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
function run(){const d=new DOMParser().parseFromString(h.value,'text/html'),r=[];
const add=(lvl,m)=>r.push([lvl,m]);
const meta=(a,v)=>[...d.querySelectorAll('meta['+a+'="'+v+'"]')];
const ti=d.querySelectorAll('head title');
if(!h.value.trim()){res.innerHTML='<p class="bad">Paste some HTML first.</p>';return}
if(!ti.length)add('bad','No &lt;title&gt; found.');else{const x=ti[0].textContent.trim();if(ti.length>1)add('bad','More than one title ('+ti.length+').');
if(!x)add('bad','Title is empty.');else if(x.length<30)add('warn','Title is short ('+x.length+' chars): '+esc(x));else if(x.length>60)add('warn','Title is long ('+x.length+' chars), may be truncated.');else add('ok','Title length is good ('+x.length+').')}
const md=meta('name','description');
if(!md.length)add('bad','No meta description.');else{if(md.length>1)add('warn','More than one meta description.');const x=(md[0].content||'').trim();
if(!x)add('bad','Meta description is empty.');else if(x.length<70)add('warn','Meta description is short ('+x.length+' chars).');else if(x.length>160)add('warn','Meta description is long ('+x.length+' chars).');else add('ok','Meta description length is good ('+x.length+').')}
const cn=d.querySelectorAll('link[rel~="canonical"]');
if(!cn.length)add('warn','No canonical link.');else{if(cn.length>1)add('bad','More than one canonical link.');const u=cn[0].getAttribute('href')||'';if(!/^https?:\/\//.test(u))add('warn','Canonical is not an absolute URL: '+esc(u));else add('ok','Canonical: '+esc(u))}
const rb=meta('name','robots').concat(meta('name','googlebot')).map(e=>(e.content||'').toLowerCase()).join(',');
if(/noindex/.test(rb))add('bad','Robots meta contains noindex: the page will not be indexed.');if(/nofollow/.test(rb))add('warn','Robots meta contains nofollow.');if(rb&&!/noindex|nofollow/.test(rb))add('ok','Robots meta: '+esc(rb));
if(!meta('name','viewport').length)add('warn','No viewport meta (mobile layout).');else add('ok','Viewport meta present.');
if(!d.querySelector('meta[charset],meta[http-equiv="Content-Type" i]'))add('warn','No charset declaration.');else add('ok','Charset declared.');
if(!d.documentElement.getAttribute('lang'))add('warn','No lang attribute on &lt;html&gt;.');else add('ok','lang="'+esc(d.documentElement.getAttribute('lang'))+'"');
['og:title','og:description','og:image','og:url'].forEach(p=>{if(!meta('property',p).length)add('warn','Missing '+p+'.');else add('ok',p+' present.')});
if(!meta('name','twitter:card').length)add('warn','Missing twitter:card.');else add('ok','twitter:card present.');
const h1=d.querySelectorAll('h1').length;if(h1==0)add('warn','No H1.');else if(h1>1)add('warn',h1+' H1 elements (one is the usual recommendation).');else add('ok','Exactly one H1.');
const c={bad:0,warn:0,ok:0};r.forEach(x=>c[x[0]]++);
res.innerHTML='<p><b>'+c.bad+'</b> problems, <b>'+c.warn+'</b> warnings, <b>'+c.ok+'</b> passed.</p><ul>'+r.sort((a,b)=>'bad warn ok'.indexOf(a[0])-'bad warn ok'.indexOf(b[0])).map(x=>'<li class="'+x[0]+'">'+x[1]+'</li>').join('')+'</ul>'}
</script>"""}]
