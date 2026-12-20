import json,subprocess,sys,urllib.parse
def shot(name,params,w=1920,h=1080,url='panel.html'):
    h_=urllib.parse.quote(json.dumps(params,ensure_ascii=False))
    out=f'/home/user/work8/panels/{name}.png'
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={out}',f'http://localhost:8765/{url}#{h_}'],capture_output=True)
    return out
