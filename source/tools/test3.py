import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/PassOnc/index.html')
        await pg.click('text=Essay questions')
        await pg.click('text=Random essay to practise')
        await pg.wait_for_timeout(800)
        await pg.fill('#q','JMML'); 
        await pg.click('.wq .linkbtn'); await pg.check('.wq input')
        await pg.screenshot(path='/home/claude/work/s7.png')
        print('items',await pg.locator('.wq').count(),'errors',errs)
        await b.close()
asyncio.run(main())
