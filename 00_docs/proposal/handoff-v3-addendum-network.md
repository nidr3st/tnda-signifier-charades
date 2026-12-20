# 交接單 v3 補充：連線（12/20）
（handoff-v3.md 是受保護檔，不直接改，補充放這裡。）
連線已做：PeerJS（`01_proto-web/`，說明 `01_proto-web/NETWORK.md`）。用了哪些服務、TURN 額度與硬上限、誰負責看、評圖前要確認什麼，見 `00_docs/research/network-quota.md`。**TURN 額度有限，評圖前務必依該檔第 7 節確認。** 本檔取代 handoff-v3 第 5 節「連線之後再做」的順序：連線層現已存在，agent 不必重做，只需要實測與調整。
