import sys,json,asyncio
from playwright.async_api import async_playwright
async def main(html,js):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        pg=await b.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        await pg.goto('file://'+html); await pg.wait_for_timeout(1500)
        r=await pg.evaluate(open(js).read())
        print(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False,indent=0))
        print('ERRS',errs[:5]); await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2]))
