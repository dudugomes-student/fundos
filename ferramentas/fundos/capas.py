import asyncio,base64,json,sys
from playwright.async_api import async_playwright
slugs=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page();await pg.goto('http://localhost:8765/_capas.html')
        for s in slugs:
            d=await pg.evaluate('s=>capa(s)',s)
            if d.startswith('ERRO') or not d.startswith('data:image/webp'):print(s,d[:120]);continue
            open(f'capas/{s}.webp','wb').write(base64.b64decode(d.split(',')[1]));print(s,'ok')
        await b.close()
asyncio.run(main())
