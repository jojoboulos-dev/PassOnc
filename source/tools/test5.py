import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/work/PassOnc/index.html')
        await pg.evaluate("localStorage.clear()"); await pg.reload()
        await pg.screenshot(path='/tmp/t1.png')
        await pg.evaluate("go('today')")
        await pg.screenshot(path='/tmp/t2.png',full_page=True)
        await pg.click('#app >> text=Start ·')
        for i in range(6):
            await pg.wait_for_selector('.opt')
            q=await pg.evaluate("session.pool[session.i]")
            await pg.keyboard.press('ABCDE'[0])
            await pg.wait_for_selector('.rate')
            if i==0: await pg.screenshot(path='/tmp/t3.png',full_page=True)
            n=await pg.locator('.rate').count()
            await pg.keyboard.press('3' if n>1 else '1')
        await pg.click('#actions >> text=End')
        await pg.click('#actions >> text=Back to Today')
        print((await pg.inner_text('#app'))[:600])
        await pg.click('.task >> nth=4'); await pg.screenshot(path='/tmp/t4.png',full_page=True)
        await pg.goto('file:///home/claude/work/PassOnc/index.html'); await pg.evaluate("go('written')")
        await pg.click('#wq-w-tls >> text=Full solution') if False else None
        print('errors',errs)
        await b.close()
asyncio.run(main())
