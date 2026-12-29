// Dependency-free checks of the HTML produced by every page renderer.
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const root=path.resolve(import.meta.dirname,'../dist');
const routes={home:'',ucla:'ucla/','rose-bowl':'rose-bowl/',amgi:'amgi/',journey:'journey/',about:'about/'};
const rendered=new Map();
for(const [page,route] of Object.entries(routes)){
 const document={body:{dataset:{page},innerHTML:''},addEventListener(){}};
 const context=vm.createContext({document});
 const shell=fs.readFileSync(path.join(root,route,'index.html'),'utf8');
 const scripts=[...shell.matchAll(/<script\b[^>]*src="([^"]+)"[^>]*>/g)].map(m=>path.basename(m[1].split('?')[0]));
 assert.ok(scripts.includes('app.js'),`${route} must load app.js`);
 for(const file of scripts){
  let source=fs.readFileSync(path.join(root,file),'utf8');
  // Browser-only interaction initializers are checked separately in the browser.
  if(file==='app.js')source=source.replace("if(page==='journey')initJourney();",'').replace("if(page==='home')initOverviewHero();",'').replace("initNavigation();",'');
  vm.runInContext(source,context,{filename:file});
 }
 assert.match(shell,/<html lang="en"/);
 assert.match(shell,/name="viewport" content="width=device-width,initial-scale=1"/);
 const html=document.body.innerHTML;
 assert.equal((html.match(/<h1[ >]/g)||[]).length,1,`${route} needs one h1`);
 assert.equal((html.match(/<main[ >]/g)||[]).length,1,`${route} needs one main`);
 assert.ok(!html.includes('Roles and responsibilities'),`${route} repeated resume section`);
 const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
 assert.equal(new Set(ids).size,ids.length,`${route} duplicate ids`);
 for(const img of html.matchAll(/<img\b[^>]*>/g))assert.match(img[0],/\balt="[^"]*"/);
 rendered.set('/'+route,{html:shell+html,ids:new Set(ids)});
}
let references=0;
for(const [route,{html,ids}] of rendered){
 for(const match of html.matchAll(/\b(?:src|data-src|href|poster|aria-controls|aria-labelledby)="([^"]+)"/g)){
  const value=match[1];
  if(match[0].startsWith('aria-')){for(const id of value.split(' '))assert.ok(ids.has(id),`${route}: missing ${id}`);continue;}
  const url=new URL(value,'https://site.test'+route);
  if(url.hostname!=='site.test')continue;
  const file=path.join(root,decodeURIComponent(url.pathname));
  assert.ok(fs.existsSync(file),`${route}: missing ${url.pathname}`);
  if(url.hash){const target=rendered.get(url.pathname);assert.ok(target?.ids.has(url.hash.slice(1)),`${route}: missing anchor ${value}`);}
  references++;
 }
}
assert.equal((rendered.get('/journey/').html.match(/class="journey-step"/g)||[]).length,9);
for(const route of ['/ucla/','/rose-bowl/','/amgi/'])assert.ok(rendered.get(route).html.includes('ticker-logo'));
console.log(`PASS: ${rendered.size} rendered pages, ${references} local references, unique IDs, headings, alt attributes, anchors and 9 timeline chapters.`);
