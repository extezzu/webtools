PAGES = [{"tool": True, "name": "Title and meta description length checker", "path": "meta-description-length-checker/",
 "title": "Meta Description & Title Length Checker with SERP Preview",
 "desc": "Free title tag and meta description length checker. Type or paste your text, see character and pixel width estimates and a Google-style search result preview, all in your browser.",
 "body": r"""<h1>Title and meta description length checker</h1>
<p>Type your page title and meta description and see how they may look in a search result. Google cuts titles by pixel width (roughly 580 px on desktop) and descriptions at around 920 px (about 155 characters on desktop), so character counts are only a guide. The pixel widths here are estimates measured in your browser with a similar font.</p>
<div class="card"><label>Page URL</label><input id="u" value="https://example.com/blue-running-shoes/">
<label>Title tag <span id="tc"></span></label><input id="t" value="Blue Running Shoes for Men | Example Store">
<label>Meta description <span id="dc"></span></label><textarea id="d" style="min-height:90px">Shop lightweight blue running shoes with cushioned soles. Free returns within 30 days and delivery in 2-4 days across the EU.</textarea>
<div id="chk"></div>
<label>Preview</label><div id="pv" style="background:#fff;color:#202124;padding:14px;border-radius:8px;font-family:Arial,sans-serif"></div></div>
<div class="card cta"><b>Check titles on every page:</b> run our <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a> across your whole sitemap. Need the tags themselves? Use the <a href="../open-graph-meta-tag-generator/">meta tag generator</a>.</div>
<h2>Practical guidelines</h2><ul><li>Give every page its own title and description; duplicates tell search engines nothing.</li><li>Put the main words first in the title, so a cut-off still shows what matters.</li><li>A description does not affect ranking directly, but a clear one can raise clicks. Google may rewrite it to match the query.</li><li>Avoid stuffing keywords; write for the person reading the result.</li><li>There is no official character limit. The numbers above are common rules of thumb, not Google rules.</li></ul>
<script>
const cv=document.createElement('canvas').getContext('2d');
function w(s,f){cv.font=f;return Math.round(cv.measureText(s).width)}
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function cut(s,f,max){if(w(s,f)<=max)return s;while(s.length&&w(s+'…',f)>max)s=s.slice(0,-1);return s.trimEnd()+'…'}
function gen(){const T=t.value.trim(),D=d.value.trim(),W=[];
const tw=w(T,'20px Arial'),dw=w(D,'14px Arial');
tc.textContent='('+T.length+' chars, ~'+tw+' px of 580)';dc.textContent='('+D.length+' chars, ~'+dw+' px of 920)';
if(!T)W.push('Add a title.');else{if(tw>580)W.push('Title is probably too long and will be cut.');if(T.length<30)W.push('Title is short; consider adding detail.')}
if(!D)W.push('Add a meta description.');else{if(dw>920)W.push('Description is probably too long and will be cut.');if(D.length<70)W.push('Description is short; you have room to say more.')}
chk.innerHTML=W.length?'<p class="bad">'+W.join('<br>')+'</p>':'<p class="ok">Both fit within the usual limits.</p>';
let host=u.value;try{const x=new URL(u.value);host=x.hostname+x.pathname.replace(/\/$/,'').split('/').filter(Boolean).map(p=>' › '+p).join('')}catch(e){}
pv.innerHTML='<div style="font-size:12px;color:#4d5156">'+esc(host)+'</div><div style="font-size:20px;color:#1a0dab;line-height:1.3">'+esc(cut(T,'20px Arial',580))+'</div><div style="font-size:14px;color:#4d5156;line-height:1.58">'+esc(cut(D,'14px Arial',920))+'</div>'}
document.querySelectorAll('input,textarea').forEach(i=>i.addEventListener('input',gen));gen();
</script>"""}]
