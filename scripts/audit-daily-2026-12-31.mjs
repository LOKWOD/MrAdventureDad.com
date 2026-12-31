import {readFileSync,existsSync,readdirSync} from 'node:fs';
import {resolve} from 'node:path';
import {pages} from './content-2026-12-31.mjs';
const root=resolve(process.argv[2]||'.'), fail=[];
const read=p=>readFileSync(resolve(root,p),'utf8');
const guides=readdirSync(resolve(root,'guides')).filter(x=>x.endsWith('.html')).map(x=>[`guides/${x}`,read(`guides/${x}`)]);
const htmlFiles=[];
for(const p of pages){
  const path=`guides/${p.slug}.html`;
  if(!existsSync(resolve(root,path))){fail.push(`missing ${path}`);continue;}
  const h=read(path); htmlFiles.push([path,h]);
  if(!h.includes(`<h1>${p.title}</h1>`)) fail.push(`title mismatch ${path}`);
  for(const needle of ['rel="canonical"','application/ld+json','name="description"','class="article-hero"','alt="']) if(!h.includes(needle)) fail.push(`${path}: missing ${needle}`);
  const internal=[...h.matchAll(/href="([^"]+)"/g)].map(m=>m[1]).filter(x=>x.startsWith('../'));
  if(internal.length<3) fail.push(`${path}: fewer than three internal links`);
  const commercial=h.includes('data-commercial-link="true"');
  if(commercial&&!h.includes('affiliate-disclosure')) fail.push(`${path}: commercial link without disclosure`);
  if(commercial&&!h.includes('rel="sponsored nofollow noopener noreferrer"')) fail.push(`${path}: commercial rel missing`);
}
const titles=new Map(),slugs=new Set();
for(const [f,h] of guides){const t=(h.match(/<h1>(.*?)<\/h1>/)||[])[1];if(t){if(titles.has(t))fail.push(`duplicate title ${t}`);titles.set(t,f);}const s=f.split('/').pop().replace('.html','');if(slugs.has(s))fail.push(`duplicate slug ${s}`);slugs.add(s);}
for(const p of ['index.html','adventures.html','sitemap.xml']){const h=read(p);for(const q of pages){const needle=p==='sitemap.xml'?`/guides/${q.slug}.html`:`guides/${q.slug}.html`;if(!h.includes(needle))fail.push(`${p}: missing ${q.slug}`);}}
if(!read('index.html').includes('weekend-january-2-3-2027.html'))fail.push('homepage missing Jan 2-3 guide');
if(!read('adventures.html').includes('weekend-january-2-3-2027.html'))fail.push('adventures missing Jan 2-3 guide');
for(const s of ['NOVEMBER 9, 2026','separate Wednesday automation','November 7–8 roundup']) if(read('index.html').includes(s)) fail.push(`stale homepage wording: ${s}`);
const credits=JSON.parse(read('assets/images/credits.json'));for(const p of pages){const k=`assets/images/photos/${p.image}`;if(!credits[k])fail.push(`missing credit ${k}`);if(!existsSync(resolve(root,k)))fail.push(`missing image ${k}`);}
if(fail.length){console.error(fail.join('\n'));process.exit(1)}
console.log(JSON.stringify({newPages:pages.length,totalGuideFiles:guides.length,affiliateLinks:htmlFiles.reduce((n,[,h])=>n+(h.match(/data-affiliate-active="true"/g)||[]).length,0),checks:['titles/slugs','metadata/schema','internal links','affiliate disclosure','credits/assets','homepage/adventures Jan 2-3 discovery','stale lead wording']},null,2));
