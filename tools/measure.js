const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({viewport:{width:816,height:1056}});
  await pg.goto('file://' + process.argv[2]); await pg.evaluate(() => document.fonts.ready);
  const r = await pg.evaluate(() => [...document.querySelectorAll('.pg > div')].map(d => {
    const kids=[...d.children]; const last=kids[kids.length-1].getBoundingClientRect(); const top=d.getBoundingClientRect().top;
    const widows=[...d.querySelectorAll('li,p')].filter(el=>{const rg=document.createRange();rg.selectNodeContents(el);const rects=[...rg.getClientRects()];if(rects.length<2)return false;const lastTop=rects[rects.length-1].top;const w=rects.filter(x=>Math.abs(x.top-lastTop)<2).reduce((a,x)=>a+x.width,0);return w<70;}).map(el=>el.textContent.slice(0,50));
    return {used: Math.round(last.bottom-top), fill: Math.round((last.bottom-top-52)/(1056-104)*100), widows};
  }));
  console.log(JSON.stringify(r));
  await pg.pdf({path: process.argv[3], width:'816px', height:'1056px', printBackground:true, preferCSSPageSize:true});
  await pg.screenshot({path: process.argv[3].replace('.pdf','.png'), fullPage:true});
  await b.close();
})();
