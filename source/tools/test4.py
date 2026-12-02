import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/PassOnc/index.html')
        await pg.click('text=Compare across diseases')
        await pg.fill('#q','MYCN'); n=await pg.locator('.ci').count()
        await pg.fill('#q',''); await pg.click('text=Small round blue cell tumours')
        await pg.screenshot(path='/home/claude/work/s8.png')
        print('hits',n,'errors',errs); await b.close()
asyncio.run(main())
