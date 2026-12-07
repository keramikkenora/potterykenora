import asyncio,sys
from playwright.async_api import async_playwright
OUT=sys.argv[1]
MARK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="#F2B33D"/><path d="M13 32 C10.5 25 12.5 19 17 15.5 C18.2 14.5 18.6 12.5 17.8 10.5 H22.2 C21.4 12.5 21.8 14.5 23 15.5 C27.5 19 29.5 25 27 32 Z" fill="#A9472B"/><ellipse cx="20" cy="10.5" rx="2.6" ry=".9" fill="#7A3019"/><path d="M14.2 22 Q20 23.6 25.8 22 M13.2 26.6 Q20 28.2 26.8 26.6" stroke="#C4603C" stroke-width="1.3" fill="none"/></svg>'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name,size,pad,bg in [('favicon-32.png',32,0,'transparent'),('apple-touch-icon.png',180,24,'#0B4F5C'),('icon-192.png',192,26,'#0B4F5C'),('icon-512.png',512,64,'#0B4F5C')]:
            pg=await b.new_page(viewport={'width':size,'height':size})
            inner=size-2*pad
            await pg.set_content(f'<html><body style="margin:0;background:{bg};width:{size}px;height:{size}px;display:grid;place-items:center">{MARK.replace("<svg ",f"<svg width={inner} height={inner} ")}</body></html>')
            await pg.screenshot(path=f'{OUT}/{name}',omit_background=(bg=='transparent'))
        await b.close()
asyncio.run(main())
