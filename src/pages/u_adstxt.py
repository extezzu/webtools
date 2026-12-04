PAGES = [{"tool": True, "name": "ads.txt validator", "path": "ads-txt-validator/",
 "title": "ads.txt Validator: Check Syntax, Duplicates and Variables (free)",
 "desc": "Free ads.txt validator. Paste your ads.txt file and find syntax errors, invalid DIRECT/RESELLER values, duplicate lines and bad variables like CONTACT or OWNERDOMAIN. Runs in your browser, nothing is uploaded.",
 "body": r"""<h1>ads.txt validator</h1>
<p>An <code>ads.txt</code> file (IAB Authorized Digital Sellers) lists who may sell ad space on your site. A typo can make an ad network skip a line. Paste your file below to check every line against the IAB ads.txt 1.1 format. Nothing is uploaded and the tool never requests your site.</p>
<div class="card">
<label>ads.txt content</label><textarea id="in" style="min-height:200px" placeholder="google.com, pub-0000000000000000, DIRECT, f08c47fec0942fa0&#10;example-ssp.com, 12345, RESELLER&#10;contact=ads@example.com"></textarea>
<div id="msg"></div>
<label>Cleaned file (duplicates and invalid lines removed, comments kept)</label><textarea id="out" style="min-height:140px" readonly></textarea>
<button id="cp" type="button">Copy cleaned file</button></div>
<div class="card cta"><b>Related checks:</b> keep the file crawlable with the <a href="../robots-txt-tester/">robots.txt tester</a>, and see the <a href="../security-txt-generator/">security.txt generator</a> for another well-known file.</div>
<h2>ads.txt format</h2>
<ul><li>Each record has 3 or 4 comma-separated fields: <code>advertising system domain, seller account ID, relationship, certification authority ID</code>. The fourth field is optional.</li>
<li>The relationship must be <code>DIRECT</code> or <code>RESELLER</code> (case-insensitive).</li>
<li>The certification authority ID is usually a 9 to 16 character hex string, for example <code>f08c47fec0942fa0</code> for Google. It is optional, but networks recommend it.</li>
<li>Variables use <code>NAME=value</code>: <code>CONTACT</code>, <code>SUBDOMAIN</code>, <code>OWNERDOMAIN</code>, <code>MANAGERDOMAIN</code>, <code>INVENTORYPARTNERDOMAIN</code>. <code>OWNERDOMAIN</code> and <code>MANAGERDOMAIN</code> may appear once; <code>MANAGERDOMAIN</code> may have a second value with a country code.</li>
<li>Lines starting with <code>#</code> are comments; text after <code>#</code> on a record line is ignored.</li>
<li>Serve the file at <code>https://your-domain/ads.txt</code> as <code>text/plain</code> with UTF-8 encoding. It applies to that exact domain; subdomains need their own file or a <code>SUBDOMAIN</code> reference.</li></ul>
<script>
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const VARS=['CONTACT','SUBDOMAIN','OWNERDOMAIN','MANAGERDOMAIN','INVENTORYPARTNERDOMAIN'];
const DOM=/^(?=.{3,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/i;
function run(){
const lines=$('in').value.split(/\r?\n/);
const bad=[],warn=[],keep=[],seen=new Set(),once={};
let recs=0,dir=0,res=0;
lines.forEach((raw,i)=>{
const n=i+1,line=raw.replace(/﻿/g,'').trim();
if(!line){keep.push('');return}
if(line[0]==='#'){keep.push(raw.trim());return}
const body=line.split('#')[0].trim();
if(!body){keep.push(raw.trim());return}
const eq=body.indexOf('=');
if(eq>0&&body.indexOf(',')===-1||(eq>0&&body.slice(0,eq).trim().toUpperCase()===body.slice(0,eq).trim()&&/^[A-Z]+$/.test(body.slice(0,eq).trim()))){
const name=body.slice(0,eq).trim().toUpperCase(),val=body.slice(eq+1).trim();
if(!VARS.includes(name)){bad.push('Line '+n+': unknown variable "'+esc(name)+'".');return}
if(!val){bad.push('Line '+n+': '+name+' has no value.');return}
if(name==='OWNERDOMAIN'||name==='MANAGERDOMAIN'){
if(name==='OWNERDOMAIN'&&once[name]){bad.push('Line '+n+': OWNERDOMAIN may appear only once.');return}
if(name==='MANAGERDOMAIN'&&(once[name]||0)>=1&&!/,/.test(val)&&once[name]>=1){warn.push('Line '+n+': MANAGERDOMAIN appears more than once; only one is allowed.')}
once[name]=(once[name]||0)+1;
const parts=val.split(',').map(s=>s.trim());
if(!DOM.test(parts[0]))warn.push('Line '+n+': '+name+' "'+esc(parts[0])+'" does not look like a domain.');
if(parts[1]&&!/^[A-Za-z]{2}$/.test(parts[1]))warn.push('Line '+n+': second value of '+name+' should be a 2-letter country code.')}
else if(name==='SUBDOMAIN'||name==='INVENTORYPARTNERDOMAIN'){if(!DOM.test(val))warn.push('Line '+n+': '+name+' "'+esc(val)+'" does not look like a domain.')}
else if(name==='CONTACT'&&!/@|^https?:\/\//i.test(val))warn.push('Line '+n+': CONTACT should be an email address or a URL.');
const key='v|'+name+'|'+val.toLowerCase();
if(seen.has(key)){warn.push('Line '+n+': duplicate '+name+' line.');return}
seen.add(key);keep.push(raw.trim());return}
const f=body.split(',').map(s=>s.trim());
if(f.length<3||f.length>4){bad.push('Line '+n+': expected 3 or 4 comma-separated fields, found '+f.length+'.');return}
let ok=true;
if(!DOM.test(f[0])){bad.push('Line '+n+': "'+esc(f[0])+'" is not a valid advertising system domain.');ok=false}
if(!f[1]){bad.push('Line '+n+': seller account ID is empty.');ok=false}
else if(/\s/.test(f[1])){bad.push('Line '+n+': seller account ID contains spaces.');ok=false}
const rel=f[2].toUpperCase();
if(rel!=='DIRECT'&&rel!=='RESELLER'){bad.push('Line '+n+': relationship must be DIRECT or RESELLER, found "'+esc(f[2])+'".');ok=false}
if(f[3]&&!/^[0-9a-f]{9,16}$/i.test(f[3]))warn.push('Line '+n+': certification authority ID "'+esc(f[3])+'" is not a 9 to 16 character hex string.');
if(!ok)return;
const key='r|'+f[0].toLowerCase()+'|'+f[1]+'|'+rel;
if(seen.has(key)){warn.push('Line '+n+': duplicate record for '+esc(f[0])+' / '+esc(f[1])+' / '+rel+'.');return}
seen.add(key);recs++;rel==='DIRECT'?dir++:res++;
keep.push(f[0].toLowerCase()+', '+f[1]+', '+rel+(f[3]?', '+f[3].toLowerCase():''))});
const has=$('in').value.trim().length>0;
$('out').value=has?keep.join('\n').replace(/\n{3,}/g,'\n\n').trim()+'\n':'';
let h='';
if(!has)h='<p class="muted">Paste a file to start.</p>';
else{
if(bad.length)h+='<p class="bad"><b>Errors:</b><br>'+bad.join('<br>')+'</p>';
if(warn.length)h+='<p class="bad"><b>Warnings:</b><br>'+warn.join('<br>')+'</p>';
if(!bad.length&&!warn.length)h+='<p class="ok"><b>Valid:</b> no problems found.</p>';
h+='<p class="muted">'+recs+' valid records ('+dir+' DIRECT, '+res+' RESELLER).'+(recs?'':' No records found.')+'</p>'}
$('msg').innerHTML=h}
$('in').addEventListener('input',run);
$('cp').addEventListener('click',()=>{$('out').select();try{navigator.clipboard.writeText($('out').value)}catch(x){document.execCommand('copy')}});
run();
</script>"""}]
