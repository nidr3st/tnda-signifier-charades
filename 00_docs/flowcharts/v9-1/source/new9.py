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
BANDS['05-S5完成下一段'] = dict(a=[('A5', '前：按住往前走'), ('A6', '後：會合完成，停住（翻牌後做什麼：待定）')], b=[('B5', '前：等訪客走到'), ('B6', '後：會合完成，停住')], h=[('D3', '按「下一段：中午」')])
BANDS['06-S6解鎖'] = dict(a=[('A7', '四格海報；等在地人按「現在」')], b=[('B7', '「現在：開鏡頭」變橘色可按')], h=[('D4', '等在地人按「現在」，可代按')])
BANDS['07-S7鏡頭同框'] = dict(a=[('A8', '訪客：你的化身走進去，看大螢幕')], b=[('B8', '在地人：拼貼化預覽，原始影像不離開手機')], h=[('D4', '可代按「現在」；或不開鏡頭播示意')])
BANDS['08-S8換邊'] = dict(a=[('A9', '角色對調說明')], b=[('B9', '角色對調說明')], h=[('D5', '主持按「換邊」、存海報')])
BANDS['09-F1斷線'] = dict(a=[('A10', '前→後：正常 → 紅色橫幅')], b=[('B10', '前→後：正常 → 紅色橫幅')], h=[('D6', '看哪邊斷、代放（預錄）、回到正常')])
BANDS['10-F2鏡頭'] = dict(b=[('B11', '在地人：示意，非即時')], h=[('D4', '不開鏡頭，播示意')])
BANDS['11-F3骨架'] = dict(a=[('A11', '前→後：化身停住 → 站進框裡＋按鈕')])
BANDS['13-F5在線沒動作'] = dict(a=[('A3', '訪客：已放，等對方')], b=[('B1', '在地人：手牌還沒放')], h=[('D7', '等 24 秒 → 代放一張（預錄）')])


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
    page(14, TOTAL, 'F5 失敗路徑：在地人在線但沒動作', '觸發：在地人在線，20 秒沒放牌', b, '13-F5在線沒動作')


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
    page(15, TOTAL, '主持控台：什麼時候可以按什麼', '角色：主持（現場組員）；來源：UX 審查介面設計圖 D', b, '14-主持控台', H=1000)
