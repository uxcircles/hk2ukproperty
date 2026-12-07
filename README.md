# 遷居 HK2UK Property：網站重新設計概念

這是 UX CIRCLES 為「遷居」HK2UK Property（HK 2 UK Property Management Ltd）製作的**非官方**網站重新設計概念，並非官方網站。官方網站：https://www.hk2ukproperty.com/

- 網址：https://uxcircles.github.io/hk2ukproperty/（中文）、`/en/`（English）
- 每頁頂部有「概念」標示列，所有頁面均設 `noindex, nofollow`，`robots.txt` 禁止搜尋引擎收錄。

## 頁面

| 路徑 | 內容 |
|---|---|
| `/`、`/en/` | 首頁：觀景窗主視覺、片庫（13 段新屋實地影片）、六項服務、置業路線圖、印花稅估算、物業放售、服務範圍地圖、關於、聯絡表格 |
| `/privacy.html`、`/en/privacy.html` | 私隱聲明草稿（現有網站的私隱聲明頁是空白的） |
| `/404.html` | 「NO SIGNAL」找不到頁面 |

## 如何修改

內容寫在 `_build/pages.py`，中英文並排寫成 `L(english, 中文)`。修改後：

```
python3 _build/pages.py      # 生成 HTML
python3 _build/fonts.py      # 只在中文字有改動時需要：重新截取 Noto Sans TC 子集
python3 _build/pages.py      # 再生成一次，更新快取版本號
```

- 樣式：`assets/site.css`（顏色在 `:root`）
- 互動：`assets/site.js`（香港／英國時鐘、時間碼、印花稅計算、表格）
- 地圖：`assets/map.js`（MapLibre GL + OpenFreeMap，顏色在檔案頂部的 `C`）
- 字型全部自行託管於 `assets/fonts/`

## 設計概念

- **招牌元素：一鏡到底的攝影機觀景窗。** 遷居最獨特的服務，是團隊親身到場、以一鏡到底影片記錄物業，讓香港客人不用「隔山買牛」。所以整個網站都以觀景窗為框架：首頁主視覺有 REC 紅點、走動中的時間碼、四角取景框；服務卡以 CH 01–06 標示；置業路線圖寫成 SHOT 01–11 的分鏡表；YouTube 新屋影片變成 TAPE 01–13 錄影帶標籤；地圖上的紅點就是拍攝過的屋苑；網站圖示是取景框加 REC 紅點；404 頁是「NO SIGNAL」。頁頭的香港／英國雙時鐘，對應 HK→UK 的名字和時差。
- **主視覺類型：`viewfinder`**（全幅相片的變化版，以觀景窗包圍遷居自己拍攝的示範單位相片）。同行業最近三個概念（JoyHome、Withyou、UKPM）都不是這種做法。
- **字型：** Barlow Condensed（呼應遷居 YouTube 縮圖上的窄身粗體標題）、Schibsted Grotesk（內文）、DM Mono（時間碼、標籤）、Noto Sans TC（與「遷居」標誌同為黑體）。
- **顏色：** 標誌的黑色 `#141414`、標誌筆刷的粉紅 `#f7dde1`／`#efc3ca`、REC 紅 `#c8202e`，以及觀景窗黑 `#0d0d0d`。前三個物業概念分別是藏青、磚紅米色、湖水綠，這次是黑、粉紅、紅。
- **標題：** 「未落機，已經睇過間屋」／"Walk through the house before your flight lands"。
- **與同行業上兩個概念的分別：** 沒有左文右圖分割版面、沒有拱形相框、沒有浮動標籤；標題不用斜體或彩色重點字；首頁下方沒有緊接數字列。

## 內容來源

- 服務內容、收費（租務管理 9% + VAT）、覆蓋地區、置業路線圖、物業放售、投資項目：遷居網站各頁（2026 年 12 月讀取），中文採用網站原文並稍作整理。
- 800+／300 個家庭：遷居網站「關於我們」。網站註明數字來源。
- 公司編號 12978561、註冊地址 128 City Road：Companies House。
- 片庫：遷居 YouTube 頻道 @hk2ukproperty 的影片標題（屋苑、地區、發展商）。地圖紅點是郵區的大概位置，並非屋苑實際位置。
- 印花稅：GOV.UK「Residential property rates」及「Stamp Duty Land Tax」頁面（2025 年 4 月 1 日起稅率；首次置業 £300,000 免稅、樓價上限 £500,000；額外物業附加 5%；非英國居民附加 2%）。工具標明「只供參考，並非稅務意見」。
- 相片：全部來自遷居網站（示範單位室內相），沒有使用圖庫相片，也沒有任何人物照片。

## 需要遷居確認

1. 私隱聲明是草稿，需由遷居審閱，包括保存期限及是否已向 ICO 登記。
2. 地產代理及租務代理在英國須加入糾紛處理計劃（如 The Property Ombudsman 或 Property Redress Scheme），租務代理亦須有 Client Money Protection；如已加入，建議在網站列明會員編號。
3. 「投資項目」只保留了合約條款的描述，刻意沒有寫出「回報率高達 8.5%」等數字，並加上風險提示；如要加回，建議由律師或合規顧問審閱。
4. 片庫中的屋苑是過往拍攝，不代表仍有單位出售。
5. 辦公室是否接受到訪、到訪是否需要預約。
6. Leeds 在遷居網站的覆蓋地區列表中，但距離 Warrington 多於 45 分鐘車程，需確認。

## 授權

MapLibre GL JS（BSD-3-Clause，見 `assets/vendor/maplibre/LICENSE.txt`）。地圖資料 © OpenStreetMap contributors，圖磚由 OpenFreeMap 提供。
