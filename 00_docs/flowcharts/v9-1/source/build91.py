# -*- coding: utf-8 -*-
# 劇本式流程圖 v8（依 spec-v6）。產 HTML -> headless Chrome 截圖成 PNG。
import os, subprocess, sys, html
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/work8/out'
VER = sys.argv[2] if len(sys.argv) > 2 else 'v9'
os.makedirs(OUT, exist_ok=True)
PAN = 'file:///mnt/project-files/flowcharts-v8/source/panels/'
KIT = 'file:///mnt/project-files/art-v8/avatar-kit-v8/'

CSS = """
*{box-sizing:border-box}
body{margin:0;width:1600px;height:900px;background:#fff;font-family:'WenQuanYi Zen Hei','Noto Sans CJK TC',sans-serif;color:#222;position:relative;overflow:hidden}
.title{position:absolute;left:40px;top:26px;border:3px solid #000;border-radius:6px;padding:12px 18px;font-size:30px;font-weight:bold;background:#fff}
.pg{position:absolute;right:40px;top:40px;font-size:20px;color:#888}
.tag{position:absolute;right:40px;top:72px;font-size:16px;color:#444}
.role{background:#c9d0dd;border:2px solid #8a94a8;border-radius:6px;padding:10px 14px;font-size:19px;text-align:center;line-height:1.35}
.act{background:#000;color:#fff;border-radius:6px;padding:10px 16px;font-size:20px;text-align:center;line-height:1.35;font-weight:bold}
.sys{background:#8c9199;color:#fff;border:2px solid #6d727a;border-radius:6px;padding:10px 12px;font-size:18px;text-align:center;line-height:1.35}
.sys.pend,.role.pend{background:#fff;color:#444;border:2px dashed #666}
.ar{width:34px;height:0;border-top:3px solid #000;position:relative;flex:none}
.ar:after{content:'';position:absolute;right:-2px;top:-8px;border-left:11px solid #000;border-top:6px solid transparent;border-bottom:6px solid transparent}
.chain{position:absolute;left:40px;top:118px;display:flex;align-items:center;gap:0}
.chain>div{flex:none}
.ex{position:absolute;font-size:15px;border:1px solid #bbb;border-radius:6px;padding:6px 10px;color:#444;background:#fff;line-height:1.35}
.sub{position:absolute;left:40px;top:272px;font-size:17px;color:#666}
.fr{position:absolute;width:600px;height:338px;border:3px solid #222;border-radius:8px;overflow:hidden;background-size:cover;background-position:center}
.flab{position:absolute;font-size:18px;font-weight:bold;color:#222}
.fcap{position:absolute;font-size:16px;color:#444;width:600px;text-align:center}
.bigar{position:absolute;width:0;height:0}
.bar{position:absolute;height:0;border-top:4px solid #000}
.bar:after{content:'';position:absolute;right:-3px;top:-10px;border-left:14px solid #000;border-top:8px solid transparent;border-bottom:8px solid transparent}
.chip{position:absolute;border-radius:16px;padding:4px 12px;font-size:15px;white-space:nowrap;line-height:1.3;background:#fff;border:2px solid #222;color:#222}
.chip.task{background:#161616;color:#fff;border-color:#161616;font-size:16px}
.chip.time{font-size:20px;font-weight:bold;border-radius:10px;padding:2px 12px}
.chip.org{border-color:#e8832a}.chip.blu{border-color:#2f6fb5}
.chip.grn{background:#3d9a4f;border-color:#3d9a4f;color:#fff;font-size:16px}
.chip.yel{background:#f6d34a;border-color:#b8941b}
.chip.lock{background:#bbb;border-color:#999;color:#555}
.chip.red{background:#fde8e8;border-color:#d94b4b;color:#b02a2a}
.chip.redf{background:#d94b4b;border-color:#d94b4b;color:#fff;font-size:16px}
.chip.pend{border-style:dashed;border-color:#666;background:#fffbe9}
.slot{position:absolute;border-radius:8px;border:3px dashed;background:rgba(255,255,255,.88);font-size:14px;display:flex;align-items:center;justify-content:center;color:#777;text-align:center;line-height:1.2}
.slot.o{border-color:#e8832a}.slot.b{border-color:#2f6fb5}
.slot.on{border-style:solid;background:#fff;color:#222}
.poly{position:absolute;background:#fff;border:2px solid #444;padding:4px 4px 16px;box-shadow:2px 3px 5px rgba(0,0,0,.3)}
.poly i{display:block;width:100%;height:100%;background-repeat:no-repeat}
.poly b{position:absolute;bottom:1px;left:0;right:0;text-align:center;font-size:11px;font-weight:normal;color:#444}
.poly u{position:absolute;left:30%;top:-9px;width:40%;height:14px;background:#efc65a;opacity:.85;text-decoration:none}
.play{position:absolute;right:6px;top:6px;width:20px;height:20px;border-radius:50%;background:#555;color:#fff;font-size:10px;text-align:center;line-height:20px}
.info{position:absolute;left:40px;top:716px;width:1520px;display:flex;gap:14px}
.ib{border:2px solid #333;border-radius:8px;padding:8px 12px;font-size:16px;line-height:1.4;flex:1;background:#fff}
.ib h4{margin:0 0 3px;font-size:15px;color:#555}
.ib.pend{border-style:dashed;border-color:#666;background:#fffbe9}
.ib.fail{border-color:#d94b4b;background:#fff3f3}
.ib.fail h4{color:#b02a2a}
.legend{position:absolute;left:40px;top:866px;font-size:14px;color:#555;display:flex;gap:18px;align-items:center;white-space:nowrap}
.sw{display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:-2px;margin-right:4px;border:1px solid #666}
.prog{position:absolute;display:flex;gap:6px;font-size:13px}
.prog span{border:2px solid #222;border-radius:12px;padding:1px 9px;background:#fff}
.prog span.now{background:#f6d34a}
.prog span.dn{background:#3d9a4f;color:#fff;border-color:#3d9a4f}
"""

LEG = ('<div class="legend">版本 %s · 依 spec-v6 草案 · 範例值只為說明，不是定案　|　'
       '<span><i class="sw" style="background:#c9d0dd"></i>角色</span>'
       '<span><i class="sw" style="background:#000"></i>觸發動作</span>'
       '<span><i class="sw" style="background:#8c9199"></i>系統動作</span>'
       '<span><i class="sw" style="background:#fff"></i>使用者看到的畫面</span>'
       '<span><i class="sw" style="background:#f6d34a"></i>可操作</span>'
       '<span><i class="sw" style="background:#bbb"></i>鎖定</span>'
       '<span><i class="sw" style="background:#3d9a4f"></i>完成</span>'
       '<span><i class="sw" style="background:#fde8e8;border-color:#d94b4b"></i>失敗備案</span>'
       '<span><i class="sw" style="background:#fffbe9;border:1px dashed #666"></i>待定（還沒定）</span>'
       '<span><i class="sw" style="background:#fff;border:2px solid #e8832a"></i>橘＝阿姆斯特丹</span>'
       '<span><i class="sw" style="background:#fff;border:2px solid #2f6fb5"></i>藍＝高雄</span></div>') % VER


def chip(t, x, y, c=''):
    return f'<div class="chip {c}" style="left:{x}px;top:{y}px">{t}</div>'


def slot(x, y, w, h, side, txt='', on=False, inner=''):
    return f'<div class="slot {side} {"on" if on else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner or txt}</div>'


def crop(img, x0, y0, x1, y1, w, h):
    """用 1920x1080 場景圖的 (x0,y0)-(x1,y1) 區域填滿 w x h 方塊"""
    sx = w / (x1 - x0)
    sy = h / (y1 - y0)
    s = max(sx, sy)
    return (f'background-image:url({PAN}{img}.png);background-size:{1920*s:.1f}px {1080*s:.1f}px;'
            f'background-position:{-x0*s:.1f}px {-y0*s:.1f}px')


def poly(x, y, w, h, rot, img='empty', box=(225, 765, 505, 930), cap='07:50 組員拍的（示意）', play=True):
    inner_w, inner_h = w - 12, h - 26
    st = crop(img, *box, inner_w, inner_h)
    return (f'<div class="poly" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<u></u><i style="{st}"></i>{"<span class=play>▶</span>" if play else ""}<b>{cap}</b></div>')


def card(x, y, label, side, down=False, rot=0, w=58, h=78):
    col = '#e8832a' if side == 'o' else '#2f6fb5'
    if down:
        return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px solid {col};border-radius:6px;'
                f'background:repeating-linear-gradient(45deg,#fff,#fff 5px,{col}33 5px,{col}33 10px);transform:rotate({rot}deg);box-shadow:1px 2px 4px rgba(0,0,0,.3)"></div>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px solid {col};border-radius:6px;background:#fff;'
            f'transform:rotate({rot}deg);box-shadow:1px 2px 4px rgba(0,0,0,.3);font-size:13px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.2;padding:2px">{label}</div>')


def mini(x, y, w, h, who, img='a_walk'):
    """放進格右半的『行動』縮圖：從場景裁出訪客"""
    return f'<i style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{crop(img,700,430,1300,900,w,h)}"></i>'


def frame(x, y, img, overlays='', label='', cap='', style='', fid=''):
    bg = f'background-image:url({PAN}{img}.png);' if img else ''
    s = f'<div class="flab" style="left:{x}px;top:{y-30}px">{label}</div>'
    s += f'<div class="fr" style="left:{x}px;top:{y}px;{bg}{style}">{overlays}</div>'
    if cap:
        s += f'<div class="fcap" style="left:{x}px;top:{y+346}px">{cap}</div>'
    return s


def bigarrow(x, y, w, lab=''):
    s = f'<div class="bar" style="left:{x}px;top:{y}px;width:{w}px"></div>'
    if lab:
        s += f'<div style="position:absolute;left:{x-6}px;top:{y-40}px;width:{w+12}px;text-align:center"><span class="act" style="font-size:15px;padding:4px 8px;display:inline-block">{lab}</span></div>'
    return s


def chain(items, x=40, y=118):
    """items: list of (kind, text). kind: role/act/sys/pend"""
    s = f'<div class="chain" style="left:{x}px;top:{y}px">'
    for i, (k, t, w) in enumerate(items):
        if i:
            s += '<div class="ar"></div>'
        cls = {'role': 'role', 'act': 'act', 'sys': 'sys', 'pend': 'sys pend', 'rolep': 'role pend'}[k]
        s += f'<div class="{cls}" style="width:{w}px">{t}</div>'
    return s + '</div>'


def info(items):
    """items: (kind, head, text) kind: '' / pend / fail"""
    s = '<div class="info">'
    for k, h, t in items:
        s += f'<div class="ib {k}"><h4>{h}</h4>{t}</div>'
    return s + '</div>'


def page(n, total, title, tag, body, name, H=None):
    extra = ''
    if name in BANDS:
        H = 1380
        body += band_html(BANDS[name])
        extra = '.info{top:1190px}.legend{top:1346px}'
    if H:
        extra += f'body{{height:{H}px}}'
        if name not in BANDS:
            extra += f'.legend{{top:{H-36}px}}'
    h = (f'<!doctype html><meta charset=utf-8><style>{CSS}{extra}</style><body>'
         f'<div class="title">{title}</div><div class="pg">{n}/{total}</div><div class="tag">{tag}</div>'
         f'{body}{LEG}</body>')
    p = f'{OUT}/{name}.html'
    open(p, 'w').write(h)
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    f'--window-size=1600,{H or 900}', '--virtual-time-budget=2500', f'--screenshot={OUT}/{name}.png',
                    f'file://{p}'], capture_output=True)


def prog(x, y, now):
    names = ['早晨', '中午', '傍晚', '半夜/清晨?']
    s = f'<div class="prog" style="left:{x}px;top:{y}px">'
    for i, nme in enumerate(names):
        c = 'dn' if i < now else ('now' if i == now else '')
        s += f'<span class="{c}">{nme}</span>'
    return s + '</div>'


def head_pick(sel):
    s = ''
    for i in range(1, 6):
        b = '4px solid #f6d34a' if i == sel else '2px solid #bbb'
        s += (f'<div style="position:absolute;left:{36+i*86-86+0}px;top:92px;width:78px;height:78px;border:{b};'
              f'border-radius:10px;background:#fff url({KIT}parts/khh/head_{i}.png) center/64px no-repeat"></div>')
    for i in range(1, 5):
        b = '4px solid #f6d34a' if i == 3 else '2px solid #bbb'
        s += (f'<div style="position:absolute;left:{36+(i-1)*86}px;top:186px;width:78px;height:60px;border:{b};'
              f'border-radius:10px;background:#fff url({KIT}parts/khh/hat_{i}.png) center/60px no-repeat"></div>')
    return s


TOTAL = 21
FX, FY = 40, 340     # 前
GX = 960             # 後
PAGES = []

# ============ 0 總覽 ============
def p0():
    b = ''
    # 劇本主線縮圖
    steps = [('S1', '開局', 'a_idle', 40), ('S2', '給任務', 'a_idle', 250), ('S3', '在地人放片段', 'a_place', 460),
             ('S4', '訪客行動', 'a_walk', 670), ('S5', '格補滿→下一段', 'a_meet', 880)]
    for code, nm, im, x in steps:
        b += f'<div style="position:absolute;left:{x}px;top:120px;width:190px;height:106px;border:3px solid #222;border-radius:8px;background:url({PAN}{im}.png) center/cover"></div>'
        b += f'<div style="position:absolute;left:{x}px;top:232px;width:190px;text-align:center;font-size:17px"><b>{code}</b> {nm}</div>'
        if x < 880:
            b += f'<div class="bar" style="left:{x+194}px;top:173px;width:12px;border-top-width:3px"></div>'
    # 迴圈框
    b += '<div style="position:absolute;left:446px;top:104px;width:652px;height:170px;border:3px dashed #888;border-radius:12px"></div>'
    b += '<div style="position:absolute;left:452px;top:84px;background:#fff;padding:0 6px;font-size:15px;color:#555">一段（早晨→中午→傍晚→夜晚，段數待定）重複</div>'
    b += f'<div style="position:absolute;left:1070px;top:260px;font-size:14px;color:#555">↺ 回到 S2</div>'
    # 後段
    steps2 = [('S6', '一天完成·解鎖', 'empty', 1130), ('S7', '鏡頭拼貼化·同框', 'a_both_arrive', 1340)]
    for code, nm, im, x in steps2:
        b += f'<div style="position:absolute;left:{x}px;top:120px;width:190px;height:106px;border:3px solid #222;border-radius:8px;background:url({PAN}{im}.png) center/cover"></div>'
        b += f'<div style="position:absolute;left:{x}px;top:232px;width:200px;text-align:center;font-size:17px"><b>{code}</b> {nm}</div>'
    b += '<div class="bar" style="left:1098px;top:173px;width:30px;border-top-width:3px"></div>'
    b += '<div class="bar" style="left:1322px;top:173px;width:16px;border-top-width:3px"></div>'
    b += '<div style="position:absolute;left:1340px;top:300px;width:190px;font-size:15px;color:#444;text-align:center">S8 換邊 → 做另一城的一天<br>→ 兩張城市一天海報</div>'
    b += '<div class="chip pend" style="left:1130px;top:270px">解鎖為了什麼？未確認</div>'
    b += '<div class="chip pend" style="left:460px;top:290px">每格「有重量的決定」未解</div>'
    b += '<div class="chip pend" style="left:700px;top:290px">片段誰產、什麼形式？之後再想</div>'
    # 失敗路徑
    b += '<div style="position:absolute;left:40px;top:372px;font-size:20px;font-weight:bold;color:#b02a2a">失敗路徑（紅）：任何一步都可能掉進這六條</div>'
    fails = [('F1', '對岸斷線', '改播預錄：在地人放片段、抵達鏡頭', '全程'),
             ('F2', '鏡頭拼貼化失敗', '改靜態拼貼照或預錄片', 'S7'),
             ('F3', '骨架認不到', '化身停住＋提示；改按鈕操作', 'S4'),
             ('F4', '沒趕上時限', '收進海報「晚到的版本」，不扣分', 'S4→S5')]
    for i, (c, t, d, w) in enumerate(fails):
        x = 40 + i * 385
        b += (f'<div style="position:absolute;left:{x}px;top:412px;width:360px;height:116px;border:3px solid #d94b4b;background:#fff3f3;border-radius:10px;padding:10px 14px;font-size:18px;line-height:1.45">'
              f'<b style="color:#b02a2a">{c} {t}</b>　<span style="font-size:14px;color:#777">發生在 {w}</span><br>{d}</div>')
    # 待確認
    b += '<div style="position:absolute;left:40px;top:560px;font-size:20px;font-weight:bold">還沒定、圖上標虛線的地方（詳見第 16 頁）</div>'
    pend = ['① 「抵達的一刻」當解鎖：他看過示意圖，沒明確說採用', '② 接法 A（在地人先放）／B（誰先都行）：說看不出差別，未選',
            '③ 計分：只當作品／共同進度／原案積分軟版，卡片未回覆', '④ 時段任務：認可「重整設計」，但段數與每段任務未定',
            '⑤ 卡牌／片段內容：他說「之後再想」，來源只是方向']
    for i, t in enumerate(pend):
        b += f'<div class="chip pend" style="left:{40+(i%2)*760}px;top:{604+(i//2)*44}px;font-size:17px;border-radius:10px">{t}</div>'
    b += ('<div style="position:absolute;left:40px;top:760px;font-size:16px;color:#555;line-height:1.6">怎麼讀這套圖：S1–S8 各一頁劇本（誰→動作→系統→畫面前後），F1–F4 是失敗路徑頁，第 17–19 頁是模擬圖（以畫面為主）。<br>'
          '全部沒有分數、不判對錯、不排名。圖中畫面是示意，片段與鏡頭都不是真實素材。</div>')
    page(1, TOTAL, '總覽：雙城一天（頁面地圖）', '給誰看：全組｜用途：先看全貌，再翻各劇本頁', b, '00-總覽')


# ============ S1 開局 ============
def p1():
    ch = chain([('role', '兩位組員<br>（各在自己城市）', 170), ('act', '各自選造型，<br>按「準備好」', 190),
                ('sys', '兩端連線，<br>確認彼此在線', 190), ('sys', '鏡頭確認骨架<br>（13 個關節）', 190),
                ('sys', '載入阿姆斯特丹的早晨<br>（第一輪誰當訪客：待定）', 260)])
    ch += '<div class="ex" style="left:210px;top:216px">ex. 高雄組員選 頭5款之1、帽子3、按準備好</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = head_pick(1) + chip('選你的造型', 36, 40, 'task') + chip('準備好', 440, 282, 'yel') + chip('高雄：選造型中', 380, 40, 'blu')
    ov += chip('阿姆斯特丹：未就位', 36, 268, 'org')
    b += frame(FX, FY, '', ov, '高雄端 · 造型選擇', '預設：造型第 1 款；選好前可重選', style='background:#f3ecdc')
    ov2 = chip('08:15', 20, 14, 'time') + chip('高雄訪客（藍）', 150, 270, 'blu') + chip('阿姆斯特丹在地人（橘）', 330, 270, 'org') + chip('已就位：鎖定造型', 380, 14, 'lock')
    b += frame(GX, FY, 'a_idle', ov2, '大螢幕 · 兩邊就位', '按下後造型鎖定，一天開始')
    b += bigarrow(660, 510, 280, '按「準備好」')
    b += info([('', '預設狀態', '造型第 1 款；化身站在起點不動。'),
               ('', '怎麼回去', '按「準備好」前可重選；按下後鎖定到這一天結束。'),
               ('fail', '失敗路徑 → F1', '對岸 5 秒沒回應＝斷線；訪客斷線 6 秒後、在地人斷線 10 秒後改預錄（都是假設值）。'),
               ('pend', '待定', '第一輪誰當訪客；造型要開放幾款。')])
    page(2, TOTAL, 'S1 開局：兩位就位', '觸發：兩位按「準備好」', b, '01-S1開局')


# ============ S2 給任務 ============
def p2():
    ch = chain([('role', '系統<br>（每段開始自動）', 190), ('act', '進入第 1 段<br>「早晨」', 170),
                ('sys', '顯示任務卡<br>＋時鐘 08:15', 190), ('sys', '帶入上一段結果<br>（第 1 段沒有）', 200),
                ('pend', '發在地人牌堆<br>（張數待定）', 190)])
    ch += '<div class="ex" style="left:250px;top:216px">ex. 任務：08:30 前買到早餐並會合</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = chip('08:15', 20, 14, 'time') + prog(180, 20, -1)
    b += frame(FX, FY, 'a_idle', ov, '大螢幕 · 開段前', '預設：進度條都是空的')
    ov2 = (chip('任務：08:30 前買到早餐並會合', 130, 12, 'task') + chip('08:15', 20, 14, 'time') + prog(150, 54, 0) +
           slot(150, 90, 150, 80, 'o', '待放片段') + slot(306, 90, 150, 80, 'b', '待放行動') + chip('這一格補滿 = 過關', 220, 178, 'pend'))
    b += frame(GX, FY, 'a_idle', ov2, '大螢幕 · 任務出現', '任務與空格出現；不用操作，等在地人')
    b += bigarrow(660, 510, 280, '自動，約 1 秒')
    b += info([('', '預設狀態', '格是空的：左半＝在地人的片段，右半＝訪客的行動。'),
               ('', '怎麼回去', '不用回去；任務卡一直在畫面上方，可再看一次。'),
               ('fail', '失敗路徑 → F1', '斷線時任務由預錄版的同一張任務卡接手。'),
               ('pend', '待定', '一天幾段、每段任務與時長；牌堆張數（圖上 3 張是假設）。')])
    page(3, TOTAL, 'S2 給任務：一段開始', '觸發：系統進入新的一段', b, '02-S2給任務')


# ============ S3 在地人放片段 ============
def p3():
    ch = chain([('role', '在地人<br>（阿姆斯特丹組員）', 190), ('act', '手勢：抓一張片段牌，<br>前推放進左半格', 270),
                ('sys', '辨識手勢（抓取→前推）', 210), ('sys', '片段貼進左半格，<br>不寫解說', 200), ('sys', '牌堆 3 張 → 2 張<br>（整天有限）', 180)])
    ch += '<div class="ex" style="left:230px;top:216px">ex. 抓「早晨騎車」片段（07:50 組員自己拍）</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('任務：08:30 前買到早餐並會合', 130, 12, 'task') + chip('08:19', 20, 14, 'time') +
          slot(150, 90, 150, 80, 'o', '待放片段') + slot(306, 90, 150, 80, 'b', '待放行動') +
          poly(20, 190, 70, 70, -8, cap='') + poly(60, 200, 70, 70, 6, cap='') + poly(100, 210, 70, 70, -2, cap='牌堆 3') +
          chip('在地人端 · 手握拳', 380, 290, 'org'))
    b += frame(FX, FY, 'a_idle', ov, '在地人端 · 放之前', '預設：牌堆 3 張在手邊，左半格空著')
    ov2 = (chip('任務：08:30 前買到早餐並會合', 130, 12, 'task') + chip('08:19', 20, 14, 'time') +
           slot(150, 90, 150, 100, 'o', '', on=True, inner='') + poly(158, 92, 134, 100, -3, cap='07:50 組員拍的（示意）') +
           slot(306, 90, 150, 80, 'b', '待放行動') + chip('牌堆 2', 20, 290, 'org') + chip('不寫意思', 150, 200, 'pend'))
    b += frame(GX, FY, 'a_place', ov2, '大螢幕 · 放之後（訪客端同畫面）', '左半有片段、右半還空著，格還沒亮')
    b += bigarrow(660, 510, 280, '按「放進我的半格」')
    b += info([('', '預設狀態', '牌堆滿；左半格空；訪客端看到的是「待放片段」。'),
               ('', '怎麼回去', '放錯怎麼收回：待定（建議 3 秒內可拖回，沒試過）。'),
               ('fail', '失敗路徑 → F1 / 手勢認不到', '手勢沒辨識到：畫面出現可點的「放這張」按鈕，改用按的。'),
               ('pend', '待定', '片段來源與形式（組員實拍只是方向）；A 在地人先放／B 誰先都行。')])
    page(4, TOTAL, 'S3 在地人放片段', '觸發：在地人做「抓取→前推」手勢', b, '03-S3在地人放片段')


# ============ S4 訪客行動 ============
def p4():
    ch = chain([('role', '訪客<br>（高雄組員）', 150), ('act', '站在鏡頭前，照自己看到<br>的片段「走、停、伸手」', 290),
                ('sys', '鏡頭本機分析骨架<br>13 個關節', 200), ('sys', '化身依骨架走位', 170), ('sys', '行動貼進右半格；<br>下一片段預告出現', 230)])
    ch += '<div class="ex" style="left:190px;top:216px">ex. 往右走兩步，伸手拿咖啡</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('08:19', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + poly(158, 72, 134, 100, -3, cap='07:50 組員拍的（示意）') +
          slot(306, 70, 150, 80, 'b', '待放行動') + chip('化身在起點，不動', 20, 290, 'blu'))
    b += frame(FX, FY, 'a_place', ov, '大螢幕 · 行動前', '預設：化身站在起點不動')
    ov2 = (chip('08:24', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + poly(158, 72, 134, 100, -3, cap='07:50 組員拍的（示意）') +
           slot(306, 70, 150, 100, 'b', '', on=True) + mini(312, 74, 138, 92, '訪客') + chip('行動', 372, 150, 'blu') +
           chip('下一片段：咖啡攤前排隊', 330, 290, 'org'))
    b += frame(GX, FY, 'a_walk', ov2, '大螢幕 · 行動後', '化身走到路中；右半格有了；格還沒亮（還沒會合）')
    b += bigarrow(660, 510, 280, '走、停、伸手')
    b += ('<div class="chip pend" style="left:700px;top:660px;font-size:14px;border-radius:10px;line-height:1.4">'
          '待定：這一步玩家做什麼「有重量的決定」？<br>A 在地人先放、訪客再補　／　B 兩邊各放一張、誰先都行<br>（他看不出差別，未選）</div>')
    b += info([('', '預設狀態', '化身站在起點；訪客退出鏡頭時化身停住。'),
               ('', '怎麼回去', '走位不能「撤回」；想換做法，退出鏡頭再來一次，右半格內容以最後一次為準。'),
               ('fail', '失敗路徑 → F3 / F4', '骨架認不到 → F3；08:30 到了格還沒滿 → F4。'),
               ('pend', '待定', '可辨識動作只先假設走、停、拿、舉手；準確度沒實測。')])
    page(5, TOTAL, 'S4 訪客行動：身體補上右半格', '觸發：訪客在鏡頭前動作', b, '04-S4訪客行動')


# ============ S5 格補滿 ============
def p5():
    ch = chain([('role', '兩位組員<br>（兩半都已放）', 170), ('act', '訪客走到咖啡亭<br>與在地人會合', 220),
                ('sys', '偵測兩半都有、<br>08:30 前會合', 220), ('sys', '格亮起＋播放，<br>收進海報', 190), ('sys', '把結果帶進下一段<br>（手上有什麼）', 200)])
    ch += '<div class="ex" style="left:210px;top:216px">ex. 08:29 會合；手上多了「咖啡」</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('08:27', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + poly(158, 72, 134, 100, -3, cap='07:50 組員拍的（示意）') +
          slot(306, 70, 150, 100, 'b', '', on=True) + mini(312, 74, 138, 92, '訪客') + chip('還沒會合', 420, 290, 'pend'))
    b += frame(FX, FY, 'a_walk', ov, '大螢幕 · 會合前', '兩半都有，格還沒亮')
    ov2 = (chip('08:29', 20, 14, 'time') + chip('會合了，早晨完成', 140, 12, 'grn') + prog(150, 54, 1) +
           f'<div style="position:absolute;left:142px;top:86px;width:324px;height:114px;border:5px solid #3d9a4f;border-radius:10px"></div>' +
           slot(150, 92, 150, 100, 'o', '', on=True) + poly(158, 94, 134, 100, -3, cap='07:50 組員拍的（示意）') +
           slot(306, 92, 150, 100, 'b', '', on=True) + mini(312, 96, 138, 92, '訪客') +
           chip('翻牌後要做什麼：待定', 110, 100, 'pend') + chip('等主持按「下一段」', 400, 100, 'yel') + chip('手上：咖啡 → 帶進中午', 330, 290, 'blu') + chip('牌堆 2', 20, 290, 'org'))
    b += frame(GX, FY, 'a_meet', ov2, '大螢幕 · 會合後', '格亮起、進度條前進；沒有分數')
    b += bigarrow(660, 510, 280, '08:29 會合')
    b += info([('', '預設狀態', '格未亮；中午以後的段落鎖著（灰）。'),
               ('', '怎麼回去', '主持按「下一段」才回到 S2（不自動跳，翻牌時不停、會合後才停）；已收進海報的格不再改。'),
               ('fail', '失敗路徑 → F4', '08:30 過了還沒會合：不是失敗，收成「晚到的版本」繼續。'),
               ('pend', '待定', '「上一段結果」具體改變什麼（沒趕上、手上物品、牌數）；沒試玩過。')])
    page(6, TOTAL, 'S5 格補滿：過關，進下一段', '觸發：兩半都放好且會合', b, '05-S5格補滿')


# ============ S6 解鎖 ============
def p6():
    ch = chain([('role', '系統<br>（最後一段補滿）', 190), ('act', '第 4 段補滿', 150),
                ('sys', '四格拼成一張海報', 190), ('sys', '解鎖「抵達的一刻」<br>（按鈕由灰變黃）', 220), ('sys', '拼貼紙片等待撕開', 200)])
    ch += '<div class="ex" style="left:200px;top:216px">ex. 早晨／中午／傍晚／夜晚 四格都打勾（段數待定）</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    tiles = ''
    cols = ['#f6e6b8', '#bcd7e8', '#f0b27a', '#4a5a85']
    nm = ['早晨', '中午', '傍晚', '夜晚']
    for i in range(4):
        tiles += (f'<div style="position:absolute;left:{40+i*128}px;top:90px;width:116px;height:150px;border:4px solid #3d9a4f;border-radius:8px;background:{cols[i]}">'
                  f'<div style="position:absolute;bottom:6px;width:100%;text-align:center;font-size:15px;color:{"#fff" if i==3 else "#222"}">{nm[i]}</div>'
                  f'<div style="position:absolute;right:-8px;top:-10px;width:22px;height:22px;border-radius:50%;background:#3d9a4f;color:#fff;text-align:center;font-size:14px;line-height:22px">✓</div></div>')
    ov = chip('一整天拼好了', 200, 30, 'grn') + tiles + chip('抵達的一刻', 220, 270, 'lock') + chip('鎖定中', 380, 270, 'lock')
    b += frame(FX, FY, 'empty', ov, '大螢幕 · 解鎖前', '預設：「抵達的一刻」是灰色，點不了')
    ov2 = (chip('解鎖：撕開看看', 200, 20, 'task') +
           '<div style="position:absolute;left:150px;top:70px;width:300px;height:190px;border:3px solid #222;background:rgba(255,255,255,.35)"></div>' +
           '<div style="position:absolute;left:30px;top:60px;width:130px;height:200px;border:4px solid #222;border-radius:8px;background:#f6e6b8;transform:rotate(-12deg);box-shadow:2px 3px 6px rgba(0,0,0,.4)"></div>' +
           '<div style="position:absolute;left:440px;top:60px;width:130px;height:200px;border:4px solid #222;border-radius:8px;background:#4a5a85;transform:rotate(12deg);box-shadow:2px 3px 6px rgba(0,0,0,.4)"></div>' +
           chip('進入抵達的一刻', 220, 280, 'yel'))
    b += frame(GX, FY, 'empty', ov2, '大螢幕 · 解鎖後', '紙片向兩側撕開，按鈕變黃可按')
    b += bigarrow(660, 510, 280, '第 4 段補滿')
    b += ('<div class="chip pend" style="left:700px;top:660px;font-size:14px;border-radius:10px;line-height:1.4">'
          '待定：解鎖是為了什麼？怎樣不只是「看」？<br>（建議：抵達的一刻；他看了示意圖，沒明確說採用）</div>')
    b += info([('', '預設狀態', '解鎖前按鈕灰、點了沒反應。'),
               ('', '怎麼回去', '看完可按「回海報」；海報不會被改。'),
               ('fail', '失敗路徑 → F1 / F2', '對岸沒人或鏡頭不行：這一頁照樣解鎖，下一頁播預錄／靜態。'),
               ('pend', '待定', '一天段數；是否需要這個解鎖；計分（現以「完成＋解鎖」頂替）。')])
    page(8, TOTAL, 'S6 一天完成：解鎖「抵達的一刻」', '觸發：最後一段補滿', b, '07-S6解鎖')


# ============ S7 鏡頭拼貼化同框 ============
def p7():
    ch = chain([('role', '在地人<br>（阿姆斯特丹組員）', 190), ('act', '按「現在」打開鏡頭，<br>走進畫面', 220),
                ('sys', '鏡頭影像→拼貼化<br>（色塊、紙邊）', 210), ('sys', '傳到高雄端<br>（方式：技術串查證中）', 240), ('sys', '訪客化身疊進，同框', 200)])
    ch += '<div class="ex" style="left:230px;top:216px">ex. 08:47 的阿姆斯特丹運河邊，咖啡亭前</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = chip('組員手機看到的原始鏡頭', 150, 14, 'red') + chip('直接播：太真實，和拼貼差太多', 120, 290, 'red')
    b += frame(FX, FY, 'cam_raw', ov, '在地人端預覽 · 原始鏡頭', '預設：只有在地人自己看得到，大螢幕不播')
    ov2 = chip('此刻的阿姆斯特丹', 20, 16, 'org') + chip('08:47', 500, 14, 'time') + chip('訪客的化身走進來了', 200, 290, 'blu')
    b += frame(GX, FY, 'a_both_arrive', ov2, '大螢幕 · 拼貼化後同框', '兩人同框；左右是同一個街景，只差處理方式')
    b += bigarrow(660, 510, 280, '按「現在」')
    b += info([('', '預設狀態', '解鎖後等待在地人按「現在」；沒按就停在撕開的海報。'),
               ('', '怎麼回去', '「回海報」；再按一次「現在」可重開鏡頭。'),
               ('fail', '失敗路徑 → F2', '拼貼化跑不動或鏡頭太暗：降級成靜態拼貼照或預錄。'),
               ('pend', '待定（未實測）', '手機跑拼貼化是否順；人臉是否還認得出；怎麼跨城傳影像。')])
    page(9, TOTAL, 'S7 抵達的一刻：鏡頭先拼貼化，再同框', '觸發：在地人按「現在」', b, '08-S7鏡頭同框')


# ============ S8 換邊 ============
def p8():
    ch = chain([('role', '兩位組員', 130), ('act', '按「換邊」', 130), ('sys', '把第一張海報<br>存起來', 170),
                ('sys', '角色對調：高雄＝在地人、<br>阿姆斯特丹＝訪客', 260), ('sys', '載入高雄的早晨，<br>回到 S2', 220)])
    ch += '<div class="ex" style="left:200px;top:216px">ex. 阿姆斯特丹組員這次當訪客，走進高雄的早餐店街</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    posters = ''
    for i, c in enumerate(['#f6e6b8', '#bcd7e8', '#f0b27a', '#4a5a85']):
        posters += f'<div style="position:absolute;left:{50+i*60}px;top:{100+(i%2)*8}px;width:54px;height:84px;border:3px solid #222;background:{c};transform:rotate({(-1)**i*3}deg)"></div>'
    ov = chip('阿姆斯特丹的一天（第 1 張海報）', 160, 18, 'org') + posters + chip('✓ 已存', 300, 120, 'grn') + chip('換邊', 420, 280, 'yel')
    b += frame(FX, FY, '', ov, '大螢幕 · 換邊前', '預設：第一張海報展示中', style='background:#f3ecdc')
    ov2 = chip('08:15', 20, 14, 'time') + chip('阿姆斯特丹訪客（橘）', 80, 270, 'org') + chip('高雄在地人（藍）', 370, 270, 'blu') + chip('任務：08:30 前吃到蛋餅並會合（示意）', 120, 12, 'task')
    b += frame(GX, FY, 'k_swap', ov2, '大螢幕 · 換邊後', '角色顏色不變：橘仍是阿姆斯特丹')
    b += bigarrow(660, 510, 280, '按「換邊」')
    b += info([('', '預設狀態', '換邊前兩人都沒有角色；按下後立刻對調。'),
               ('', '怎麼回去', '不回頭；全部結束後輸出「兩張城市一天海報」。'),
               ('fail', '失敗路徑 → F1', '斷線時第二輪全用預錄（高雄在地人預先拍好的片段）。'),
               ('pend', '待定', '第二輪的片段要高雄組員另外實拍；展演總時長塞不塞得下兩輪。')])
    page(10, TOTAL, 'S8 換邊：做另一座城市的一天', '觸發：按「換邊」', b, '09-S8換邊')


# ============ 失敗頁 ============
def f1():
    ch = chain([('role', '系統<br>（偵測）', 120), ('act', '對岸 5 秒<br>沒有回應', 160), ('sys', '切到預錄備案', 170),
                ('sys', '補上預錄的牌<br>與抵達鏡頭', 230), ('sys', '畫面標示「預錄」', 190)])
    ch += '<div class="ex" style="left:170px;top:216px">ex. 08:19 在地人這邊掉線；5 秒是假設值</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = chip('● 連線中', 460, 14) + chip('08:19', 20, 14, 'time') + slot(150, 90, 150, 80, 'o', '待放片段') + slot(306, 90, 150, 80, 'b', '待放行動')
    b += frame(FX, FY, 'a_idle', ov, '大螢幕 · 正常', '預設：對岸在線')
    ov2 = ('<div style="position:absolute;left:0;top:0;width:600px;height:44px;background:#d94b4b;color:#fff;font-size:20px;line-height:44px;text-align:center;font-weight:bold">阿姆斯特丹那邊斷線了，先用預錄的牌補上，畫面會標「預錄」</div>' + chip('08:19', 20, 54, 'time') + chip('預錄', 430, 270, 'red') +
           slot(150, 90, 150, 100, 'o', '', on=True) + card(184, 100, '', 'o', down=True, w=82, h=82) + chip('預錄', 200, 186, 'red') + slot(306, 90, 150, 80, 'b', '待放行動'))
    b += frame(GX, FY, 'a_place', ov2, '大螢幕 · 改播預錄', '遊戲不中斷；訪客照樣完成這一格')
    b += bigarrow(660, 510, 280, '5 秒沒回應')
    b += info([('', '預設狀態', '連線中（小圓點＋文字，綠色只留給「完成」）。'),
               ('', '怎麼回去', '對岸手機回來 → 下一段自動接回，不需要按鈕；不在一段中間切。'),
               ('fail', '最壞情況', '預錄也缺：用「示意畫面」並明寫「示意」，不能裝成真人。'),
               ('pend', '待定', '預錄要錄哪些片段、多長；5 秒門檻要實測。')])
    page(11, TOTAL, 'F1 失敗路徑：對岸斷線 → 預錄', '觸發：對岸 5 秒沒回應（全程可能發生）', b, '10-F1斷線')


def f2():
    ch = chain([('role', '系統<br>（偵測）', 120), ('act', '鏡頭太暗，或拼貼化<br>低於每秒 5 幀', 240), ('sys', '降級', 110),
                ('sys', '改播「事前拍好的靜態拼貼照」', 260), ('sys', '或播預錄片', 130)])
    ch += '<div class="ex" style="left:170px;top:216px">ex. 手機跑拼貼化變成幻燈片；5 幀是假設值</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = chip('此刻的阿姆斯特丹（即時）', 20, 16, 'org') + chip('卡頓：3 幀/秒', 440, 14, 'red')
    b += frame(FX, FY, 'a_both_arrive', ov, '大螢幕 · 即時（卡住）', '預設：即時拼貼化')
    ov2 = chip('靜態拼貼照（事前拍）', 20, 16, 'red') + chip('此刻的阿姆斯特丹 ✕　改為示意', 200, 290, 'red')
    b += frame(GX, FY, 'a_both_arrive', ov2, '大螢幕 · 降級後', '化身仍疊進同框；明寫不是即時', style='filter:sepia(.55) saturate(.7) contrast(.92);box-shadow:inset 0 0 0 10px #fff')
    b += bigarrow(660, 510, 280, '幀率過低')
    b += info([('', '預設狀態', '即時拼貼化。'), ('', '怎麼回去', '在地人再按「現在」重試；成功就切回即時。'),
               ('fail', '最壞情況', '連靜態也沒有：只顯示化身站在拼貼街景裡，不顯示「此刻」字樣。'),
               ('pend', '待定', '降級門檻；是否預先拍靜態照（要在地人事前準備）。')])
    page(12, TOTAL, 'F2 失敗路徑：鏡頭／拼貼化跑不動', '觸發：幀率過低或畫面太暗', b, '11-F2鏡頭')


def f3():
    ch = chain([('role', '訪客<br>（高雄組員）', 140), ('act', '走出鏡頭，<br>或燈光不夠', 170), ('sys', '關節信心過低 2 秒', 210),
                ('sys', '化身停住，<br>顯示「站進框裡」', 220), ('sys', '同時給按鈕備案', 190)])
    ch += '<div class="ex" style="left:180px;top:216px">ex. 訪客半個身體出框；備案按鈕：走／停／伸手</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = chip('08:22', 20, 14, 'time') + chip('小窗：骨架 13 點正常', 380, 14, 'grn')
    b += frame(FX, FY, 'a_walk', ov, '訪客端 · 正常', '預設：化身跟著走')
    ov2 = (chip('08:22', 20, 14, 'time') + chip('站進框裡', 230, 14, 'redf') + chip('走', 150, 280, 'yel') + chip('停', 210, 280, 'yel') + chip('伸手', 270, 280, 'yel') +
           chip('小窗：只有 6 點', 380, 60, 'red'))
    b += frame(GX, FY, 'a_walk', ov2, '訪客端 · 認不到', '化身停住，不亂動；備案按鈕亮起')
    b += bigarrow(660, 510, 280, '2 秒認不到')
    b += info([('', '預設狀態', '化身跟著骨架。'), ('', '怎麼回去', '回到框內 → 提示消失、按鈕收起，自動接回。'),
               ('fail', '最壞情況', '一直認不到：整段改按鈕操作，仍可完成這一格。'),
               ('pend', '待定', '只做走、停、拿、舉手；準確度沒實測，2 秒是假設。')])
    page(13, TOTAL, 'F3 失敗路徑：骨架認不到', '觸發：關節信心過低', b, '12-F3骨架')


def f4():
    ch = chain([('role', '系統<br>（時鐘）', 120), ('act', '08:30 到了，<br>格還沒補滿', 180), ('sys', '不判錯、不扣分', 160),
                ('sys', '格以「晚到的版本」收進海報', 280), ('sys', '下一段時間往後延', 190)])
    ch += '<div class="ex" style="left:170px;top:216px">ex. 08:41 才會合；海報這一格標「晚到」</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('08:30', 20, 14, 'time') + chip('時限到', 120, 14, 'task') + slot(150, 70, 150, 100, 'o', '', on=True) + poly(158, 72, 134, 100, -3, cap='07:50 組員拍的（示意）') +
          slot(306, 70, 150, 80, 'b', '待放行動'))
    b += frame(FX, FY, 'a_walk', ov, '大螢幕 · 時限到', '預設：格還沒滿')
    ov2 = (chip('08:41', 20, 14, 'time') + chip('會合了（晚到版本）', 130, 12, 'grn') + prog(150, 54, 1) + slot(150, 92, 150, 100, 'o', '', on=True) +
           poly(158, 94, 134, 100, -3, cap='07:50 組員拍的（示意）') + slot(306, 92, 150, 100, 'b', '', on=True) + mini(312, 96, 138, 92, '訪客') +
           chip('晚到', 400, 200, 'pend'))
    b += frame(GX, FY, 'a_meet', ov2, '大螢幕 · 晚到收格', '沒有「失敗」字樣，只是這一天的另一個樣子')
    b += bigarrow(660, 510, 280, '08:30 時限')
    b += info([('', '預設狀態', '時限內補滿＝準時版本。'), ('', '怎麼回去', '不需要回去；下一段直接開始。'),
               ('', '為什麼不用紅色', '這是玩法本身，不是系統出錯；所以用一般顏色。'),
               ('pend', '待定', '要不要有時限、時限多長；沒趕上會不會讓之後沒東西可玩（沒試玩）。')])
    page(14, TOTAL, 'F4 沒趕上時限：另一種版本的這一天', '觸發：時鐘過了任務時間', b, '13-F4晚到')


# ============ 待確認清單 ============
def pend_page():
    rows = [('1', '「抵達的一刻」當解鎖', '他看了示意圖，說鏡頭與拼貼落差不能太大，沒明確說採用', 'S6、S7（第 7、8 頁）'),
            ('2', '接法 A／B', '說兩者看不出差別，未選', 'S3、S4（第 4、5 頁）'),
            ('3', '計分方式', '只當作品／共同進度／原案積分軟版，決定卡未回覆；課程是否硬性要求未確認', 'S5、S6、總覽'),
            ('4', '時段任務：段數與每段任務', '認可「加，重整設計」，段數與內容未定', 'S2、S5、S6'),
            ('5', '卡牌／片段內容', '「之後再想」，組員實拍只是方向', 'S3'),
            ('6', '每格有重量的決定', '未解；A、B 互動都偏淡', 'S4'),
            ('9', '技術：鏡頭拼貼化、跨城傳影像', '手機效能與人臉辨識度未實測，已轉技術串', 'S7、F2'),
            ('8', '文化落差、手勢卡', '自審結果：落差沒被畫出來；手勢卡只用於放牌，偏弱', '全圖')]
    b = '<div style="position:absolute;left:40px;top:116px;width:1520px">'
    b += '<div style="display:flex;font-weight:bold;font-size:18px;background:#c9d0dd;padding:8px 12px;border-radius:6px"><div style="width:50px">#</div><div style="width:380px">項目</div><div style="width:720px">現況</div><div style="width:340px">出現在哪一頁</div></div>'
    for r in rows:
        b += (f'<div style="display:flex;font-size:18px;line-height:1.4;padding:10px 12px;border:2px dashed #888;border-radius:8px;margin-top:8px;background:#fffbe9">'
              f'<div style="width:50px"><b>{r[0]}</b></div><div style="width:380px"><b>{r[1]}</b></div><div style="width:720px">{r[2]}</div><div style="width:340px">{r[3]}</div></div>')
    b += '</div>'
    b += '<div style="position:absolute;left:40px;top:780px;font-size:17px;color:#555;line-height:1.6">以上都是「待使用者確認」，圖上用虛線標示，不要當成定案。已否決的玩法（Kahoot 式問答、事件卡、城市規則、符號落差吊橋等）不在圖裡。</div>'
    page(15, TOTAL, '待確認清單：哪些地方圖上畫了但還沒定', '對照：spec-v6 的「未解」與「待使用者確認」', b, '13-待確認清單')


# ============ 模擬圖（以圖為主） ============
def m_title(t):
    return ''
    return f'<div style="position:absolute;left:0;right:0;top:30px;text-align:center;font-size:34px;font-weight:bold">{t}</div>'


def mframe(x, y, w, h, img, ov='', num='', cap='', st=''):
    s = f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:5px solid #222;border-radius:12px;overflow:hidden;background:url({PAN}{img}.png) center/cover;{st}">{ov}</div>'
    s += f'<div style="position:absolute;left:{x}px;top:{y+h+10}px;width:{w}px;text-align:center;font-size:21px"><b>{num}</b> {cap}</div>'
    return s


def sim1():
    # 一格從開始到結束：3x2，每格約 500x282
    W, H = 490, 276
    xs = [40, 555, 1070]
    ys = [124, 458]
    b = m_title('')
    # 1 任務
    ov = chip('任務：08:30 前買到早餐並會合', 120, 12, 'task') + chip('08:15', 14, 12, 'time') + slot(130, 66, 110, 60, 'o', '待放片段') + slot(250, 66, 110, 60, 'b', '待放行動')
    b += mframe(xs[0], ys[0], W, H, 'a_idle', ov.replace('font-size', 'font-size'), '①', '給任務')
    # 2 在地人放片段
    ov = chip('08:19', 14, 12, 'time') + slot(130, 66, 110, 80, 'o', '', on=True) + poly(134, 68, 102, 76, -3, cap='07:50 組員拍的（示意）') + slot(250, 66, 110, 60, 'b', '待放行動') + chip('在地人放片段，不寫意思', 130, 160, 'org')
    b += mframe(xs[1], ys[0], W, H, 'a_place', ov, '②', '在地人用手勢放片段')
    # 3 訪客行動
    ov = chip('08:24', 14, 12, 'time') + slot(130, 66, 110, 80, 'o', '', on=True) + poly(134, 68, 102, 76, -3, cap='') + slot(250, 66, 110, 80, 'b', '', on=True) + mini(254, 70, 102, 66, '', 'a_walk') + chip('下一片段：咖啡攤前排隊', 270, 236, 'org')
    b += mframe(xs[2], ys[0], W, H, 'a_walk', ov, '③', '訪客照看到的走過去')
    # 4 會合
    ov = chip('08:29', 14, 12, 'time') + chip('會合了，早晨完成', 130, 12, 'grn') + chip('手上：咖啡', 300, 236, 'blu')
    b += mframe(xs[0], ys[1], W, H, 'a_meet', ov, '④', '會合 = 完成')
    # 5 收進海報
    post = ''
    for i, c in enumerate(['#f6e6b8', '#d9d9d9', '#d9d9d9', '#d9d9d9']):
        post += f'<div style="position:absolute;left:{70+i*92}px;top:60px;width:82px;height:120px;border:4px solid #222;background:{c};border-radius:6px"></div>'
    post += '<div style="position:absolute;left:70px;top:60px;width:82px;height:120px;border:4px solid #3d9a4f;background:url(%sa_meet.png) 60%% 60%%/260%% no-repeat;border-radius:6px"></div>' % PAN
    post += chip('✓', 130, 48, 'grn') + chip('中午 →', 250, 200, 'yel')
    b += mframe(xs[1], ys[1], W, H, 'empty', post, '⑤', '收進海報，進下一段', 'background-color:#f3ecdc')
    # 6 沒趕上
    ov = chip('08:41', 14, 12, 'time') + chip('晚到的版本', 150, 12, 'pend') + chip('沒有失敗，只是另一種樣子', 150, 236, 'pend')
    b += mframe(xs[2], ys[1], W, H, 'a_meet', ov, '⑥', '沒趕上也收進海報', 'filter:saturate(.85)')
    b += '<div style="position:absolute;left:40px;top:812px;font-size:17px;color:#555;width:1520px">沒有分數、沒有標準答案；片段與鏡頭畫面都是示意。待定：段數、每格有重量的決定、片段內容（見第 18 頁）。　橘＝阿姆斯特丹　藍＝高雄</div>'
    page(19, TOTAL, '模擬圖 ① 一個「早晨」怎麼被完成', '用途：給組員看一格怎麼玩（圖為主）', b, '18-模擬圖1一格全程')


def sim2():
    b = m_title('模擬圖 ② 一整天：四個時段一格接一格，結果帶進下一段（段數待定）')
    segs = [('早晨', '08:30 前買早餐並會合', 'none', '#fff0cc', 'a_meet'), ('中午', '12:15 前找到位子吃飯', 'brightness(1.05) saturate(1.1)', '', 'a_walk'),
            ('傍晚', '18:00 前到運河邊會合', 'sepia(.45) saturate(1.3) hue-rotate(-12deg)', '', 'a_meet'),
            ('半夜/清晨?', '第四段任務：待試', 'brightness(.55) saturate(.9) hue-rotate(190deg)', '', 'a_both_arrive')]
    for i, (nm, task, flt, _, img) in enumerate(segs):
        x = 40 + i * 385
        st = f'filter:{flt};' if flt != 'none' else ''
        ov = ''
        b += mframe(x, 120, 355, 200, img, '', '', '', st)
        b += f'<div class="chip task" style="left:{x+12}px;top:132px;font-size:15px">{nm}</div>'
        b += f'<div class="chip" style="left:{x+12}px;top:284px;font-size:14px;background:#fff">任務（示意）：{task}</div>'
        if i < 3:
            b += f'<div class="bar" style="left:{x+362}px;top:222px;width:18px;border-top-width:3px"></div>'
    # 帶進下一段
    carry = ['手上：咖啡', '手上：咖啡＋麵包', '帶著：傍晚的同伴']
    for i, c in enumerate(carry):
        b += f'<div class="chip blu" style="left:{58+i*385+200}px;top:340px;font-size:14px;background:#fff">↓ 帶進下一段：{c}</div>'
    # 海報
    b += '<div style="position:absolute;left:40px;top:400px;font-size:24px;font-weight:bold">一天結束，四格拼成海報</div>'
    for i, (nm, task, flt, _, img) in enumerate(segs):
        x = 40 + i * 195
        st = f'filter:{flt};' if flt != 'none' else ''
        b += (f'<div style="position:absolute;left:{x}px;top:450px;width:178px;height:230px;border:5px solid #3d9a4f;background:url({PAN}{img}.png) 62% 50%/330% no-repeat;border-radius:8px;{st}'
              f'transform:rotate({(-1)**i*1.5}deg);box-shadow:2px 4px 8px rgba(0,0,0,.35)"></div>')
        b += f'<div class="chip grn" style="left:{x+6}px;top:662px;font-size:14px">{nm} ✓</div>'
        b += f'<div style="position:absolute;left:{x+70}px;top:440px;width:70px;height:20px;background:#efc65a;opacity:.85"></div>'
    b += '<div class="bar" style="left:840px;top:565px;width:90px"></div><div class="chip yel" style="left:830px;top:520px;font-size:15px">第 4 段補滿</div>'
    b += f'<div style="position:absolute;left:960px;top:430px;width:600px;height:300px;border:5px dashed #666;border-radius:12px;background:#fffbe9"></div>'
    b += f'<div style="position:absolute;left:975px;top:445px;width:570px;height:270px;border-radius:8px;background:url({PAN}empty.png) center/cover;filter:brightness(.97)"></div>'
    b += ('<div style="position:absolute;left:1180px;top:540px;width:170px;height:90px;border:4px solid #222;background:rgba(255,255,255,.8);border-radius:10px;text-align:center;font-size:22px;line-height:1.4;padding-top:10px">抵達的一刻<br><span style="font-size:15px;color:#555">見模擬圖 ③</span></div>')
    b += '<div class="chip lock" style="left:1210px;top:650px;font-size:14px">解鎖前是灰的</div>'
    b += '<div style="position:absolute;left:960px;top:740px;width:600px;text-align:center;font-size:17px;color:#555">各時段畫面為同一景調色示意；任務與「帶進下一段」是假設例子，待定</div>'
    b += '<div class="chip pend" style="left:40px;top:760px;font-size:15px;border-radius:10px">待定：第四段是半夜或清晨 / 每段任務 / 上一段結果怎麼影響下一段</div>'
    page(20, TOTAL, '模擬圖 ② 一整天：四段接起來，拼成海報', '用途：看整天節奏與海報（圖為主）', b, '19-模擬圖2一整天')


def sim3():
    b = m_title('模擬圖 ③ 抵達的一刻：鏡頭先變拼貼，再讓化身走進去（模擬示意，非真實照片）')
    W, H = 355, 200
    xs = [40, 425, 810, 1195]
    # ① 海報
    post = ''
    cols = ['#f6e6b8', '#bcd7e8', '#f0b27a', '#4a5a85']
    for i in range(4):
        post += f'<div style="position:absolute;left:{26+i*80}px;top:50px;width:72px;height:96px;border:3px solid #3d9a4f;background:{cols[i]};border-radius:6px"></div>'
    post += chip('一整天拼好了', 100, 14, 'grn')
    b += mframe(xs[0], 130, W, H, 'empty', post, '①', '四格完成，海報拼好')
    # ② 撕開
    ov = ('<div style="position:absolute;left:100px;top:28px;width:160px;height:120px;border:3px solid #222;background:rgba(255,255,255,.3)"></div>'
          '<div style="position:absolute;left:10px;top:24px;width:85px;height:140px;border:4px solid #222;border-radius:6px;background:#f6e6b8;transform:rotate(-12deg)"></div>'
          '<div style="position:absolute;left:260px;top:24px;width:85px;height:140px;border:4px solid #222;border-radius:6px;background:#4a5a85;transform:rotate(12deg)"></div>')
    b += mframe(xs[1], 130, W, H, 'empty', ov, '②', '解鎖：紙片撕開')
    # ③ 並排對比
    ov = (f'<div style="position:absolute;left:0;top:0;width:50%;height:100%;background:url({PAN}cam_raw.png) center/cover"></div>'
          f'<div style="position:absolute;left:50%;top:0;width:50%;height:100%;background:url({PAN}a_local_solo.png) center/cover"></div>'
          '<div style="position:absolute;left:50%;top:0;width:3px;height:100%;background:#fff"></div>' +
          chip('直接播', 20, 150, 'red') + chip('先拼貼化', 220, 150, 'grn'))
    b += mframe(xs[2], 130, W, H, 'empty', ov, '③', '鏡頭先做成拼貼風')
    # ④ 同框
    b += mframe(xs[3], 130, W, H, 'a_both_arrive', chip('此刻的阿姆斯特丹', 10, 10, 'org'), '④', '化身走進去，兩人同框')
    # 下排：大圖
    b += f'<div style="position:absolute;left:40px;top:410px;width:640px;height:360px;border:5px solid #222;border-radius:12px;background:url({PAN}cam_raw.png) center/cover"></div>'
    b += chip('在地人手機的原始鏡頭', 60, 426, 'red')
    b += f'<div class="bar" style="left:700px;top:590px;width:80px"></div><div style="position:absolute;left:690px;top:535px;width:100px;text-align:center"><span class="act" style="font-size:15px;padding:4px 8px;display:inline-block">拼貼化</span></div>'
    b += f'<div style="position:absolute;left:800px;top:410px;width:760px;height:427px;margin-top:-30px;border:5px solid #222;border-radius:12px;background:url({PAN}a_both_arrive.png) center/cover"></div>'
    b += chip('此刻的阿姆斯特丹　08:47', 820, 400, 'org') + chip('高雄訪客的化身', 1100, 760, 'blu') + chip('阿姆斯特丹在地人（即時）', 1290, 760, 'org')
    b += '<div style="position:absolute;left:40px;top:790px;width:640px;font-size:16px;color:#555;line-height:1.5">左邊只有在地人自己看得到；大螢幕只播右邊。左圖是示意的「原始鏡頭」，右圖是示意的拼貼結果，兩者都不是實際處理出來的。</div>'
    b += '<div class="chip pend" style="left:700px;top:660px;font-size:14px;border-radius:10px;line-height:1.4">先做出來試效果<br>手機跑得動？<br>人臉還認得出？<br>怎麼傳影像？</div>'
    page(21, TOTAL, '模擬圖 ③ 抵達的一刻：鏡頭先變拼貼，再讓化身走進去', '用途：展示最後一刻的畫面轉換（圖為主）', b, '20-模擬圖3抵達的一刻')



def card(x, y, label, side, down=False, rot=0, w=58, h=78):
    col = '#e8832a' if side == 'o' else '#2f6fb5'
    if down:
        return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px solid {col};border-radius:6px;'
                f'background:repeating-linear-gradient(45deg,#fff,#fff 5px,{col}33 5px,{col}33 10px);transform:rotate({rot}deg);box-shadow:1px 2px 4px rgba(0,0,0,.3)"></div>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px solid {col};border-radius:6px;background:#fff;'
            f'transform:rotate({rot}deg);box-shadow:1px 2px 4px rgba(0,0,0,.3);font-size:13px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.2;padding:2px">{label}</div>')


HAND_O = lambda: ''.join(card(20 + i * 52, 262, '', 'o', down=True, rot=(-6 + 6 * i)) for i in range(3))
HAND_B = lambda: ''.join(card(440 + i * 52, 262, '', 'b', down=True, rot=(-6 + 6 * i)) for i in range(3))


def p0():
    b = ''
    steps = [('S2', '空半格：發牌', 'T2', 40), ('S3', '一邊牌背：放一張', 'T3', 250), ('S4', '兩張翻開·亮框', 'T4', 460),
             ('S5', '同框演 10 秒', 'T5a', 670), ('S5b', '定格·貼海報·帶著', 'T5b', 880)]
    b += '<div style="position:absolute;left:40px;top:112px;font-size:15px;color:#555">S1 開局（只一次）→</div>'
    for code, nm, im, x in steps:
        b += thumb(x, 150, im)
        b += f'<div style="position:absolute;left:{x}px;top:262px;width:190px;text-align:center;font-size:17px"><b>{code}</b> {nm}</div>'
        if x < 880:
            b += f'<div class="bar" style="left:{x+194}px;top:203px;width:12px;border-top-width:3px"></div>'
    b += '<div style="position:absolute;left:236px;top:134px;width:866px;height:170px;border:3px dashed #888;border-radius:12px"></div>'
    b += '<div style="position:absolute;left:244px;top:112px;background:#fff;padding:0 6px;font-size:15px;color:#555">一段（共四段：早晨→中午→傍晚→半夜／清晨，第四段待試）重複 S2–S5b</div>'
    b += '<div style="position:absolute;left:1000px;top:308px;font-size:14px;color:#555">↺ 下一段回到 S2</div>'
    steps2 = [('S6', '四格海報·解鎖', 'T6', 1130), ('S7', '同框', 'T7', 1340)]
    for code, nm, im, x in steps2:
        b += thumb(x, 150, im)
        b += f'<div style="position:absolute;left:{x}px;top:262px;width:200px;text-align:center;font-size:17px"><b>{code}</b> {nm}</div>'
    b += '<div class="bar" style="left:1098px;top:203px;width:30px;border-top-width:3px"></div>'
    b += '<div class="bar" style="left:1322px;top:203px;width:16px;border-top-width:3px"></div>'
    b += '<div style="position:absolute;left:1340px;top:292px;width:190px;font-size:15px;color:#444;text-align:center">S8 換邊 → 做另一城的一天<br>→ 兩張城市一天海報</div>'
    b += '<div class="chip pend" style="left:1130px;top:322px;font-size:13px">先做出來試效果，可行性未知</div>'
    b += '<div class="chip pend" style="left:460px;top:332px;font-size:13px">每格「為什麼這樣放」未有內容</div>'
    b += '<div class="chip pend" style="left:720px;top:332px;font-size:13px">牌的內容與誰寫：待填</div>'
    b += '<div style="position:absolute;left:40px;top:376px;font-size:20px;font-weight:bold;color:#b02a2a">失敗路徑（紅）：任何一步都可能掉進這六條</div>'
    fails = [('F1', '對岸斷線', '改播預錄：在地人的牌、抵達鏡頭', '全程'),
             ('F2', '鏡頭拼貼化失敗', '改靜態拼貼照或預錄片', 'S7'),
             ('F3', '骨架認不到', '化身停住＋提示；改按鈕操作', 'S4'),
             ('F4', '沒趕上時限', '收進海報「晚到的版本」', 'S4→S5'),
             ('F5', '在線但沒動作', '20 秒沒放牌：主持代放一張（預錄）', 'S3'),
             ('F6', '骨架判斷不到', '定格時判斷不到：退回只看有沒有會合', 'S5b')]
    for i, (c, t, d, w) in enumerate(fails):
        x = 40 + i * 255
        b += (f'<div style="position:absolute;left:{x}px;top:416px;width:240px;height:128px;border:3px solid #d94b4b;background:#fff3f3;border-radius:10px;padding:10px 14px;font-size:18px;line-height:1.45">'
              f'<b style="color:#b02a2a">{c} {t}</b>　<span style="font-size:14px;color:#777">發生在 {w}</span><br>{d}</div>')
    b += '<div style="position:absolute;left:40px;top:546px;font-size:20px;font-weight:bold">已定的玩法規則（使用者 12/21 確認）</div>'
    rules = ['翻牌後：兩人同框演 10 秒，定格貼進海報；帶著物件進下一段（使用者 12/21 確認）', '每格：兩人手上拿不同的牌，看不到對方的，兩邊都放才成格（接法 B）', '牌互相給：每人手上是自己城市可以給對方的牌，放進對方的格',
             '沒有分數、不評比、不判對錯；以「完成＋解鎖」收尾', '一天四段：早晨、中午、傍晚、第四段試「半夜／清晨」',
             '抵達的一刻：鏡頭先拼貼化，先做出來試效果，保留預錄備案']
    for i, t in enumerate(rules):
        b += f'<div class="chip" style="left:{40+(i%2)*760}px;top:{588+(i//2)*44}px;font-size:17px;border-radius:10px;border-color:#3d9a4f">{t}</div>'
    b += ('<div style="position:absolute;left:40px;top:732px;font-size:16px;color:#555;line-height:1.7">虛線框＝還沒定（第 18 頁有清單）。怎麼讀：S1–S8 各一頁劇本（誰→動作→系統→畫面前後，下方補手機與主持控台畫面），F1–F6 是失敗路徑頁，第 17 頁是主持控台，第 19–21 頁是模擬圖。<br>圖中畫面是示意，片段與鏡頭都不是真實素材；牌面文字是假設例子。</div>')
    b += '<div style="position:absolute;left:40px;top:806px;font-size:16px;color:#222;line-height:1.6"><b>角色：</b>訪客（藍）、在地人（橘）、主持（現場組員：按「開始／下一段／換邊」，必要時代放、切預錄）。<b>格子左＝在地人（這座城市），右＝訪客。</b>時鐘只顯示時刻、不倒數。</div>'
    page(1, TOTAL, '總覽：雙城一天（頁面地圖）', '給誰看：全組｜用途：先看全貌，再翻各劇本頁', b, '00-總覽')


def p2():
    ch = chain([('role', '系統<br>（每段開始自動）', 190), ('act', '進入第 1 段<br>「早晨」', 170),
                ('sys', '顯示任務卡<br>＋時鐘 08:15', 180), ('sys', '兩人各發 3 張<br>（自己城市的牌）', 200),
                ('pend', '帶入上一段結果<br>（第 1 段沒有）', 190)])
    ch += '<div class="ex" style="left:250px;top:216px">ex. 任務：08:30 前買到早餐並會合；牌類型暫定：地點、物件、行動、人</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = chip('08:15', 20, 14, 'time') + prog(150, 20, -1)
    b += frame(FX, FY, 'a_idle', ov, '大螢幕 · 開段前', '預設：進度條是空的，沒有牌')
    ov2 = (chip('任務：08:30 前買到早餐並會合', 130, 12, 'task') + chip('08:15', 20, 14, 'time') + prog(130, 54, 0) +
           slot(150, 96, 150, 80, 'o', '待放（在地人的牌）') + slot(306, 96, 150, 80, 'b', '待放（訪客的牌）') +
           HAND_O() + HAND_B() + chip('牌面朝下：只有自己看得到', 180, 290, 'pend'))
    b += frame(GX, FY, 'a_idle', ov2, '大螢幕 · 任務與手牌出現', '格是空的；兩邊各 3 張牌，看不到對方的')
    b += bigarrow(660, 510, 280, '自動，約 1 秒')
    b += info([('', '預設狀態', '格空著；每人只看得到自己的 3 張牌。'),
               ('', '怎麼回去', '不用回去；任務卡一直在上方，可再看一次。時鐘只顯示時刻、不倒數。'),
               ('fail', '失敗路徑 → F1', '斷線時對岸的牌由預錄版接手，牌數與任務卡不變。'),
               ('pend', '待定', '牌的內容與誰寫（題庫骨架已有、內容待填）；每段張數 3 是假設；每段任務與時長。')])
    page(3, TOTAL, 'S2 發牌與任務：一段開始', '觸發：系統進入新的一段', b, '02-S2給任務')


def p3():
    ch = chain([('role', '任一位<br>（例：在地人）', 190), ('act', '按「放進我的半格」<br>（或手勢：抓牌前推）', 240),
                ('sys', '辨識按鈕或手勢', 190), ('sys', '牌背朝上放進自己那半格，<br>對方只看到「已放」', 260), ('sys', '格還不亮，<br>顯示「還缺對方的牌」', 220)])
    ch += '<div class="ex" style="left:190px;top:216px">ex. 在地人放一張牌（牌背朝上，兩張都放才翻開）；訪客手牌還在手上</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('任務：08:30 前買到早餐並會合', 130, 12, 'task') + chip('08:19', 20, 14, 'time') +
          slot(150, 70, 150, 80, 'o', '待放') + slot(306, 70, 150, 80, 'b', '待放') + HAND_O() + HAND_B() +
          chip('誰先放都可以', 210, 130, 'pend'))
    b += frame(FX, FY, 'a_idle', ov, '大螢幕 · 放之前', '預設：兩邊各 3 張，格全空')
    ov2 = (chip('任務：08:30 前買到早餐並會合', 130, 12, 'task') + chip('08:19', 20, 14, 'time') +
           slot(150, 70, 150, 100, 'o', '', on=True) + card(184, 80, '', 'o', down=True, w=82, h=82) + chip('阿姆斯特丹組員已放', 150, 206, 'org') +
           slot(306, 70, 150, 100, 'b', '還缺高雄的牌') + chip('一個人放不成格', 306, 176, 'red') +
           ''.join(card(20 + i * 52, 262, '', 'o', down=True, rot=(-6 + 6 * i)) for i in range(2)) + HAND_B())
    b += frame(GX, FY, 'a_place', ov2, '大螢幕 · 放之後（訪客端看到同畫面）', '左半有牌、右半空著；格不亮')
    b += bigarrow(660, 510, 280, '按「放進我的半格」')
    b += info([('', '預設狀態', '手牌滿、格全空；順序沒有規定（接法 B）。'),
               ('', '怎麼回去', '放下前可收回；放下後是否能撤回待定（沒試玩）。'),
               ('fail', '失敗路徑 → F1 / 手勢認不到', '手勢是選配、按鈕是主路徑：手勢沒辨識到或不方便，就按「放進我的半格」。'),
               ('pend', '待定', '牌的實際內容；「為什麼這樣放」目前沒有內容，是每格最大的洞。')])
    page(4, TOTAL, 'S3 放一張牌（只有一邊）', '觸發：其中一人做「抓取→前推」手勢', b, '03-S3放一張牌')


def p4():
    ch = chain([('role', '另一位<br>（例：訪客）', 140), ('act', '按「放進我的半格」<br>（或手勢）放下第二張', 250),
                ('sys', '兩張牌並排翻開，<br>亮框', 190), ('sys', '準備同框演 10 秒<br>（下一頁）', 190), ('sys', '牌變背景與道具，<br>顯示任務與會合點', 220)])
    ch += '<div class="ex" style="left:190px;top:216px">ex. 訪客放高雄的「機車」，往咖啡亭走；骨架 13 個關節、每秒約 15 幀</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('08:19', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + card(184, 80, '', 'o', down=True, w=82, h=82) + chip('阿姆斯特丹組員已放', 150, 206, 'org') +
          slot(306, 70, 150, 100, 'b', '還缺高雄的牌') + chip('化身在起點，不動', 20, 290, 'blu'))
    b += frame(FX, FY, 'a_place', ov, '大螢幕 · 第二張放下前', '預設：格不亮')
    ov2 = (chip('08:24', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + poly(158, 72, 134, 100, -3, cap='07:50 組員拍的（示意）') +
           slot(306, 70, 150, 100, 'b', '', on=True, inner='<div style="font-size:15px;font-weight:bold">機車<br><span style="font-size:11px">高雄・訪客的牌</span></div>') +
           '<div style="position:absolute;left:142px;top:62px;width:324px;height:116px;border:5px solid #3d9a4f;border-radius:10px"></div>' +
           chip('牌＝這段的道具；任務＝要演的事', 160, 12, 'grn') + chip('用掉的牌下一段不再出現', 330, 290, 'pend'))
    b += frame(GX, FY, 'a_walk', ov2, '大螢幕 · 兩張都放後', '兩半翻開、格亮、化身走到路中')
    b += bigarrow(660, 510, 280, '放下第二張')
    b += info([('', '預設狀態', '格不亮；化身站在起點，訪客退出鏡頭時停住。'),
               ('', '怎麼回去', '格亮後不撤回；想換，等下一段。'),
               ('fail', '失敗路徑 → F3 / F4', '骨架認不到 → F3；08:30 到了格還沒亮 → F4。'),
               ('pend', '待定', '可辨識動作只先假設走、停、拿、舉手，準確度沒實測。')])
    page(5, TOTAL, 'S4 另一邊也放：格亮起', '觸發：第二位放下牌', b, '04-S4格亮起')


def p5():
    ch = chain([('role', '系統<br>（格亮後）', 130), ('act', '訪客按住「往前走」<br>（或開鏡頭原地踏步）', 240),
                ('sys', '偵測 08:30 前會合', 190), ('sys', '會合完成：畫面停住，<br>格收進海報', 210), ('sys', '主持按「下一段」<br>才進下一段', 190), ('pend', '翻牌後要做什麼：待定<br>（使用者還沒選方案）', 250)])
    ch += '<div class="ex" style="left:210px;top:216px">ex. 08:29 會合；畫面停住；主持按「下一段」，手上的咖啡帶進中午</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('08:27', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + poly(158, 72, 134, 100, -3, cap='07:50 組員拍的（示意）') +
          slot(306, 70, 150, 100, 'b', '', on=True, inner='<b style="font-size:14px">機車</b>') + chip('還沒會合', 420, 290, 'pend'))
    b += frame(FX, FY, 'a_walk', ov, '大螢幕 · 會合前', '格亮著，兩人還沒碰面')
    ov2 = (chip('08:29', 20, 14, 'time') + chip('會合了，早晨完成', 140, 12, 'grn') + prog(130, 54, 1) +
           chip('翻牌後要做什麼：待定', 110, 100, 'pend') + chip('等主持按「下一段」', 400, 100, 'yel') + chip('手上：咖啡 → 帶進中午', 330, 290, 'blu') + chip('用掉：運河腳踏車、機車', 20, 290, 'org'))
    b += frame(GX, FY, 'a_meet', ov2, '大螢幕 · 會合後', '進度條前進；沒有分數、沒有評語')
    b += bigarrow(660, 510, 280, '08:29 會合')
    b += info([('', '預設狀態', '中午以後的段落鎖著（灰）。'),
               ('', '怎麼回去', '主持按「下一段」才回到 S2（不自動跳，翻牌時不停、會合後才停）；已收進海報的格不再改。'),
               ('fail', '失敗路徑 → F4', '08:30 過了還沒會合：不是失敗，收成「晚到的版本」繼續。'),
               ('pend', '待定', '「上一段結果」具體改變哪些牌：骨架只有欄位，沒有規則，沒試玩。')])
    page(6, TOTAL, 'S5 完成一段：進下一段', '觸發：兩人會合', b, '05-S5同框演10秒')


def p6():
    ch = chain([('role', '系統<br>（第四段完成）', 190), ('act', '第 4 段完成', 150),
                ('sys', '四格拼成一張海報', 190), ('sys', '解鎖「抵達的一刻」<br>（按鈕由灰變黃）', 220), ('sys', '拼貼紙片等待撕開', 200)])
    ch += '<div class="ex" style="left:200px;top:216px">ex. 早晨／中午／傍晚／第四段（半夜或清晨，待試）四格都打勾</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    tiles = ''
    cols = ['#f6e6b8', '#bcd7e8', '#f0b27a', '#4a5a85']
    nm = ['早晨', '中午', '傍晚', '半夜/清晨']
    for i in range(4):
        tiles += (f'<div style="position:absolute;left:{40+i*128}px;top:90px;width:116px;height:150px;border:4px solid #3d9a4f;border-radius:8px;background:{cols[i]}">'
                  f'<div style="position:absolute;bottom:6px;width:100%;text-align:center;font-size:14px;color:{"#fff" if i==3 else "#222"}">{nm[i]}</div>'
                  f'<div style="position:absolute;right:-8px;top:-10px;width:22px;height:22px;border-radius:50%;background:#3d9a4f;color:#fff;text-align:center;font-size:14px;line-height:22px">✓</div></div>')
    ov = chip('一整天拼好了', 200, 30, 'grn') + tiles + chip('抵達的一刻', 220, 270, 'lock') + chip('鎖定中', 380, 270, 'lock')
    b += frame(FX, FY, 'empty', ov, '大螢幕 · 解鎖前', '預設：「抵達的一刻」是灰色，點不了')
    ov2 = (chip('解鎖：撕開看看', 200, 20, 'task') +
           '<div style="position:absolute;left:150px;top:70px;width:300px;height:190px;border:3px solid #222;background:rgba(255,255,255,.35)"></div>' +
           '<div style="position:absolute;left:30px;top:60px;width:130px;height:200px;border:4px solid #222;border-radius:8px;background:#f6e6b8;transform:rotate(-12deg);box-shadow:2px 3px 6px rgba(0,0,0,.4)"></div>' +
           '<div style="position:absolute;left:440px;top:60px;width:130px;height:200px;border:4px solid #222;border-radius:8px;background:#4a5a85;transform:rotate(12deg);box-shadow:2px 3px 6px rgba(0,0,0,.4)"></div>' +
           chip('進入抵達的一刻', 220, 280, 'yel'))
    b += frame(GX, FY, 'empty', ov2, '大螢幕 · 解鎖後', '紙片向兩側撕開，按鈕變黃可按')
    b += bigarrow(660, 510, 280, '第 4 段完成')
    b += info([('', '預設狀態', '解鎖前按鈕灰、點了沒反應。'),
               ('', '怎麼回去', '看完可按「回海報」；海報不會被改。'),
               ('fail', '失敗路徑 → F1 / F2', '對岸沒人或鏡頭不行：這一頁照樣解鎖，下一頁播預錄／靜態。'),
               ('pend', '待定', '第四段是半夜還是清晨（要試）；這一刻先做出來看效果，可行性未知。')])
    page(8, TOTAL, 'S6 一天完成：解鎖「抵達的一刻」', '觸發：第四段完成', b, '07-S6解鎖')


def pend_page():
    rows = [('1', '每格「為什麼這樣放」', '接法 B 已選（各放一張、缺一不可、搭哪兩張沒有答案），但放牌的理由還沒有內容；這是目前最大的洞', 'S3、S4（第 4、5 頁）'),
            ('2', '牌的內容與誰寫', '題庫只有骨架：每城每段先寫 3 張；內容必須是組員真實經驗或可查證，不由 AI 編造', 'S2、S3（第 3、4 頁）'),
            ('3', '第四段：半夜還是清晨', '一天四段，第四段要試；任務與素材未定', 'S2、S6（第 3、8 頁）'),
            ('4', '抵達的一刻能不能成', '已決定先做出來試效果；可行性與效果未知，保留預錄備案', 'S7、F2（第 9、12 頁）'),
            ('5', '訪客是否用身體演每張牌', '原規格寫化身行動，接法 B 後只確定「各放一張」', 'S4（第 5 頁）'),
            ('6', '「帶著」怎麼判斷、標籤分幾種', '手停在哪個物件旁只是假設；標籤是否 3 種（食物飲料／交通工具／隨身小物）未定', 'S5b（第 7 頁）'),
            ('7', '下一段第 2 層：多出牌或替換牌', '帶著物件後下一段牌堆「多一張」是假設；內容、是否替換未定，不預寫', 'S5b（第 7 頁）'),
            ('8', '同框演 10 秒的長度與同步', '10 秒夠不夠、兩路骨架同步差 2 秒內、距離條算法都是假設，沒實測', 'S5（第 6 頁）'),
            ('9', '技術：鏡頭拼貼化、跨城傳影像', '手機效能與人臉辨識度未實測，已轉技術串', 'S7、F2'),
            ('10', '文化落差、手勢卡', '自審：落差目前沒被畫出來；手勢卡只用於放牌，偏弱', '全圖')]
    b = '<div style="position:absolute;left:40px;top:116px;width:1520px">'
    b += '<div style="display:flex;font-weight:bold;font-size:18px;background:#c9d0dd;padding:8px 12px;border-radius:6px"><div style="width:50px">#</div><div style="width:380px">項目</div><div style="width:760px">現況</div><div style="width:300px">出現在哪一頁</div></div>'
    for r in rows:
        b += (f'<div style="display:flex;font-size:18px;line-height:1.4;padding:10px 12px;border:2px dashed #888;border-radius:8px;margin-top:8px;background:#fffbe9">'
              f'<div style="flex:none;width:50px"><b>{r[0]}</b></div><div style="flex:none;width:380px"><b>{r[1]}</b></div><div style="flex:none;width:740px">{r[2]}</div><div style="flex:none;width:300px">{r[3]}</div></div>')
    b += '</div>'
    b += '<div style="position:absolute;left:40px;top:790px;font-size:17px;color:#555;line-height:1.6">這些是還沒定的地方，圖上用虛線標示，不要當成定案。已否決的玩法（Kahoot 式問答、事件卡、城市規則、符號落差吊橋等）不在圖裡。</div>'
    page(18, TOTAL, '還沒定的地方清單', '對照：spec-v6 的「未解」與 12/21 確認事項', b, '17-待確認清單')


def sim1():
    W, H = 490, 276
    xs = [40, 555, 1070]
    ys = [124, 458]
    b = m_title('')
    ov = (chip('任務：08:30 前買到早餐並會合', 120, 12, 'task') + chip('08:15', 14, 12, 'time') + slot(130, 66, 110, 60, 'o', '待放') + slot(250, 66, 110, 60, 'b', '待放') +
          ''.join(card(20 + i * 50, 190, '', 'o', down=True, rot=(-6 + 6 * i), w=50, h=68) for i in range(3)) + ''.join(card(380 + i * 50, 190, '', 'b', down=True, rot=(-6 + 6 * i), w=50, h=68) for i in range(3)))
    b += mframe(xs[0], ys[0], W, H, 'a_idle', ov, '①', '各發 3 張牌，看不到對方的')
    ov = (chip('08:19', 14, 12, 'time') + slot(130, 66, 110, 80, 'o', '', on=True) + card(158, 74, '', 'o', down=True, w=60, h=66) +
          slot(250, 66, 110, 80, 'b', '還缺高雄的牌') + chip('在地人先放一張（牌背朝上）', 130, 160, 'org'))
    b += mframe(xs[1], ys[0], W, H, 'a_place', ov, '②', '一個人放不成格')
    ov = (chip('08:24', 14, 12, 'time') + slot(130, 66, 110, 80, 'o', '', on=True) + poly(134, 68, 102, 76, -3, cap='') +
          slot(250, 66, 110, 80, 'b', '', on=True, inner='<b>機車</b>') + chip('格亮了', 160, 12, 'grn') + chip('化身往咖啡亭走', 280, 236, 'blu'))
    b += mframe(xs[2], ys[0], W, H, 'a_walk', ov, '③', '兩張都放，格亮起')
    ov = chip('08:29', 14, 12, 'time') + chip('會合了，早晨完成', 130, 12, 'grn') + chip('手上：咖啡', 300, 236, 'blu')
    b += mframe(xs[0], ys[1], W, H, 'a_meet', ov, '④', '會合 = 完成')
    post = ''
    for i, c in enumerate(['#f6e6b8', '#d9d9d9', '#d9d9d9', '#d9d9d9']):
        post += f'<div style="position:absolute;left:{70+i*92}px;top:60px;width:82px;height:120px;border:4px solid #222;background:{c};border-radius:6px"></div>'
    post += '<div style="position:absolute;left:70px;top:60px;width:82px;height:120px;border:4px solid #3d9a4f;background:url(%sa_meet.png) 60%% 60%%/260%% no-repeat;border-radius:6px"></div>' % PAN
    post += chip('✓', 130, 48, 'grn') + chip('中午 →', 250, 200, 'yel')
    b += mframe(xs[1], ys[1], W, H, 'empty', post, '⑤', '收進海報，用掉的牌不再出現', 'background-color:#f3ecdc')
    ov = chip('08:41', 14, 12, 'time') + chip('晚到的版本', 150, 12, 'pend') + chip('沒有失敗，只是另一種樣子', 150, 236, 'pend')
    b += mframe(xs[2], ys[1], W, H, 'a_meet', ov, '⑥', '沒趕上也收進海報', 'filter:saturate(.85)')
    b += '<div style="position:absolute;left:40px;top:812px;font-size:17px;color:#555;width:1520px">沒有分數、沒有標準答案；片段、牌面與鏡頭都是示意。待定：牌的內容、每格「為什麼這樣放」（見第 18 頁）。　橘＝阿姆斯特丹　藍＝高雄</div>'
    page(19, TOTAL, '模擬圖 ① 一個「早晨」怎麼被完成', '用途：給組員看一格怎麼玩（圖為主）', b, '18-模擬圖1一格全程')


# ===================== v9 新增 =====================
CR = 'file:///mnt/project-files/flowcharts-v9-1/source/crops/'
PH_W, PH_H = 183, 320          # 手機縮圖（391x683 → 約 0.47）
HS = 0.62                      # 主持控台縮圖比例（389x380）
HW, HH = int(389 * HS), int(380 * HS)


def cb(x, y, w=82, h=82, side='o'):
    return card(x, y, '', side, down=True, w=w, h=h)


def thumb(x, y, key):
    ov, bg = '', 'a_idle'
    big = lambda t, c='#222': f'<div style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:44px;font-weight:bold;color:{c};text-shadow:0 0 8px #fff,0 0 8px #fff">{t}</div>'
    if key == 'T2':
        ov = chip('08:15', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '待放') + slot(306, 70, 150, 100, 'b', '待放') + big('空半格')
    elif key == 'T3':
        bg = 'a_place'
        ov = chip('08:19', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + cb(184, 80) + slot(306, 70, 150, 100, 'b', '還沒放') + big('一邊牌背')
    elif key == 'T4':
        bg = 'a_walk'
        ov = (chip('08:24', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True, inner='<b style="font-size:20px">咖啡</b>') +
              slot(306, 70, 150, 100, 'b', '', on=True, inner='<b style="font-size:20px">機車</b>') +
              '<div style="position:absolute;left:142px;top:62px;width:324px;height:116px;border:6px solid #3d9a4f;border-radius:10px"></div>' + big('兩張翻開·亮框'))
    elif key == 'T5a':
        bg = 'a_walk'
        ov = (chip('08:27', 20, 14, 'time') + '<div style="position:absolute;left:120px;top:90px;width:360px;height:22px;border:3px solid #222;border-radius:12px;background:#fff"></div>'
              '<div style="position:absolute;left:123px;top:93px;width:240px;height:16px;border-radius:9px;background:#f6d34a"></div>' + big('走去會合'))
    elif key == 'T5b':
        bg = 'a_meet'
        ov = (chip('08:29', 20, 14, 'time') + chip('會合了，早晨完成', 150, 12, 'grn') +
              slot(150, 70, 150, 100, 'o', '', on=True, inner='<b style="font-size:20px">咖啡</b>') + slot(306, 70, 150, 100, 'b', '', on=True, inner='<b style="font-size:20px">機車</b>') + big('會合完成·並排'))
    elif key == 'T6':
        bg = 'empty'
        cols = ['#f6e6b8', '#bcd7e8', '#f0b27a', '#4a5a85']
        ov = ''.join(f'<div style="position:absolute;left:{50+i*128}px;top:70px;width:116px;height:150px;border:5px solid #3d9a4f;border-radius:8px;background:{cols[i]}"></div>' for i in range(4)) + big('四格海報')
    elif key == 'T7':
        bg = 'a_both_arrive'
        ov = chip('此刻的阿姆斯特丹', 20, 16, 'org') + big('同框')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:190px;height:106px;border:3px solid #222;border-radius:8px;overflow:hidden;background:#fff">'
            f'<div style="position:absolute;left:0;top:0;width:600px;height:338px;transform:scale(.3167);transform-origin:0 0;background:url({PAN}{bg}.png) center/cover">{ov}</div></div>')


BANDS = {}


def band_html(sp):
    b = '<div style="position:absolute;left:40px;top:738px;font-size:18px;font-weight:bold;color:#555">↓ 手機與主持控台畫面（前 → 後）　左＝在地人、右＝訪客；一頁只畫這一格的前後</div>'
    gx = {'a': 40, 'b': 470, 'h': 900}
    lab = {'a': ('訪客手機（藍）', 'blu'), 'b': ('在地人手機（橘）', 'org'), 'h': ('主持控台', '')}
    for k in ['a', 'b', 'h']:
        items = sp.get(k)
        if not items:
            continue
        b += f'<div class="chip {lab[k][1]}" style="left:{gx[k]}px;top:768px;font-size:16px">{lab[k][0]}</div>'
        x = gx[k]
        for i, (img, cap) in enumerate(items):
            if k == 'h':
                w, h = HW, HH
                st = f'background:#fff url({CR}{img}.png) 0 0/{w}px {h}px no-repeat'
            else:
                w, h = PH_W, PH_H
                st = f'background:#fff url({CR}{img}.png) center/{w}px {h}px no-repeat'
            if i:
                b += f'<div class="bar" style="left:{x}px;top:{806+h//2}px;width:24px;border-top-width:3px"></div>'
                x += 30
            b += f'<div style="position:absolute;left:{x}px;top:806px;width:{w}px;height:{h}px;{st};border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.35)"></div>'
            b += f'<div style="position:absolute;left:{x}px;top:{806+h+6}px;width:{w}px;font-size:14px;line-height:1.35;text-align:center;color:#333">{cap}</div>'
            x += w
    return b


BANDS['01-S1開局'] = dict(a=[('A0', '前→後都在這個畫面：按「準備好」後按鈕變灰，等主持開始')], b=[('B0', '同一套版面，身分標籤改橘')], h=[('D0', '兩位都準備好 → 主持按「開始」')])
BANDS['02-S2給任務'] = dict(a=[('A0', '前：選型'), ('A1', '後：任務卡＋空半格＋手牌')], b=[('B0', '前：選型'), ('B1', '後：任務＋手牌')], h=[('D0', '前：等開始'), ('D1', '後：看誰放了誰還沒')])
BANDS['03-S3放一張牌'] = dict(a=[('A2', '前：拿起一張牌'), ('A3', '後：放進半格，牌背朝上')], b=[('B2', '前：拿起一張牌'), ('B3', '後：牌背朝上，等訪客放')], h=[('D1', '主持：誰放了、誰還沒')])
BANDS['04-S4格亮起'] = dict(a=[('A3', '前：只有你放了'), ('A4', '後：兩張並排翻開，距離條出現')], b=[('B3', '前：只有你放了'), ('B4', '後：兩張並排翻開')], h=[('D2', '主持：看訪客走到哪')])
BANDS['05-S5同框演10秒'] = dict(a=[('A5', '前：按住往前走'), ('A6', '後：會合完成，停住（翻牌後做什麼：待定）')], b=[('B5', '前：等訪客走到'), ('B6', '後：會合完成，停住')], h=[('D3', '按「下一段：中午」')])
BANDS['07-S6解鎖'] = dict(a=[('A7', '四格海報；等在地人按「現在」')], b=[('B7', '「現在：開鏡頭」變橘色可按')], h=[('D4', '等在地人按「現在」，可代按')])
BANDS['08-S7鏡頭同框'] = dict(a=[('A8', '訪客：你的化身走進去，看大螢幕')], b=[('B8', '在地人：拼貼化預覽，原始影像不離開手機')], h=[('D4', '可代按「現在」；或不開鏡頭播示意')])
BANDS['09-S8換邊'] = dict(a=[('A9', '角色對調說明')], b=[('B9', '角色對調說明')], h=[('D5', '主持按「換邊」、存海報')])
BANDS['10-F1斷線'] = dict(a=[('A10', '前→後：正常 → 紅色橫幅')], b=[('B10', '前→後：正常 → 紅色橫幅')], h=[('D6', '看哪邊斷、代放（預錄）、回到正常')])
BANDS['11-F2鏡頭'] = dict(b=[('B11', '在地人：示意，非即時')], h=[('D4', '不開鏡頭，播示意')])
BANDS['12-F3骨架'] = dict(a=[('A11', '前→後：化身停住 → 站進框裡＋按鈕')])
BANDS['14-F5在線沒動作'] = dict(a=[('A3', '訪客：已放，等對方')], b=[('B1', '在地人：手牌還沒放')], h=[('D7', '等 24 秒 → 代放一張（預錄）')])


def f5():
    ch = chain([('role', '系統<br>（偵測）', 120), ('act', '在地人在線，<br>20 秒沒放牌', 180), ('sys', '控台顯示「等阿姆斯特丹<br>組員放牌」', 250),
                ('sys', '亮出「代放一張（預錄）」', 230), ('sys', '組員放了就消失；<br>主持代放則牌標「預錄」', 280)])
    ch += '<div class="ex" style="left:180px;top:216px">ex. 早晨 1/4，訪客已放牌背，在地人還沒放；20 秒是假設值</div>'
    b = ch + '<div class="sub">↓ 使用者實際看到的畫面（前 → 後）</div>'
    ov = (chip('08:19', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '待放') + slot(306, 70, 150, 100, 'b', '', on=True) + cb(340, 80, side='b') +
          chip('等阿姆斯特丹組員放牌（已等 24 秒）', 130, 190, 'yel'))
    b += frame(FX, FY, 'a_idle', ov, '大螢幕 · 等待中', '預設：黃色提示出現，遊戲不中斷')
    ov2 = (chip('08:19', 20, 14, 'time') + slot(150, 70, 150, 100, 'o', '', on=True) + cb(184, 80) + chip('預錄', 190, 176, 'red') +
           slot(306, 70, 150, 100, 'b', '', on=True) + cb(340, 80, side='b') + chip('兩張都放了，下一步翻開', 150, 200, 'grn'))
    b += frame(GX, FY, 'a_place', ov2, '大螢幕 · 主持代放後', '代放的牌標「預錄」，不裝成真人放的')
    b += bigarrow(660, 510, 280, '主持按「代放一張」')
    b += info([('', '預設狀態', '20 秒內不出現提示；之後黃色提示只在控台與大螢幕角落。'),
               ('', '怎麼回去', '組員放了牌，提示消失；若已代放，組員晚到的牌下一段才算。'),
               ('fail', '最壞情況', '一直不放：每段都由主持代放，整天都標「預錄」。'),
               ('pend', '待定', '20 秒門檻（假設值）；代放的牌從哪裡抽（預錄牌庫）。')])
    page(15, TOTAL, 'F5 失敗路徑：在地人在線但沒動作', '觸發：在地人在線，20 秒沒放牌', b, '14-F5在線沒動作')


def host_page():
    items = [('D0', 'S1 開局', '兩位都準備好：「開始」黃、可按'), ('D1', 'S2–S3 放牌中', '看誰放了；「下一段」灰（還不能按）'),
             ('D2', 'S4–S5 走去會合', '看訪客走到幾 %；「下一段」灰'), ('D3', 'S5 會合完成', '按「下一段：中午」（黃）'),
             ('D4', 'S6–S7 一天完成', '等「現在」；可代按、或不開鏡頭播示意'), ('D5', 'S8 換邊', '按「換邊」、存海報'),
             ('D6', 'F1 對岸斷線', '看哪邊斷；紅色「代放一張（預錄）」'), ('D7', 'F5 在線但沒動作', '已等 24 秒；「代放一張（預錄）」可按')]
    b = '<div style="position:absolute;left:40px;top:112px;font-size:17px;color:#444">主持＝現場的一位組員，用手機或筆電。主持只有這幾顆按鈕：<b>開始、下一段、換邊、存海報、現在（代按）、代放一張（預錄）、切預錄／回正常</b>。灰＝還不能按。沒有分數、沒有排名。</div>'
    sc = 0.74
    w, h = int(389 * sc), int(380 * sc)
    for i, (img, nm, cap) in enumerate(items):
        r, c = divmod(i, 4)
        x = 40 + c * (w + 40)
        y = 196 + r * (h + 100)
        b += f'<div class="flab" style="left:{x}px;top:{y-30}px;font-size:17px">{nm}</div>'
        b += f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff url({CR}{img}.png) 0 0/{w}px {h}px no-repeat;border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.35)"></div>'
        b += f'<div style="position:absolute;left:{x}px;top:{y+h+6}px;width:{w}px;font-size:14px;line-height:1.35;text-align:center;color:#333">{cap}</div>'
    page(17, TOTAL, '主持控台：什麼時候可以按什麼', '角色：主持（現場組員）；來源：UX 審查介面設計圖 D', b, '16-主持控台', H=1000)

# ===================== v9.1 新增：同框演 10 秒／定格帶著／F6 =====================
def mock(kind):
    """畫在 183x320 手機框內的草圖（不是 UX 審查設計圖；等 UX 審查串重出）"""
    side = 'b' if kind.endswith('_b') else 'a'
    col = '#e8832a' if side == 'b' else '#2f6fb5'
    who = '在地人（阿姆斯特丹）' if side == 'b' else '訪客（高雄）'
    def box(t, y, h, bg='#fff', fg='#222', fs=13, bd=''):
        return (f'<div style="position:absolute;left:10px;right:10px;top:{y}px;height:{h}px;background:{bg};color:{fg};font-size:{fs}px;line-height:1.3;'
                f'border-radius:8px;display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;{bd}"><div>{t}</div></div>')
    def bar(y, fill, txt):
        return (f'<div style="position:absolute;left:12px;right:12px;top:{y}px;height:16px;border-radius:9px;background:#fff;border:2px solid #222"></div>'
                f'<div style="position:absolute;left:14px;top:{y+2}px;width:{int(153*fill)}px;height:12px;border-radius:7px;background:#f6d34a"></div>'
                f'<div style="position:absolute;left:12px;right:12px;top:{y+20}px;text-align:center;color:#ddd;font-size:12px">{txt}</div>')
    k = kind.split('_')[0]
    s = f'<div style="position:absolute;left:0;right:0;top:0;height:30px;background:{col};color:#fff;font-size:13px;line-height:30px;text-align:center;font-weight:bold">{who}</div>'
    if k == 'goal':
        s += box('<b>要走到一起！</b><br>你和對方的化身，<br>要在咖啡亭前碰面', 42, 86, '#f6d34a', '#222', 14)
        s += bar(142, 1.0, '距離：遠')
        s += box('10 秒後開始，<br>一起往咖啡亭走', 206, 46, '#555', '#eee', 13)
        s += box('只在同一個畫面裡不算，<br>要走到同一個位置', 262, 44, 'transparent', '#ccc', 12, 'border:2px dashed #888')
    elif k == 'near':
        s += box('<b>快到了！</b>剩 4 秒', 42, 46, '#f6d34a', '#222', 15)
        s += bar(104, 0.25, '距離：近')
        s += box('看大螢幕：<br>兩個化身正在靠近', 168, 60, '#555', '#eee', 13)
        s += box('手機不用動，<br>人站在鏡頭前走就好', 240, 50, 'transparent', '#ccc', 12, 'border:2px dashed #888')
    elif k == 'hold':
        s += box('<b>定格！</b><br>貼進早晨', 42, 56, '#3d9a4f', '#fff', 15)
        s += box('帶著：咖啡', 110, 40, '#fff', '#222', 15, f'border:3px solid {col}')
        s += box('中午的牌：多一張<br>（內容待定）', 160, 54, 'transparent', '#ddd', 12, 'border:2px dashed #aaa')
        s += box('等主持按「下一段」', 230, 40, '#555', '#aaa', 13)
    elif k == 'nohold':
        s += box('<b>定格！</b><br>貼進早晨', 42, 56, '#3d9a4f', '#fff', 15)
        s += box('這次沒有帶東西', 110, 40, '#fff', '#222', 14, 'border:3px dashed #888')
        s += box('中午的牌：照常', 160, 40, '#555', '#eee', 13)
    return s


def band_html(sp):
    b = '<div style="position:absolute;left:40px;top:738px;font-size:18px;font-weight:bold;color:#555">↓ 手機與主持控台畫面（前 → 後）　左＝在地人、右＝訪客；虛線框＝草圖／待 UX 審查串重出</div>'
    gx = {'a': 40, 'b': 470, 'h': 900}
    lab = {'a': ('訪客手機（藍）', 'blu'), 'b': ('在地人手機（橘）', 'org'), 'h': ('主持控台', '')}
    for k in ['a', 'b', 'h']:
        items = sp.get(k)
        if not items:
            continue
        b += f'<div class="chip {lab[k][1]}" style="left:{gx[k]}px;top:768px;font-size:16px">{lab[k][0]}</div>'
        x = gx[k]
        for i, (img, cap) in enumerate(items):
            w, h = (HW, HH) if k == 'h' else (PH_W, PH_H)
            if i:
                b += f'<div class="bar" style="left:{x}px;top:{806+h//2}px;width:24px;border-top-width:3px"></div>'
                x += 30
            if img.startswith('PH'):
                b += (f'<div style="position:absolute;left:{x}px;top:806px;width:{w}px;height:{h}px;border:3px dashed #666;background:#fffbe9;border-radius:10px;'
                      f'display:flex;align-items:center;justify-content:center;text-align:center;font-size:14px;color:#555;padding:8px;box-sizing:border-box">待 UX 審查串重出<br>{img[3:]}</div>')
            elif img.startswith('M:'):
                b += (f'<div style="position:absolute;left:{x}px;top:806px;width:{w}px;height:{h}px;background:#222;border-radius:12px;overflow:hidden;border:3px dashed #666;box-sizing:border-box">{mock(img[2:])}</div>')
            else:
                st = (f'background:#fff url({CR}{img}.png) 0 0/{w}px {h}px no-repeat' if k == 'h' else f'background:#fff url({CR}{img}.png) center/{w}px {h}px no-repeat')
                b += f'<div style="position:absolute;left:{x}px;top:806px;width:{w}px;height:{h}px;{st};border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.35)"></div>'
            b += f'<div style="position:absolute;left:{x}px;top:{806+h+6}px;width:{w}px;font-size:14px;line-height:1.35;text-align:center;color:#333">{cap}</div>'
            x += w
    return b


BANDS['04-S4格亮起'] = dict(a=[('A3', '前：只有你放了'), ('PH:兩張翻開＋目標「要走到一起」', '後：翻開，接著 S5 開演前提示')],
                            b=[('B3', '前：只有你放了'), ('PH:兩張翻開＋目標', '後：同上')], h=[('D2', '主持：兩張翻開後，準備同框演')])
BANDS['05-S5同框演10秒'] = dict(a=[('M:goal_a', '前：開演前目標提示（要走到一起、距離：遠）'), ('M:near_a', '後：演中，距離條縮短')],
                              b=[('M:goal_b', '前：開演前目標提示，內容同左，身分標籤橘'), ('M:near_b', '後：演中，距離條縮短')],
                              h=[('D2', '主持：看兩路骨架有沒有進來（控台待重出）')])
BANDS['06-S5b定格帶著'] = dict(a=[('M:hold_a', '定格：「帶著：咖啡」，中午多一張牌')], b=[('M:hold_b', '在地人看到同樣的定格畫面')], h=[('D3', '按「下一段：中午」（黃）')])
BANDS['15-F6判斷不到'] = dict(a=[('M:nohold_a', '判斷不到「帶著」：不顯示標籤')], b=[('M:nohold_b', '同左')], h=[('PH:手動選「會合了／晚到的版本」', '位置也判不到：主持手選（待定）')])

BAR = ('<div style="position:absolute;left:132px;top:58px;width:380px;height:22px;border:3px solid #222;border-radius:12px;background:#fff"></div>'
       '<div style="position:absolute;left:136px;top:62px;width:{w}px;height:16px;border-radius:9px;background:#f6d34a"></div>')


def meet_mark():
    return ('<div style="position:absolute;left:472px;top:128px;font-size:40px;line-height:1;color:#f6d34a;text-shadow:0 0 3px #222,0 0 3px #222,0 0 3px #222">▼</div>' +
            chip('會合點：咖啡亭前', 408, 98, 'yel') +
            '<div style="position:absolute;left:392px;top:262px;width:170px;height:30px;border:4px dashed #f6d34a;border-radius:50%;box-shadow:0 0 0 2px #222"></div>')


def p5():
    ch = chain([('role', '兩位組員<br>（訪客、在地人）', 190), ('act', '同時站在鏡頭前，<br>往會合點走（10 秒）', 270),
                ('sys', '開演前先顯示目標：<br>會合點、距離條、「走到一起」', 280), ('sys', '兩路鏡頭各自算骨架，<br>兩個化身同框走進場景', 260), ('sys', '距離條隨兩人靠近縮短；<br>10 秒到，畫面定格', 250)])
    ch += '<div class="ex" style="left:210px;top:216px">ex. 08:24 兩張牌翻開；先看到「要走到一起」，再開始 10 秒；人要走到同一個位置才算，同在一個畫面不算</div>'
    b = ch + '<div class="sub">↓ 大螢幕看到的畫面（前 → 後）；手機與控台見下方</div>'
    ov = (chip('08:24', 20, 14, 'time') + chip('要走到一起！', 130, 12, 'task') + '<div style="position:absolute;left:30px;top:56px;font-size:15px;background:#fff;border:2px solid #222;border-radius:10px;padding:0 6px">距離：遠</div>' +
          BAR.format(w=372) + meet_mark() + chip('10 秒後開始：一起往咖啡亭走', 120, 296, 'yel'))
    b += frame(FX, FY, 'a_idle', ov, '大螢幕 · 開演前（目標提示）', '預設：先看目標，再開始 10 秒；兩邊手機同時顯示相同提示')
    ov2 = (chip('08:24', 20, 14, 'time') + chip('剩 4 秒', 500, 14, 'task') + '<div style="position:absolute;left:30px;top:56px;font-size:15px;background:#fff;border:2px solid #222;border-radius:10px;padding:0 6px">距離：近</div>' +
           BAR.format(w=96) + meet_mark() + chip('兩個化身正在靠近', 200, 296, 'blu'))
    b += frame(GX, FY, 'a_walk', ov2, '大螢幕 · 演中（10 秒內）', '距離條縮短；兩人走到會合點才算會合')
    b += bigarrow(660, 510, 280, '10 秒倒數開始')
    b += info([('', '預設狀態', '開演前先顯示會合點與「走到一起」，兩支手機和大螢幕一樣；再開始 10 秒。'),
               ('', '怎麼回去', '10 秒不重來、不暫停；到了自動定格，進下一頁（S5b）。'),
               ('fail', '失敗路徑 → F3 / F6', '骨架認不到 → F3（按鈕備案）；定格時判斷不到「帶著」→ F6。'),
               ('pend', '待定', '10 秒夠不夠；兩路骨架同步差 2 秒內（假設）；距離條算法＝兩化身水平距離（假設）；翻牌後是否直接進 S5（不再說說話）。')])
    page(6, TOTAL, 'S5 兩人同框演 10 秒：走到一起', '觸發：兩張牌翻開後，開始 10 秒', b, '05-S5同框演10秒')


def p5b():
    ch = chain([('role', '系統<br>（10 秒到）', 150), ('act', '自動收，不用按', 200),
                ('sys', '粗判兩人靠近＝會合；<br>手停在哪個物件旁＝帶著它', 290), ('sys', '定格貼進海報，標「會合了」<br>（沒靠近＝晚到的版本）', 290), ('sys', '帶著的物件顯示在畫面下方；<br>下一段牌堆多一張', 290)])
    ch += '<div class="ex" style="left:150px;top:216px">ex. 08:29 定格；手停在咖啡旁 → 畫面下方「帶著：咖啡」；中午的牌堆多一張（內容待定，不預寫）</div>'
    b = ch + '<div class="sub">↓ 大螢幕看到的畫面（前 → 後）；手機與控台見下方</div>'
    ov = (chip('08:29', 20, 14, 'time') + chip('10 秒到，定格', 200, 12, 'grn') +
          chip('手停在咖啡旁', 420, 100, 'pend') + chip('帶著的判斷方式：待定', 190, 296, 'pend'))
    b += frame(FX, FY, 'a_meet', ov, '大螢幕 · 10 秒到', '定格當下的兩個化身')
    tiles = ''
    cols = ['#f6e6b8', '#ececec', '#ececec', '#ececec']
    nm = ['早晨', '中午', '傍晚', '半夜/清晨']
    for i in range(4):
        bd = '#3d9a4f' if i == 0 else '#aaa'
        tiles += (f'<div style="position:absolute;left:{40+i*128}px;top:90px;width:116px;height:120px;border:4px {"solid" if i==0 else "dashed"} {bd};border-radius:8px;background:{cols[i]}">'
                  f'<div style="position:absolute;bottom:6px;width:100%;text-align:center;font-size:14px">{nm[i]}</div>' +
                  ('<div style="position:absolute;right:-8px;top:-10px;width:22px;height:22px;border-radius:50%;background:#3d9a4f;color:#fff;text-align:center;font-size:14px;line-height:22px">✓</div>' if i == 0 else '') + '</div>')
    ov2 = (chip('08:29', 20, 14, 'time') + chip('會合了，早晨完成', 140, 12, 'grn') + tiles +
           chip('帶著：咖啡', 30, 250, 'blu') + card(230, 232, '', 'o', down=True, w=46, h=60) + chip('中午的牌：多一張（內容待定）', 290, 256, 'pend') +
           chip('標籤是否 3 種：待定', 330, 296, 'pend'))
    b += frame(GX, FY, 'empty', ov2, '大螢幕 · 貼進海報後', '畫面下方「帶著：…」，下一段牌堆多一張')
    b += bigarrow(660, 510, 280, '10 秒到（自動）')
    b += info([('', '預設狀態', '定格後自動貼進海報；主持按「下一段」才進中午（不自動跳）。'),
               ('', '怎麼回去', '已貼進海報的格不再改；「帶著」只影響下一段牌，不計分。'),
               ('fail', '失敗路徑 → F6', '判斷不到「帶著」：不給標籤，退回只看有沒有會合，下一段照常。'),
               ('pend', '待定', '帶著的判斷方式；標籤是否 3 種（食物飲料／交通工具／隨身小物）；第 2 層是多出牌還是替換牌。')])
    page(7, TOTAL, 'S5b 定格：貼進海報、帶著物件進下一段', '觸發：10 秒到（自動）', b, '06-S5b定格帶著')


def f6():
    ch = chain([('role', '系統<br>（定格當下）', 150), ('act', '10 秒到，<br>骨架判斷不到「帶著」', 270),
                ('sys', '不給「帶著」標籤，<br>不猜、不硬配', 220), ('sys', '退回只看有沒有會合<br>（兩化身位置粗判）', 240), ('sys', '下一段照常，<br>不多加第 2 層牌', 220)])
    ch += '<div class="ex" style="left:170px;top:216px">ex. 08:29 定格，鏡頭被擋住，只有位置資料：兩人靠近＝會合了；沒有「帶著」</div>'
    b = ch + '<div class="sub">↓ 大螢幕看到的畫面（前 → 後）；手機與控台見下方</div>'
    ov = (chip('08:29', 20, 14, 'time') + chip('10 秒到，定格', 200, 12, 'grn') + chip('判斷不到「帶著」', 190, 296, 'red'))
    b += frame(FX, FY, 'a_meet', ov, '大螢幕 · 定格當下', '預設：和 S5b 一樣先定格')
    ov2 = (chip('08:29', 20, 14, 'time') + chip('會合了，早晨完成', 140, 12, 'grn') + chip('這次沒有「帶著」', 30, 250, 'pend') +
           chip('中午的牌：照常', 330, 250, 'blu') + chip('位置也判不到：主持手選（待定）', 160, 296, 'pend'))
    b += frame(GX, FY, 'a_meet', ov2, '大螢幕 · 退回只看會合', '貼進海報；不顯示錯誤字眼')
    b += bigarrow(660, 510, 280, '判斷不到')
    b += info([('', '預設狀態', '正常時走 S5b；只有判斷不到時才走這頁。'),
               ('', '怎麼回去', '下一段開始就回到正常流程；下次照常判斷。'),
               ('fail', '最壞情況', '連位置都判不到：主持手動選「會合了／晚到的版本」，畫面照常往下。'),
               ('pend', '待定', '主持手選的介面；判斷不到時要不要在手機上提示一個小字。')])
    page(16, TOTAL, 'F6 失敗路徑：骨架判斷不到「帶著」', '觸發：10 秒到，判斷不到', b, '15-F6判斷不到')


def host_page():
    items = [('D0', 'S1 開局', '兩位都準備好：「開始」黃、可按'), ('D1', 'S2–S3 放牌中', '看誰放了；「下一段」灰（還不能按）'),
             ('D2', 'S4–S5 同框演中', '看兩路骨架、距離條；「下一段」灰'), ('D3', 'S5b 定格完成', '按「下一段：中午」（黃）'),
             ('D4', 'S6–S7 一天完成', '等「現在」；可代按、或不開鏡頭播示意'), ('D5', 'S8 換邊', '按「換邊」、存海報'),
             ('D6', 'F1 對岸斷線', '看哪邊斷；紅色「代放一張（預錄）」'), ('D7', 'F5 在線但沒動作', '已等 24 秒；「代放一張（預錄）」可按')]
    b = '<div style="position:absolute;left:40px;top:112px;font-size:17px;color:#444">主持＝現場的一位組員，用手機或筆電。主持只有這幾顆按鈕：<b>開始、下一段、換邊、存海報、現在（代按）、代放一張（預錄）、切預錄／回正常</b>。灰＝還不能按。沒有分數、沒有排名。D2、D3 的內容尚未依「同框演 10 秒」重出（待 UX 審查串）。</div>'
    sc = 0.74
    w, h = int(389 * sc), int(380 * sc)
    for i, (img, nm, cap) in enumerate(items):
        r, c = divmod(i, 4)
        x = 40 + c * (w + 40)
        y = 196 + r * (h + 100)
        b += f'<div class="flab" style="left:{x}px;top:{y-30}px;font-size:17px">{nm}</div>'
        b += f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff url({CR}{img}.png) 0 0/{w}px {h}px no-repeat;border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.35)"></div>'
        b += f'<div style="position:absolute;left:{x}px;top:{y+h+6}px;width:{w}px;font-size:14px;line-height:1.35;text-align:center;color:#333">{cap}</div>'
    page(17, TOTAL, '主持控台：什麼時候可以按什麼', '角色：主持（現場組員）；來源：UX 審查介面設計圖 D', b, '16-主持控台', H=1000)


for f in [p0, p1, p2, p3, p4, p5, p5b, p6, p7, p8, f1, f2, f3, f4, f5, f6, host_page, pend_page, sim1, sim2, sim3]:
    f()
print('done', OUT)
