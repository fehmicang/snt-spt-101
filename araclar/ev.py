import sys,json,asyncio,base64
PX=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==')  # images are stubbed: a failed image makes the app hide its question
from playwright.async_api import async_playwright
async def main(html,js):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        pg=await b.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file:') else r.fulfill(status=200,content_type='image/png',body=PX) if r.request.resource_type=='image' else r.abort())
        await pg.goto('file://'+html); await pg.wait_for_timeout(1500)
        r=await pg.evaluate(open(js).read())
        print(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False,indent=0))
        print('ERRS',errs[:5]); await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2]))
