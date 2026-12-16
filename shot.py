from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(1440,900),(390,844),(1024,768)]:
        pg=b.new_page(viewport={'width':w,'height':h})
        pg.route('**/*rocketcdn*',lambda r:r.abort())
        pg.emulate_media(reduced_motion='reduce')
        pg.goto('file:///home/claude/d5/index.html')
        pg.screenshot(path=f's{w}.png')
        print(w,pg.evaluate('document.documentElement.scrollWidth'))
