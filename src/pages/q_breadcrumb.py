PAGES = [{"tool": True, "name": "Breadcrumb schema generator", "path": "breadcrumb-schema-generator/",
 "title": "Breadcrumb Schema Generator: BreadcrumbList JSON-LD + HTML Trail (free)",
 "desc": "Free BreadcrumbList JSON-LD generator. Enter one breadcrumb per line (name and URL), get valid schema.org markup plus a matching visible HTML breadcrumb. Runs in your browser.",
 "body": r"""<h1>Breadcrumb schema generator (BreadcrumbList JSON-LD)</h1>
<p>Enter your breadcrumb trail, one level per line as <code>Name | URL</code>, from the home page down to the current page. The tool outputs a <code>BreadcrumbList</code> JSON-LD block for the page head and a matching visible HTML trail. Nothing is uploaded. For other types (Article, Product, FAQ) see the <a href="../json-ld-schema-generator/">JSON-LD schema generator</a> and the <a href="../faq-schema-generator/">FAQ schema generator</a>.</p>
<div class="card"><label>Trail (Name | URL, one per line)</label><textarea id="t" style="min-height:140px">Home | https://example.com/
Blog | https://example.com/blog/
Security headers | https://example.com/blog/security-headers</textarea>
<button onclick="run()">Generate</button><div id="msg"></div>
<label>JSON-LD (paste into &lt;head&gt;)</label><textarea id="j" readonly style="min-height:200px"></textarea>
<button onclick="navigator.clipboard&&navigator.clipboard.writeText(j.value)">Copy JSON-LD</button>
<label>Visible HTML trail</label><textarea id="o" readonly style="min-height:90px"></textarea></div>
<h2>Rules that matter</h2><ul><li>Positions start at 1 and go from the top level to the current page.</li><li>The last item (the current page) may omit the URL; this tool keeps it if you give one.</li><li>Use absolute URLs. Relative URLs are flagged.</li><li>The markup should match a breadcrumb trail that is visible on the page.</li><li>Test the result with Google's Rich Results Test; valid markup does not guarantee a rich result.</li></ul>
<script>
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
function run(){const rows=t.value.split('\n').map(s=>s.trim()).filter(Boolean).map(s=>{const i=s.lastIndexOf('|');return i<0?[s,'']:[s.slice(0,i).trim(),s.slice(i+1).trim()]});
const w=[];if(!rows.length){msg.innerHTML='<p class="bad">Add at least one line.</p>';j.value=o.value='';return}
rows.forEach((r,i)=>{if(!r[0])w.push('Line '+(i+1)+' has no name.');if(r[1]&&!/^https?:\/\//.test(r[1]))w.push('Line '+(i+1)+': URL is not absolute.');if(!r[1]&&i<rows.length-1)w.push('Line '+(i+1)+': URL is missing (only the last item may omit it).')});
const d={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":rows.map((r,i)=>{const e={"@type":"ListItem","position":i+1,"name":r[0]};if(r[1])e.item=r[1];return e})};
j.value='<script type="application/ld+json">\n'+JSON.stringify(d,null,2)+'\n<\/script>';
o.value='<nav aria-label="Breadcrumb"><ol>\n'+rows.map((r,i)=>i<rows.length-1&&r[1]?'  <li><a href="'+esc(r[1])+'">'+esc(r[0])+'</a></li>':'  <li aria-current="page">'+esc(r[0])+'</li>').join('\n')+'\n</ol></nav>';
msg.innerHTML=w.length?'<ul>'+w.map(x=>'<li class="warn">'+esc(x)+'</li>').join('')+'</ul>':'<p class="ok">No problems found.</p>'}
run();
</script>"""}]
