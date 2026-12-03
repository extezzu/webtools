PAGES = [{"tool": True, "name": "security.txt generator (RFC 9116)", "path": "security-txt-generator/",
 "title": "security.txt Generator: create /.well-known/security.txt (RFC 9116, free)",
 "desc": "Free security.txt generator. Fill in contact, expiry and policy fields and get a valid RFC 9116 file for /.well-known/security.txt, with checks for missing or expired fields. Runs in your browser.",
 "body": r"""<h1>security.txt generator (RFC 9116)</h1>
<p>A <code>security.txt</code> file tells researchers how to report a vulnerability. Fill in the fields, copy the result and publish it at <code>/.well-known/security.txt</code> on your domain. Only <b>Contact</b> and <b>Expires</b> are required. Nothing is uploaded and the tool never requests your site.</p>
<div class="card">
<label>Contact (required, one per line: mailto:, https:// or tel:)</label><textarea id="contact" style="min-height:60px" placeholder="mailto:security@example.com&#10;https://example.com/report"></textarea>
<label>Expires (required, date in the future; under 1 year is recommended)</label><input id="exp" type="date">
<label>Encryption (optional, URL of your public PGP key)</label><input id="enc" placeholder="https://example.com/pgp-key.txt">
<label>Acknowledgments (optional, URL of a thank-you page)</label><input id="ack" placeholder="https://example.com/hall-of-fame">
<label>Policy (optional, URL of your disclosure policy)</label><input id="pol" placeholder="https://example.com/security-policy">
<label>Hiring (optional, URL of security jobs)</label><input id="hir" placeholder="https://example.com/jobs">
<label>Canonical (optional, full URL where this file lives)</label><input id="can" placeholder="https://example.com/.well-known/security.txt">
<label>Preferred-Languages (optional, codes separated by commas)</label><input id="lng" placeholder="en, uk">
<div id="msg"></div>
<label>Result</label><textarea id="out" style="min-height:190px" readonly></textarea>
<button id="cp" type="button">Copy</button></div>
<div class="card cta"><b>Check the rest of your security setup:</b> the <a href="../security-headers-generator/">security headers generator</a> builds the HTTP headers, and our <a href="https://apify.com/extezzu/security-headers-ssl-audit">Security Headers &amp; SSL Audit</a> tests many sites at once.</div>
<h2>How to publish it</h2><ul><li>Save the text as <code>security.txt</code> and serve it at <code>https://your-domain/.well-known/security.txt</code> over HTTPS with <code>Content-Type: text/plain; charset=utf-8</code>. A copy at <code>/security.txt</code> is allowed for legacy setups.</li><li>Dates use ISO 8601 with a time zone, for example <code>2027-06-30T00:00:00.000Z</code>. Renew the file before it expires; an expired file is treated as stale and ignored.</li><li>All links except <code>mailto:</code> and <code>tel:</code> must use HTTPS.</li><li>You may sign the file with a PGP cleartext signature. This tool does not sign it; use <code>gpg --clearsign</code>.</li><li>Related: keep the file crawlable (see the <a href="../robots-txt-tester/">robots.txt tester</a>) and list the page in your <a href="../sitemap-validator/">sitemap</a> only if you want it indexed.</li></ul>
<script>
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const d=new Date();d.setUTCMonth(d.getUTCMonth()+11);$('exp').value=d.toISOString().slice(0,10);
const IDS=['contact','exp','enc','ack','pol','hir','can','lng'];
function run(){
const w=[],L=[];
const contacts=$('contact').value.split(/\r?\n/).map(s=>s.trim()).filter(Boolean);
if(!contacts.length)w.push('Contact is required.');
contacts.forEach(c=>{if(!/^(mailto:[^@\s]+@[^@\s]+|tel:\+?[0-9 ()-]+|https:\/\/\S+)$/i.test(c))w.push('Contact "'+esc(c)+'" should start with mailto:, tel: or https://.')});
const e=$('exp').value;let iso='';
if(!e)w.push('Expires is required.');
else{const t=new Date(e+'T00:00:00Z');iso=t.toISOString();const now=new Date();
if(t<=now)w.push('Expires is in the past: the file would already be stale.');
else if(t-now>366*864e5)w.push('Expires is more than a year away; RFC 9116 recommends less than one year.')}
[['enc','Encryption'],['ack','Acknowledgments'],['pol','Policy'],['hir','Hiring'],['can','Canonical']].forEach(([id,n])=>{const v=$(id).value.trim();if(v&&!/^https:\/\/\S+$/i.test(v))w.push(n+' must be an HTTPS URL.')});
const can=$('can').value.trim();
if(can&&!/\/\.well-known\/security\.txt$|\/security\.txt$/i.test(can))w.push('Canonical normally ends with /.well-known/security.txt.');
contacts.forEach(c=>L.push('Contact: '+c));
if(iso)L.push('Expires: '+iso.replace(/\.\d+Z$/,'.000Z'));
[['enc','Encryption'],['ack','Acknowledgments'],['can','Canonical'],['pol','Policy'],['hir','Hiring']].forEach(([id,n])=>{const v=$(id).value.trim();if(v)L.push(n+': '+v)});
const lg=$('lng').value.split(',').map(s=>s.trim()).filter(Boolean);
if(lg.length){if(lg.some(x=>!/^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$/.test(x)))w.push('Preferred-Languages expects language codes such as en or uk.');L.push('Preferred-Languages: '+lg.join(', '))}
$('out').value=L.join('\n')+(L.length?'\n':'');
$('msg').innerHTML=w.length?'<p class="bad">'+w.join('<br>')+'</p>':'<p class="ok"><b>Valid:</b> required fields present, no problems found.</p>'}
IDS.forEach(i=>$(i).addEventListener('input',run));
$('cp').addEventListener('click',()=>{$('out').select();try{navigator.clipboard.writeText($('out').value)}catch(x){document.execCommand('copy')}});
run();
</script>"""}]
