import asyncio,sys
from playwright.async_api import async_playwright
OUT=sys.argv[1]
MARK='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="#F2B33D"/><g transform="translate(20 20.5) scale(1.16) translate(-19.7 -21.3)"><path d="M26.5 16.5h2.2a5 5 0 0 1 0 10h-2.2" fill="none" stroke="#A9472B" stroke-width="3.2" stroke-linecap="round"/><path d="M10.5 12.5h17v13.5a5 5 0 0 1-5 5h-7a5 5 0 0 1-5-5z" fill="#A9472B"/><path d="M10.5 12.5h17v4.2c-1.1 0-1.3 1.3-1.3 2.5s-.7 1.9-1.4 1.9-1.4-.8-1.4-2.2-.6-2-1.6-2-1.4 1-1.4 3.2-.7 2.6-1.5 2.6-1.5-.9-1.5-2.9-.4-2.7-1.4-2.7-1.4.9-1.4 2.4-.7 1.6-1.4 1.6-1.3-.8-1.3-2.1-.4-2.2-1-2.2z" fill="#0B4F5C"/><rect x="10" y="11.2" width="18" height="2.6" rx="1.3" fill="#0B4F5C"/></g></svg>'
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
