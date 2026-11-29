PAGES = [{"tool": True, "name": "Cron expression explainer", "path": "cron-expression-explainer/",
 "title": "Cron Expression Explainer & Next Run Times (free, 5-field crontab)",
 "desc": "Free cron expression explainer. Paste a 5-field crontab schedule, read it in plain English and see the next 10 run times in your time zone or UTC. Supports lists, ranges, steps and month/day names.",
 "body": r"""<h1>Cron expression explainer</h1>
<p>Paste a standard 5-field cron expression (<code>minute hour day-of-month month day-of-week</code>). You get a plain-English reading and the next run times. Supports <code>*</code>, lists (<code>1,15</code>), ranges (<code>1-5</code>), steps (<code>*/10</code>, <code>9-17/2</code>), names (<code>JAN</code>, <code>MON</code>) and shortcuts like <code>@daily</code>.</p>
<div class="card"><label>Cron expression</label><input id="c" value="*/15 9-17 * * MON-FRI">
<div class="row"><div><label>Time zone</label><select id="tz"><option value="local">Your browser's time zone</option><option value="utc">UTC</option></select></div></div>
<div id="chk"></div><div id="exp"></div><label>Next 10 runs</label><textarea id="out" style="min-height:190px" readonly></textarea>
<p class="muted">Examples: <a href="#" onclick="set('0 0 * * *');return false">daily midnight</a> · <a href="#" onclick="set('*/5 * * * *');return false">every 5 min</a> · <a href="#" onclick="set('0 9 * * 1');return false">Mondays 9:00</a> · <a href="#" onclick="set('0 0 1 * *');return false">monthly</a> · <a href="#" onclick="set('30 2 * * 0');return false">Sunday 02:30</a></p></div>
<div class="card cta"><b>Scheduled jobs that call URLs?</b> Make sure the URLs work: our <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a> checks status codes and redirects in bulk.</div>
<h2>Gotchas</h2><ul><li>When both day-of-month and day-of-week are restricted, standard cron runs when <b>either</b> matches, not both.</li><li>Cron runs in the server's time zone (often UTC). Daylight-saving changes can skip or repeat runs scheduled around 02:00 to 03:00 local time.</li><li>Day-of-week: 0 and 7 are both Sunday. Some systems (Quartz, AWS EventBridge) use 6 fields or different syntax: this tool covers the classic Unix 5-field form.</li><li><code>*/n</code> counts from the start of the range, so <code>*/45</code> in the minute field runs at :00 and :45 every hour, not every 45 minutes.</li></ul>
<script>
const MN=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'],DN=['sun','mon','tue','wed','thu','fri','sat'];
const SH={'@yearly':'0 0 1 1 *','@annually':'0 0 1 1 *','@monthly':'0 0 1 * *','@weekly':'0 0 * * 0','@daily':'0 0 * * *','@midnight':'0 0 * * *','@hourly':'0 * * * *'};
function set(x){c.value=x;gen()}
function parseField(f,lo,hi,names,isDow){const out=new Set();let star=false;
for(let part of f.toLowerCase().split(',')){let [r,st]=part.split('/');const step=st===undefined?1:+st;if(!(step>=1)||!Number.isInteger(step))throw new Error('Bad step in "'+part+'"');
let a,b;if(r=='*'||r=='?'){a=lo;b=hi;if(st===undefined)star=true}else{const rr=r.split('-');if(rr.length>2)throw new Error('Bad range "'+r+'"');const cv=v=>{if(names){const i=names.indexOf(v.slice(0,3));if(i>=0&&/^[a-z]+$/.test(v))return i+(names===MN?1:0)}if(!/^\d+$/.test(v))throw new Error('Bad value "'+v+'"');return +v};a=cv(rr[0]);b=rr.length==2?cv(rr[1]):(st!==undefined?hi:a)}
if(isDow){if(a==7)a=0;}
if(a<lo||b>hi+(isDow?0:0)||a>b&&!isDow)throw new Error(`Value out of range ${lo}-${hi} in "${part}"`);
if(isDow&&b==7)b=6;
for(let i=a;i<=b;i+=step)out.add(isDow&&i==7?0:i)}
return {set:out,star}}
function parse(e){e=e.trim();if(SH[e.toLowerCase()])e=SH[e.toLowerCase()];const p=e.split(/\s+/);if(p.length!=5)throw new Error('Need exactly 5 fields, found '+p.length+'.');
return {min:parseField(p[0],0,59),hr:parseField(p[1],0,23),dom:parseField(p[2],1,31),mon:parseField(p[3],1,12,MN),dow:parseField(p[4],0,7,DN,true),raw:p}}
const pad=n=>String(n).padStart(2,'0');
function explain(x){const r=x.raw;const L=[];
const list=(s,fmt)=>[...s.set].sort((a,b)=>a-b).map(fmt).join(', ');
L.push(r[0]=='*'?'every minute':x.min.set.size==60?'every minute':'at minute '+list(x.min,v=>v));
L.push(r[1]=='*'?'of every hour':'past hour '+list(x.hr,v=>pad(v)));
if(!x.dom.star)L.push('on day-of-month '+list(x.dom,v=>v));if(!x.mon.star)L.push('in '+list(x.mon,v=>MN[v-1]));if(!x.dow.star)L.push('on '+list(x.dow,v=>DN[v]));
let s=L.join(' ');if(!x.dom.star&&!x.dow.star)s+=' (day-of-month OR day-of-week matches)';return s}
function matches(x,d,utc){const g=utc?{mi:d.getUTCMinutes(),h:d.getUTCHours(),dm:d.getUTCDate(),mo:d.getUTCMonth()+1,dw:d.getUTCDay()}:{mi:d.getMinutes(),h:d.getHours(),dm:d.getDate(),mo:d.getMonth()+1,dw:d.getDay()};
if(!x.min.set.has(g.mi)||!x.hr.set.has(g.h)||!x.mon.set.has(g.mo))return false;
const a=x.dom.set.has(g.dm),b=x.dow.set.has(g.dw);return(x.dom.star||x.dow.star)?(a&&b):(a||b)}
function gen(){exp.textContent='';out.value='';chk.innerHTML='';
try{const x=parse(c.value);exp.innerHTML='<p><b>Runs:</b> '+explain(x)+'.</p>';const utc=tz.value=='utc';
let d=new Date();d.setSeconds(0,0);d=new Date(d.getTime()+60000);const res=[];let n=0;
while(res.length<10&&n<527040*2){if(matches(x,d,utc))res.push(utc?d.toISOString().replace('T',' ').slice(0,16)+' UTC':d.toLocaleString([], {weekday:'short',year:'numeric',month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'}));d=new Date(d.getTime()+60000);n++}
out.value=res.length?res.join('\n'):'No run found in the next 2 years (check day/month combination, e.g. 31 Feb).'}
catch(err){chk.innerHTML='<p class="bad">'+String(err.message).replace(/</g,'&lt;')+'</p>'}}
c.addEventListener('input',gen);tz.addEventListener('change',gen);gen();
</script>"""}]
