import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':420,'height':900})
        await pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        await pg.goto('file:///home/claude/snt-spt-101/index.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("S.session=null; startTopic('k:ct-flux'); S.session.flow.i=2; renderSlides();")
        await pg.wait_for_timeout(500); await pg.screenshot(path='slide.png',full_page=True)
        await pg.evaluate("(()=>{const id=[...BANK.keys()].find(i=>i.startsWith('c-06')&&BANK.get(i).yt); const q=BANK.get(id); S.session={topic:'mix',list:[id],pos:0,ans:{[id]:q.answer},clues:{}}; V.view='quiz'; render();})()")
        await pg.wait_for_timeout(500); await pg.screenshot(path='quiz.png',full_page=True)
        await pg.evaluate("S.session=null; V.view='cllist'; V.clBr='installation'; render(); window.scrollTo(0,0)")
        await pg.wait_for_timeout(500); await pg.screenshot(path='cl.png')
        await b.close()
asyncio.run(main())
