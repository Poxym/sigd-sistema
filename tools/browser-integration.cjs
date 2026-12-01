const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
(async()=>{
 const base='http://localhost:4200';
 for(let i=0;i<120;i++){try{if((await fetch(base)).ok)break}catch{}await new Promise(r=>setTimeout(r,500))}
 const browser=await chromium.launch({headless:true,channel:'chrome'});
 const page=await browser.newPage({viewport:{width:1440,height:1000}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base);await page.locator('#u').fill('302');
 await page.locator('#pw').fill('Unistmo#2026');await page.locator('form').evaluate(f=>f.requestSubmit());
 await page.waitForURL('**/modulos');
 await page.getByText('Plan de Trabajo',{exact:true}).click();
 await page.waitForURL('**/plan/mi-plan');
 const frame=page.frameLocator('iframe');
 await frame.locator('#app:not([hidden])').waitFor();
 await frame.getByRole('button',{name:'Crear mi plan',exact:true}).click();
 await frame.getByRole('heading',{name:'Docencia',exact:true}).waitFor();
 await frame.locator('#ni').getByRole('button',{name:'Tutorías'}).click();
 await frame.getByRole('heading',{name:'Tutorías',exact:true}).waitFor();
 await frame.locator('#ni').getByRole('button',{name:'Docencia'}).click();
 await frame.getByRole('heading',{name:'Docencia',exact:true}).waitFor();
 fs.mkdirSync('evidence-browser',{recursive:true});
 for(const width of [1440,768,390]){
  await page.setViewportSize({width,height:1000});
  assert.equal(await frame.locator('html').evaluate(el=>el.scrollWidth>innerWidth+1),false,'desborde '+width);
  const image=await page.screenshot({path:`evidence-browser/plan-${width}.png`});
  if(width===1440||width===390)console.log(`SCREENSHOT_${width}=${image.toString('base64')}`);
 }
 // La navegación de módulos pertenece a Angular; el mismo usuario conserva su sesión.
 await page.setViewportSize({width:1440,height:1000});
 await frame.locator('#mods').getByRole('button',{name:'Informe de Actividades',exact:true}).click();
 await page.waitForURL('**/informe/**');
 await page.goto(base+'/plan/mi-plan');
 await page.frameLocator('iframe').locator('#app:not([hidden])').waitFor();
 await page.frameLocator('iframe').locator('#out').click();
 await page.waitForURL('**/acceso');
 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({ok:true,checks:['login Angular con CSRF','selector de módulos','Plan sin segundo login','alta de plan','navegación lateral y regreso','1440/768/390 sin desborde','cambio de módulo en Angular','sesión recuperada al recargar','logout común'],errors}));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
