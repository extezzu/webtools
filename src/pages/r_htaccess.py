PAGES = [{"tool": True, "name": ".htaccess redirect tester", "path": "htaccess-redirect-tester/",
 "title": ".htaccess Redirect Tester: test Redirect, RedirectMatch and RewriteRule (free)",
 "desc": "Free .htaccess redirect tester. Paste your Redirect, RedirectMatch and RewriteRule lines, enter a URL, and see which rule fires, the status code and the full redirect chain. Runs in your browser.",
 "body": r"""<h1>.htaccess redirect tester</h1>
<p>Paste your redirect rules, enter a path or URL, and see which rule matches first, the status code and the whole chain of hops, including loops. Supported: <code>Redirect</code>, <code>RedirectMatch</code> and <code>RewriteRule</code> with an <code>R</code> flag. Nothing is uploaded and the tool never requests your site. To write rules from scratch use the <a href="../301-redirect-generator/">301 redirect generator</a>; to check what a live URL really returns see the <a href="../http-status-code-lookup/">HTTP status codes reference</a>.</p>
<div class="card"><label>Rules</label><textarea id="r" style="min-height:170px">Redirect 301 /old-page /new-page
Redirect gone /retired
RedirectMatch 301 ^/blog/(\d{4})/(.*)$ /articles/$2
RewriteRule ^news/(.*)$ /blog/$1 [R=302,L]
RewriteRule ^shop$ /store [R=301,NC,L]</textarea>
<label>Path or URL to test</label><input id="u" value="/blog/2024/hello">
<button onclick="run()">Test</button><div id="msg"></div></div>
<h2>How matching works here</h2><ul><li>Rules are tried top to bottom and the first match wins, then the result is tested again as the next hop (up to 10 hops).</li><li><code>Redirect</code> matches a path prefix and appends the rest of the path to the target.</li><li><code>RedirectMatch</code> and <code>RewriteRule</code> use regular expressions; <code>$1</code>-<code>$9</code> are filled from capture groups. In a per-directory <code>.htaccess</code>, <code>RewriteRule</code> patterns are matched against the path without the leading slash.</li><li><code>RewriteCond</code> lines are not evaluated: the tool warns and treats the rule as if its conditions were true.</li><li>A <code>RewriteRule</code> without the <code>R</code> flag is an internal rewrite, not a redirect, and ends the test.</li><li>Apache's regex dialect is PCRE; JavaScript differs on rare features, so confirm important rules on a staging server.</li></ul>
<script>
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const ST={permanent:301,temp:302,seeother:303,gone:410};
function parse(txt,warn){const rules=[];txt.split('\n').forEach((raw,i)=>{const l=raw.trim();if(!l||l[0]==='#')return;const p=l.split(/\s+/);const d=p[0].toLowerCase();
if(d==='redirect'||d==='redirectmatch'){let a=p.slice(1),code=302,gone=false;if(a.length&&(/^\d{3}$/.test(a[0])||ST[a[0].toLowerCase()])){const s=a.shift();code=ST[s.toLowerCase()]||+s;if(code===410)gone=true}
const need=gone?1:2;if(a.length<need){warn.push('Line '+(i+1)+': not enough arguments.');return}
rules.push({line:i+1,kind:d==='redirect'?'prefix':'regex',pat:a[0],to:a[1]||'',code:code,gone:gone,nc:false,raw:l})}
else if(d==='rewriterule'){if(p.length<3){warn.push('Line '+(i+1)+': not enough arguments.');return}
const fl=(p[3]||'').replace(/^\[|\]$/g,'').split(',').map(x=>x.trim().toLowerCase());let code=null;
fl.forEach(f=>{if(f==='r')code=302;else if(f.startsWith('r='))code=ST[f.slice(2)]||+f.slice(2);else if(f==='g')code=410});
rules.push({line:i+1,kind:'rewrite',pat:p[1],to:p[2],code:code,gone:code===410||fl.includes('g'),nc:fl.includes('nc'),raw:l})}
else if(d==='rewritecond'){warn.push('Line '+(i+1)+': RewriteCond is not evaluated; the next RewriteRule is tested as if the condition is true.')}
else if(d==='rewriteengine'||d==='rewritebase'||d==='options'||d==='<ifmodule'||d==='</ifmodule>'){}
else warn.push('Line '+(i+1)+': directive "'+p[0]+'" is not supported and was ignored.')});return rules}
function fill(t,m){return t.replace(/\$(\d)/g,(x,n)=>m&&m[+n]!==undefined?m[+n]:'')}
function step(rules,path){for(const r of rules){try{
if(r.kind==='prefix'){if(path===r.pat||path.startsWith(r.pat.replace(/\/$/,'')+'/')){const rest=path.slice(r.pat.length);return{r:r,to:r.gone?'':r.to.replace(/\/$/,'')+rest}}}
else{const subj=r.kind==='rewrite'?path.replace(/^\//,''):path;const m=new RegExp(r.pat,r.nc?'i':'').exec(subj);if(m){if(r.kind==='rewrite'&&r.code===null&&!r.gone)return{r:r,to:fill(r.to,m),internal:true};return{r:r,to:r.gone?'':fill(r.to,m)}}}
}catch(e){return{err:'Invalid pattern on line '+r.line+': '+e.message}}}return null}
function run(){const warn=[],rules=parse(r.value,warn);let v=u.value.trim(),host='';
try{if(/^https?:\/\//i.test(v)){const x=new URL(v);host=x.origin;v=x.pathname+x.search}}catch(e){}
if(!v){msg.innerHTML='<p class="bad">Enter a path or URL.</p>';return}if(v[0]!=='/')v='/'+v;
let out='',cur=v,seen=[],n=0;
while(n<10){const s=step(rules,cur.split('?')[0]);if(!s){out+='<li>'+esc(cur)+' <b>no rule matches</b> (final: served normally, 200 if the file exists)</li>';break}
if(s.err){out+='<li class="bad">'+esc(s.err)+'</li>';break}
if(s.internal){out+='<li>'+esc(cur)+' internal rewrite to <code>'+esc(s.to)+'</code> (line '+s.r.line+'); not a redirect</li>';break}
if(s.r.gone){out+='<li>'+esc(cur)+' <b>410 Gone</b> (line '+s.r.line+')</li>';break}
const code=s.r.code||302;const next=s.to;out+='<li>'+esc(cur)+' <b>'+code+'</b> &rarr; <code>'+esc(next)+'</code> (line '+s.r.line+')</li>';
if(/^https?:\/\//i.test(next)){let same=false;try{same=host&&new URL(next).origin===host}catch(e){}if(!same){out+='<li>External target, chain ends here.</li>';break}cur=new URL(next).pathname}else cur=next[0]==='/'?next:'/'+next;
if(seen.includes(cur)){out+='<li class="bad"><b>Redirect loop</b> back to '+esc(cur)+'</li>';break}seen.push(cur);n++;
if(n===10)out+='<li class="warn">Stopped after 10 hops.</li>'}
const hops=(out.match(/<b>\d{3}/g)||[]).length;
msg.innerHTML='<ol>'+out+'</ol>'+(hops>1?'<p class="warn">'+hops+' redirects in a row: point the first rule straight at the final URL to save crawl budget.</p>':'')+(warn.length?'<ul>'+warn.map(x=>'<li class="warn">'+esc(x)+'</li>').join('')+'</ul>':'')}
run();
</script>"""}]
