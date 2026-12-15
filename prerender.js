// Fills the <!--pre:ID--> blocks in index.html from content.json, so the page reads without JavaScript.
// Usage: node prerender.js index.html content.json
const fs=require('fs');
const [htmlPath='index.html',dataPath='content.json']=process.argv.slice(2);
let html=fs.readFileSync(htmlPath,'utf8');
const a=html.indexOf('/* render:start */'),b=html.indexOf('/* render:end */');
if(a<0||b<0)throw new Error('render block not found');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const renderAll=new Function('esc',html.slice(a,b)+';return renderAll;')(esc);
const d=new Date(),now=d.getFullYear()+d.getMonth()/12;
const out=renderAll(JSON.parse(fs.readFileSync(dataPath,'utf8')),now);
for(const [id,val] of Object.entries(out)){
  const re=new RegExp(`<!--pre:${id}-->[\\s\\S]*?<!--/pre-->`);
  if(!re.test(html))throw new Error('marker missing: '+id);
  html=html.replace(re,()=>`<!--pre:${id}-->${val}<!--/pre-->`);
}
fs.writeFileSync(htmlPath,html);
console.log('prerendered',Object.keys(out).join(', '));
