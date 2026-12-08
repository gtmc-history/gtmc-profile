from pathlib import Path
from playwright.sync_api import sync_playwright
import json, threading, http.server, functools, sys

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / ".github" / "test-output"
OUT.mkdir(exist_ok=True)
PAGES = ["index.html","projects.html","research.html","talks.html","about.html","card.html"]
WIDTHS = [320,390,768,1024,1440]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Quiet,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
BASE=f"http://127.0.0.1:{server.server_port}/"
report={"pages":[],"filters":[],"legacy":[],"external":[]}
errors=[]
def check(condition, message):
    if not condition: errors.append(message)
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for name in PAGES:
        for width in WIDTHS:
            page=browser.new_page(viewport={"width":width,"height":900},reduced_motion="reduce")
            issues=[]
            page.on("pageerror",lambda e: issues.append(str(e)))
            response=page.goto(BASE+name,wait_until="load")
            overflow=page.evaluate("Math.max(document.documentElement.scrollWidth,document.body.scrollWidth)-innerWidth")
            check(response and response.ok,f"{name} {width} HTTP")
            check(overflow<=1,f"{name} {width} overflow {overflow}")
            check(not issues,f"{name} {width} JS {issues}")
            check(page.locator("h1").count()==1,f"{name} H1")
            if width<761:
                menu=page.locator(".gp-menu-toggle")
                menu.click()
                check(menu.get_attribute("aria-expanded")=="true",f"{name} {width} menu open")
                page.keyboard.press("Escape")
                check(menu.get_attribute("aria-expanded")=="false",f"{name} {width} menu close")
                check(menu.evaluate("(el)=>document.activeElement===el"),f"{name} {width} focus restore")
            if width in (390,1440):
                page.screenshot(path=str(OUT/f"{Path(name).stem}-{width}.png"),full_page=True)
            report["pages"].append({"name":name,"width":width,"overflow":overflow,"js_errors":issues})
            page.close()
    page=browser.new_page(viewport={"width":390,"height":844},reduced_motion="reduce")
    page.goto(BASE+"index.html")
    for label,count in [("수업 연구",1),("역사 콘텐츠",2),("업무 도구",1),("강연·자료",1),("전체",5)]:
        b=page.locator("[data-filter]").filter(has_text=label)
        b.click()
        n=page.locator("[data-category]:visible").count()
        check(n==count,f"filter {label} expected {count}, got {n}")
        check(b.get_attribute("aria-pressed")=="true",f"filter pressed {label}")
        report["filters"].append({"label":label,"visible":n})
    for fragment,target in [("top","index.html#gp-main"),("classroom","research.html#questions"),("build","projects.html#tools"),("selected","index.html#gp-work"),("projects","index.html#gp-work"),("open","index.html#gp-work"),("blog","talks.html#resources"),("teach","talks.html#records"),("activity","index.html#gp-talks"),("experience","about.html#career"),("about","index.html#gp-about"),("contact","card.html")]:
        page.goto(BASE+"index.html#"+fragment)
        try: page.wait_for_url(BASE+target,timeout=5000)
        except Exception: errors.append("legacy "+fragment+" -> "+page.url)
        report["legacy"].append({"fragment":fragment,"actual":page.url.removeprefix(BASE)})
    page.goto(BASE+"index.html")
    for name in PAGES[1:]:
        page.locator(".gp-menu-toggle").click()
        page.locator(f'.gp-nav a[href="{name}"]').click()
        check(page.url==BASE+name,"navigation "+name)
        page.goto(BASE+"index.html")
    page.close()
    page=browser.new_page(viewport={"width":390,"height":844},java_script_enabled=False)
    page.goto(BASE+"index.html")
    check(page.locator(".gp-nav").is_visible(),"no-JS navigation hidden")
    check(page.locator("[data-category]:visible").count()==5,"no-JS projects")
    page.close()
    for path in ["CNAME","favicon.svg","og-profile.png","lee_myungchul.vcf","card/index.html","card/print.html","card/print-front.svg","card/print-back.svg","robots.txt","sitemap.xml"]:
        check((ROOT/path).is_file(),"missing production file "+path)
    for name in PAGES:
        source=(ROOT/name).read_text(encoding="utf-8")
        canonical="https://gtmc.kr/"+("" if name=="index.html" else name)
        check(f'rel="canonical" href="{canonical}"' in source,"canonical "+name)
        check('name="robots" content="noindex' not in source,"noindex "+name)
    # Only public landing pages, no form entry, no authenticated or private sources.
    for key,url in [
        ("history4cut","https://gtmc-history.github.io/history4cut/share.html"),
        ("newsroom1945","https://gtmc-history.github.io/games/newsroom1945/"),
        ("checker","https://gtmc-history.github.io/bokjeong-checker/"),
        ("workshop","https://gtmc-history.github.io/hilearning-ai-assessment-workshop/")]:
        page=browser.new_page(viewport={"width":1280,"height":800},accept_downloads=False)
        try:
            response=page.goto(url,wait_until="domcontentloaded",timeout=18000)
            status=response.status if response else None
            report["external"].append({"key":key,"status":status,"url":page.url})
            # External screenshots require manual review before publication.
        except Exception as exc:
            report["external"].append({"key":key,"error":str(exc)})
        finally: page.close()
    browser.close()
report["errors"]=errors
(OUT/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(report,ensure_ascii=False))
server.shutdown()
sys.exit(bool(errors))
