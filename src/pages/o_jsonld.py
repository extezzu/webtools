PAGES = [{"tool": True, "name": "JSON-LD schema generator", "path": "json-ld-schema-generator/",
 "title": "JSON-LD Schema Generator: Article, Product, Organization, LocalBusiness, Breadcrumb (free)",
 "desc": "Free JSON-LD structured data generator. Pick Article, Product, Organization, LocalBusiness or BreadcrumbList, fill the fields and copy valid schema.org markup for your page head. Runs in your browser.",
 "body": r"""<h1>JSON-LD schema generator</h1>
<p>Choose a schema.org type, fill in the fields and copy the <code>&lt;script type="application/ld+json"&gt;</code> block into your page. Empty fields are left out. Everything runs in your browser. For FAQ markup use the <a href="../faq-schema-generator/">FAQ schema generator</a>.</p>
<div class="card"><label>Type</label><select id="t"><option>Article</option><option>Product</option><option>Organization</option><option>LocalBusiness</option><option>BreadcrumbList</option></select>
<div id="f"></div><div id="chk"></div><label>JSON-LD</label><textarea id="out" style="min-height:260px" readonly></textarea><button onclick="navigator.clipboard.writeText(out.value)">Copy</button></div>
<div class="card cta"><b>Check the rest of your markup:</b> make sure every page in your sitemap resolves with the <a href="https://apify.com/extezzu/sitemap-url-validator">Sitemap URL Validator</a>, and test the page with Google's Rich Results Test after publishing.</div>
<h2>Notes</h2><ul><li>Only mark up content that is visible on the page. Markup for hidden or misleading content can lead to a manual action.</li><li>Use ISO 8601 dates, for example <code>2026-11-29</code> or <code>2026-11-29T09:00:00+00:00</code>.</li><li>Product rich results need at least a name plus an offer, review or rating. Google may show or hide rich results regardless of valid markup.</li><li>For BreadcrumbList enter one item per line as <code>Name | https://example.com/url</code>; the order is the trail order.</li></ul>
<script>
const FIELDS={
Article:[['headline','Headline'],['image','Image URL'],['author','Author name'],['datePublished','Date published (ISO)'],['dateModified','Date modified (ISO)'],['publisher','Publisher name'],['url','Page URL']],
Product:[['name','Name'],['image','Image URL'],['description','Description'],['sku','SKU'],['brand','Brand'],['price','Price (number)'],['priceCurrency','Currency (e.g. USD)'],['availability','Availability (InStock, OutOfStock, PreOrder)'],['url','Product URL']],
Organization:[['name','Name'],['url','Website URL'],['logo','Logo URL'],['sameAs','Profile URLs (one per line)'],['email','Contact email'],['telephone','Telephone']],
LocalBusiness:[['name','Name'],['url','Website URL'],['image','Image URL'],['telephone','Telephone'],['priceRange','Price range (e.g. $$)'],['streetAddress','Street address'],['addressLocality','City'],['addressRegion','Region / state'],['postalCode','Postal code'],['addressCountry','Country code (e.g. US)'],['openingHours','Opening hours (e.g. Mo-Fr 09:00-17:00)']],
BreadcrumbList:[['items','Trail (one per line: Name | URL)']]};
const DEF={Article:{headline:'How to check security headers',image:'https://example.com/cover.jpg',author:'Jane Doe',datePublished:'2026-11-29',publisher:'Example Inc',url:'https://example.com/blog/security-headers'},
Product:{name:'Example Widget',description:'A sturdy widget.',sku:'W-100',brand:'Example',price:'19.99',priceCurrency:'USD',availability:'InStock',url:'https://example.com/widget'},
Organization:{name:'Example Inc',url:'https://example.com',logo:'https://example.com/logo.png',sameAs:'https://github.com/example'},
LocalBusiness:{name:'Example Cafe',url:'https://example.com',telephone:'+1-555-0100',streetAddress:'1 Main St',addressLocality:'Springfield',postalCode:'12345',addressCountry:'US',openingHours:'Mo-Fr 08:00-17:00'},
BreadcrumbList:{items:'Home | https://example.com/\nBlog | https://example.com/blog/\nSecurity headers | https://example.com/blog/security-headers'}};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
function build(){const ty=t.value;f.innerHTML=f.dataset.t==ty?f.innerHTML:'';
if(f.dataset.t!=ty){f.dataset.t=ty;f.innerHTML=FIELDS[ty].map(([k,l])=>{const big=k=='items'||k=='sameAs'||k=='description';return '<label>'+esc(l)+'</label>'+(big?'<textarea data-k="'+k+'" style="min-height:90px">':'<input data-k="'+k+'" value="')+esc(DEF[ty][k]||'')+(big?'</textarea>':'">')}).join('');f.querySelectorAll('[data-k]').forEach(e=>e.addEventListener('input',gen))}
gen()}
function val(){const v={};f.querySelectorAll('[data-k]').forEach(e=>{if(e.value.trim())v[e.dataset.k]=e.value.trim()});return v}
function gen(){const ty=t.value,v=val(),w=[],o={'@context':'https://schema.org','@type':ty};
const isUrl=s=>/^https?:\/\/\S+$/.test(s),isDate=s=>/^\d{4}-\d{2}-\d{2}(T[\d:.]+(Z|[+-]\d{2}:\d{2})?)?$/.test(s);
['url','image','logo'].forEach(k=>{if(v[k]&&!isUrl(v[k]))w.push(k+' should be an absolute http(s) URL.')});
['datePublished','dateModified'].forEach(k=>{if(v[k]&&!isDate(v[k]))w.push(k+' is not an ISO 8601 date.')});
if(ty=='Article'){if(!v.headline)w.push('headline is required.');else if(v.headline.length>110)w.push('headline is over 110 characters.');
Object.assign(o,{headline:v.headline,image:v.image,datePublished:v.datePublished,dateModified:v.dateModified,url:v.url});
if(v.author)o.author={'@type':'Person',name:v.author};if(v.publisher)o.publisher={'@type':'Organization',name:v.publisher}}
else if(ty=='Product'){if(!v.name)w.push('name is required.');Object.assign(o,{name:v.name,image:v.image,description:v.description,sku:v.sku,url:v.url});
if(v.brand)o.brand={'@type':'Brand',name:v.brand};
if(v.price){if(isNaN(+v.price))w.push('price must be a number.');if(!v.priceCurrency||!/^[A-Z]{3}$/.test(v.priceCurrency))w.push('priceCurrency must be a 3-letter code such as USD.');
o.offers={'@type':'Offer',price:v.price,priceCurrency:v.priceCurrency,availability:v.availability?'https://schema.org/'+v.availability.replace(/\s/g,''):undefined,url:v.url}}else w.push('Add a price to make an offer.')}
else if(ty=='Organization'){if(!v.name)w.push('name is required.');Object.assign(o,{name:v.name,url:v.url,logo:v.logo,email:v.email,telephone:v.telephone});
if(v.sameAs){o.sameAs=v.sameAs.split('\n').map(s=>s.trim()).filter(Boolean);o.sameAs.forEach(s=>{if(!isUrl(s))w.push('sameAs entry is not a URL: '+s)})}}
else if(ty=='LocalBusiness'){if(!v.name)w.push('name is required.');Object.assign(o,{name:v.name,url:v.url,image:v.image,telephone:v.telephone,priceRange:v.priceRange,openingHours:v.openingHours});
if(v.streetAddress||v.addressLocality||v.postalCode||v.addressCountry)o.address={'@type':'PostalAddress',streetAddress:v.streetAddress,addressLocality:v.addressLocality,addressRegion:v.addressRegion,postalCode:v.postalCode,addressCountry:v.addressCountry};else w.push('Add an address.')}
else{const L=(v.items||'').split('\n').map(s=>s.trim()).filter(Boolean);if(!L.length)w.push('Add at least one item.');
o.itemListElement=L.map((s,i)=>{const p=s.split('|').map(x=>x.trim());if(!p[1]||!isUrl(p[1]))w.push('Line '+(i+1)+' needs "Name | https://url".');return {'@type':'ListItem',position:i+1,name:p[0],item:p[1]}})}
out.value='<script type="application/ld+json">\n'+JSON.stringify(o,(k,x)=>x===undefined||x===''?undefined:x,2).replace(/</g,'\\u003c')+'\n<\/script>';
chk.innerHTML=w.length?'<p class="bad">'+w.map(esc).join('<br>')+'</p>':'<p class="ok">No problems found.</p>'}
t.addEventListener('change',build);build();
</script>"""}]
