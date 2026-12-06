PAGES = [{"tool": True, "name": "CORS header tester", "path": "cors-header-tester/",
 "title": "CORS Header Tester: Check Access-Control-Allow-Origin Online (free)",
 "desc": "Free CORS header tester. Paste response headers to see why a browser blocks a request (origin mismatch, wildcard with credentials, missing preflight headers), or run a live check from your browser. Nothing is sent to us.",
 "body": r"""<h1>CORS header tester</h1>
<p>Browser says <i>"blocked by CORS policy"</i>? Paste the response headers from your server (the preflight <code>OPTIONS</code> response or the actual response) and describe the request. The tool explains which rule fails. Analysis runs locally in your browser.</p>
<div class="card">
<label>Request origin (the page making the call)</label><input id="origin" value="https://app.example.com">
<label>Method</label><select id="method"><option>GET</option><option>POST</option><option>PUT</option><option>PATCH</option><option>DELETE</option><option>HEAD</option></select>
<label>Custom request headers (comma separated, for example <code>Authorization, Content-Type: application/json</code>)</label><input id="rh" placeholder="Authorization, X-Api-Key">
<label><input type="checkbox" id="cred" style="width:auto"> Request sends credentials (cookies, <code>credentials: 'include'</code>)</label>
<label>Response headers</label><textarea id="in" style="min-height:160px" placeholder="Access-Control-Allow-Origin: https://app.example.com&#10;Access-Control-Allow-Methods: GET, POST&#10;Access-Control-Allow-Headers: Authorization, Content-Type&#10;Access-Control-Allow-Credentials: true&#10;Vary: Origin"></textarea>
<div id="msg"></div></div>
<div class="card"><b>Live check (optional).</b> Enter a URL; your browser sends the request straight to it from this page (origin <code id="me"></code>). The browser only reports allowed or blocked, not the reason, so use the paste check above for details. Only test URLs you are allowed to request.
<label>URL</label><input id="url" placeholder="https://api.example.com/data"><button id="go" type="button">Run live check</button><div id="live"></div>
<p class="muted">Get headers with <code>curl -i -X OPTIONS -H "Origin: https://app.example.com" -H "Access-Control-Request-Method: POST" https://api.example.com/data</code></p></div>
<div class="card cta"><b>Related:</b> <a href="../security-headers-generator/">security headers generator</a>, <a href="../http-status-code-lookup/">HTTP status code lookup</a>, <a href="../htaccess-redirect-tester/">.htaccess redirect tester</a>.</div>
<h2>How CORS checks work</h2>
<ul><li><b>Origin match.</b> <code>Access-Control-Allow-Origin</code> must be exactly the request origin (scheme, host and port) or <code>*</code>. Only one value is allowed; a comma list fails.</li>
<li><b>Credentials.</b> With cookies or HTTP auth, the server must send <code>Access-Control-Allow-Credentials: true</code> and a specific origin. <code>*</code> is rejected for credentialed requests, also in <code>Allow-Methods</code> and <code>Allow-Headers</code>.</li>
<li><b>Preflight.</b> Methods other than GET, HEAD and POST, or custom headers (including <code>Authorization</code> and JSON <code>Content-Type</code>), trigger an <code>OPTIONS</code> request first. The response must allow the method and each header and return a 2xx status.</li>
<li><b>Authorization header.</b> The <code>*</code> wildcard in <code>Allow-Headers</code> does not cover <code>Authorization</code>; list it explicitly.</li>
<li><b>Caching.</b> When the allowed origin varies per request, send <code>Vary: Origin</code> so caches do not serve one origin's answer to another. <code>Access-Control-Max-Age</code> is capped by browsers (Chrome 2 hours, Firefox 24 hours).</li>
<li><b>Reading headers.</b> JavaScript sees only safelisted response headers unless listed in <code>Access-Control-Expose-Headers</code>.</li></ul>
<script>
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
$('me').textContent=location.origin;
const SAFE=['accept','accept-language','content-language','content-type'];
function parse(t){const h={};t.split(/\r?\n/).forEach(l=>{const i=l.indexOf(':');if(i>0){const k=l.slice(0,i).trim().toLowerCase();h[k]=(h[k]?h[k]+', ':'')+l.slice(i+1).trim()}});return h}
const list=v=>(v||'').split(',').map(s=>s.trim().toLowerCase()).filter(Boolean);
function run(){
const raw=$('in').value;
if(!raw.trim()){$('msg').innerHTML='<p class="muted">Paste response headers to start.</p>';return}
const H=parse(raw),origin=$('origin').value.trim(),method=$('method').value,cred=$('cred').checked;
const rh=list($('rh').value).map(s=>{const i=s.indexOf(':');const n=(i>0?s.slice(0,i):s).trim(),v=i>0?s.slice(i+1).trim():'';return (n==='content-type'&&/application\/json|\+json|xml/.test(v))?'content-type*':n});
const bad=[],warn=[],ok=[];
const acao=H['access-control-allow-origin'];
if(acao===undefined)bad.push('Access-Control-Allow-Origin is missing. The browser blocks reading the response.');
else if(acao.indexOf(',')>-1)bad.push('Access-Control-Allow-Origin has several values ('+esc(acao)+'). Only one origin or <code>*</code> is allowed.');
else if(acao==='*'){
if(cred)bad.push('Access-Control-Allow-Origin is <code>*</code> but the request sends credentials. Return the exact origin instead.');
else ok.push('Allow-Origin <code>*</code> permits any origin (no credentials).')}
else if(acao==='null')warn.push('Allow-Origin is <code>null</code>. This allows sandboxed and file:// pages and is unsafe; use a real origin.');
else if(acao.replace(/\/$/,'')!==origin.replace(/\/$/,''))bad.push('Allow-Origin is <code>'+esc(acao)+'</code> but the request origin is <code>'+esc(origin)+'</code>. Scheme, host and port must match exactly.');
else{ok.push('Allow-Origin matches the request origin.');if(acao.slice(-1)==='/')warn.push('Allow-Origin ends with a slash; origins have no path.');}
if(cred){const c=H['access-control-allow-credentials'];
if(c!=='true')bad.push('Credentialed request needs <code>Access-Control-Allow-Credentials: true</code>'+(c?' (found <code>'+esc(c)+'</code>, must be lowercase true)':' (header missing)')+'.');else ok.push('Allow-Credentials is true.')}
else if(H['access-control-allow-credentials']&&H['access-control-allow-credentials']!=='true')warn.push('Allow-Credentials value should be exactly <code>true</code>.');
if(acao&&acao!=='*'&&!/(^|,\s*)origin(\s*,|$)/i.test(H['vary']||''))warn.push('Vary: Origin is missing. Caches may serve this origin\'s answer to other origins.');
const simpleM=['GET','HEAD','POST'].includes(method);
const custom=rh.filter(h=>!SAFE.includes(h)).map(h=>h==='content-type*'?'content-type':h);
const pre=!simpleM||custom.length>0;
if(pre){
const am=list(H['access-control-allow-methods']);
if(!simpleM){
if(!am.length)bad.push('Preflight needs <code>Access-Control-Allow-Methods</code> including '+method+'.');
else if(am.includes('*')){if(cred)bad.push('Allow-Methods <code>*</code> is not honored for credentialed requests. List '+method+' explicitly.');else ok.push('Allow-Methods <code>*</code> covers '+method+'.')}
else if(!am.includes(method.toLowerCase()))bad.push('Allow-Methods does not include '+method+' (found <code>'+esc(H['access-control-allow-methods'])+'</code>).');
else ok.push('Allow-Methods includes '+method+'.')}
if(custom.length){const ah=list(H['access-control-allow-headers']);
if(!ah.length)bad.push('Preflight needs <code>Access-Control-Allow-Headers</code> listing: '+esc(custom.join(', '))+'.');
else{const star=ah.includes('*')&&!cred;
const miss=custom.filter(h=>!ah.includes(h)&&!(star&&h!=='authorization'));
if(miss.length)bad.push('Allow-Headers is missing: <code>'+esc(miss.join(', '))+'</code>'+(ah.includes('*')&&cred?' (<code>*</code> is not honored with credentials)':'')+(miss.includes('authorization')&&ah.includes('*')?' (<code>*</code> does not cover Authorization)':'')+'.');
else ok.push('Allow-Headers covers all custom request headers.')}}
const ma=H['access-control-max-age'];
if(ma===undefined)warn.push('No Access-Control-Max-Age: the browser repeats the preflight for every request (default 5 seconds).');
else if(!/^-?\d+$/.test(ma))warn.push('Max-Age should be a number of seconds.');
else if(+ma>7200)warn.push('Max-Age '+ma+' exceeds the Chrome cap of 7200 seconds; it will be shortened.');
warn.push('Also make sure the OPTIONS response has a 2xx status and no redirect. Redirects fail preflight.')}
else ok.push('This is a simple request: no preflight is needed, only the Allow-Origin checks apply.');
let h='';
h+=bad.length?'<p class="bad"><b>Blocked by CORS:</b><br>'+bad.join('<br>')+'</p>':'<p class="ok"><b>Looks allowed.</b> No blocking problems found.</p>';
if(warn.length)h+='<p class="bad"><b>Warnings:</b><br>'+warn.join('<br>')+'</p>';
if(ok.length)h+='<p class="ok">'+ok.join('<br>')+'</p>';
$('msg').innerHTML=h}
['in','origin','method','rh','cred'].forEach(i=>$(i).addEventListener('input',run));run();
$('go').addEventListener('click',async()=>{
const u=$('url').value.trim(),out=$('live');
let U;try{U=new URL(u);if(!/^https?:$/.test(U.protocol))throw 0}catch(e){out.innerHTML='<p class="bad">Enter a full http(s) URL.</p>';return}
out.innerHTML='<p class="muted">Requesting...</p>';
try{const r=await fetch(U.href,{mode:'cors',credentials:'omit'});
out.innerHTML='<p class="ok"><b>Allowed.</b> The browser let this page read the response (status '+r.status+'). Allow-Origin accepted <code>'+esc(location.origin)+'</code>.</p>'}
catch(e){out.innerHTML='<p class="bad"><b>Blocked or unreachable.</b> The browser refused the response: CORS headers are missing or wrong, or the server is down, offline or blocks the connection. Open DevTools, Network tab to see the exact reason.</p>'}});
</script>"""}]
