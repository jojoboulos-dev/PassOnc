import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/work/PassOnc/index.html')
        await pg.screenshot(path='/home/claude/work/s1.png',full_page=False)
        await pg.click('text=Test yourself')
        await pg.fill('#q','retinoblastoma')
        await pg.check('input[value="rb-genetics"]')
        await pg.click('#actions .btn.full'); await pg.wait_for_selector('.opt')
        # answer wrong deliberately: pick an option that is not correct
        opts=await pg.query_selector_all('.opt')
        await opts[0].click()
        await pg.screenshot(path='/home/claude/work/s2.png',full_page=True)
        n=await pg.locator('.review').count(); print('review shown',n)
        await pg.click('#nextBtn')
        for i in range(3):
            await pg.keyboard.press('B'); await pg.keyboard.press('Enter')
        await pg.click('#actions button:has-text("End")')
        await pg.screenshot(path='/home/claude/work/s3.png',full_page=False)
        await pg.click('#actions button:has-text("Home")')
        await pg.click('#subjSw button[data-s=pizzo]')
        await pg.click('text=Learn the topic')
        await pg.click('details.group summary')
        await pg.click('text=Select whole group')
        await pg.click('#actions .btn')
        await pg.click('text=Next'); await pg.click('#rv')
        await pg.screenshot(path='/home/claude/work/s4.png',full_page=False)
        print('errors',errs)
        await b.close()
asyncio.run(main())
