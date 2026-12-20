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
