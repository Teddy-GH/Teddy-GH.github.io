// Fills <!--pre:studies--> in projects.html from content.json, so the page reads without JavaScript.
// Usage: node prerender-projects.js projects.html content.json
const fs=require('fs');
const [htmlPath='projects.html',dataPath='content.json']=process.argv.slice(2);
let html=fs.readFileSync(htmlPath,'utf8');
const a=html.indexOf('/* case studies: render:start */'),b=html.indexOf('/* render:end */',a);
if(a<0||b<0)throw new Error('render block not found');
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const {renderStudies,renderJump,renderMore}=new Function('esc',html.slice(a,b)+';return {renderStudies,renderJump,renderMore};')(esc);
const all=[...JSON.parse(fs.readFileSync(dataPath,'utf8')).projects].sort((x,y)=>(x.order??0)-(y.order??0));
const list=all.filter(c=>c.featured!==false),more=all.filter(c=>c.featured===false);
html=html.replace(/<!--pre:studies-->[\s\S]*?<!--\/pre-->/,()=>`<!--pre:studies-->${renderStudies(list)}<!--/pre-->`);
html=html.replace(/<ul class="jump" id="jump" aria-label="Jump to a case study">[\s\S]*?<\/ul>/,()=>`<ul class="jump" id="jump" aria-label="Jump to a case study">${renderJump(list)}</ul>`);
html=html.replace(/<b id="statCases">\d+<\/b>/,`<b id="statCases">${list.length}</b>`);
html=html.replace(/<b id="statMore">\d+<\/b>/,`<b id="statMore">${more.length}</b>`);
html=html.replace(/<!--pre:more-->[\s\S]*?<!--\/pre-->/,()=>`<!--pre:more-->${renderMore(more)}<!--/pre-->`);
fs.writeFileSync(htmlPath,html);
console.log('prerendered',list.length,'case studies');
