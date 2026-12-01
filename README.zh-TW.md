# Personal Visual System

[English](README.md) | 繁體中文

一套可重複使用的視覺規格，供 AI 製作投影片、網頁、圖表與技術文件。

**把視覺判斷寫下來，讓不同作品都能沿用。**

## 為什麼需要它

AI 很快就能做出網頁或簡報，但要調整到自己想要的樣子，常常得重複說：顏色少一點、不要每段都包卡片、用留白拉出層級、把關係畫清楚。

Personal Visual System 把這些反覆出現的判斷整理成可以重複交給 AI 使用的視覺規格。如果你經常請 AI 製作視覺作品，也發現自己在不同任務裡反覆提出相同修改，這份規格就能派上用場。

## 同一套視覺語言，不同的構圖

**視覺語言一致，版面不必相同。** 以下用虛構情境與中性編輯提示，展示同一套規則如何適應不同媒介。每張預覽只呈現一種構圖，完整範例保留在 HTML 中。

### 文章

![文章節錄：清楚的標題、自然閱讀流與一處簡潔的重點提示](assets/examples/article.png)

保留閱讀節奏與層級，用一條細線標出重點。

[線上範例](https://tsungyentsai.github.io/personal-visual-system/examples/article.html) · [查看原始碼](examples/article.html)

### 投影片

![單張 16:9 模板投影片，以觀察、調整、檢查與使用形成四步回饋迴圈](assets/examples/presentation.png)

用四步流程與回饋連線表達持續改善。模板含講稿與附錄，可挑選需要的版型。

[線上範例](https://tsungyentsai.github.io/personal-visual-system/examples/presentation.html) · [查看原始碼](templates/presentation.html)

### 關係圖

![驗證流程圖：發布主路徑，以及檢查後返回主流程的修正迴圈](assets/examples/diagram.png)

用分組、位置與連線，區分發布、檢查和修正的路徑。

[線上範例](https://tsungyentsai.github.io/personal-visual-system/examples/diagram.html) · [查看原始碼](examples/diagram.html)

## 重複使用的是什麼

- **Tokens：** 精確色碼（含狀態色與圖表系列色），以及字級、間距、圓角與版面數值，匯出為 JSON 與 CSS 變數。
- **視覺結構：** 流程、比較、數值、表格、圖片與重點提示。
- **元件：** 標籤、導覽、日期索引、時間軸、展開內容、延伸連結、引述與程式碼，從實際的文章與個人網站使用中整理而來。
- **構圖規則：** 依語意選擇結構。比較讓項目對齊，順序用連線表達，證據留空間給圖片，文章保留自然閱讀流。

[視覺風格指南](visual-style-guide.md)是唯一的規格來源。先看規格、理解內容關係，再沿用規則，不必照抄截圖的版面。光有色票或 CSS 主題，還不足以做出這些選擇。

## 如何搭配 AI 使用

附上完整的 [`visual-style-guide.md`](visual-style-guide.md)，提供這次的內容與輸出媒介，再複製下面這段：

```text
請完整閱讀 visual-style-guide.md，並把它當作這次任務的視覺規格。

保留我提供的內容、主張、不確定性與語意。
不要複製示範文案，也不要把範例版面當作必須套用的格式。

沿用指南的色票、字體、層級、間距、視覺結構、構圖規則與媒介規範。
依據這次內容之間的關係決定結構。

交付前請實際渲染並檢查：溢出、裁切、對比、對齊、圖片比例、資訊層級，
以及是否使用過多卡片。網頁要檢查窄螢幕，簡報要逐張檢查。
若使用替代字型或刻意偏離規格，請說明。

這次的任務與內容：
[填入媒介、讀者、限制與來源內容。]
```

使用 Claude Design、Google Stitch 等接受 DESIGN.md 的設計 agent 時，直接上傳 `visual-style-guide.md`；第 1–9 章依照 DESIGN.md 的章節順序。

使用 Codex、Claude Code 等能讀取 repository 的 agent 時：

1. 提供 repository 存取權與這次任務的內容。
2. 閱讀 [`AGENTS.md`](AGENTS.md)、完整指南，以及相關範例。
3. 產生作品，再實際渲染並檢查畫面。
4. 同一個偏好反覆出現時，再更新規格。

若要沿用簡報版型，複製 [`templates/presentation.html`](templates/presentation.html)，並閱讀[模板使用說明](templates/README.md)（[線上預覽](https://tsungyentsai.github.io/personal-visual-system/templates/presentation.html)）。模板保留可編輯版型、講稿、附錄、導覽與列印功能，內容皆為中性編輯提示。

若要直接使用 CSS，依序載入 `tokens/tokens.css`、`styles/base.css`、`styles/patterns.css`，並保留字型的相對路徑。[線上視覺參考](https://tsungyentsai.github.io/personal-visual-system/style-preview.html)也能以[單一檔案](style-preview.html)離線開啟。

## 專案內容

- `visual-style-guide.md` — 唯一的規格與色票來源
- `AGENTS.md` — agent 工作指引
- `tokens/` — 產生的 JSON 與 CSS tokens
- `styles/` — 精簡參考 CSS
- `examples/` — 文章、關係圖實作與簡報入口
- `templates/` — 可重用的 HTML 簡報與編輯說明
- `assets/examples/` — 三張 README 預覽圖
- `tools/` — 色票產生與驗證工具

更新產生的色票，並檢查 repository 一致性：

```sh
python3 tools/generate_tokens.py
python3 tools/validate.py
```

## 目前狀態

**v0.1 候選版。** 包含規格、精簡參考樣式與跨媒介範例。等相同需求在實際使用中反覆出現，再抽出共用工具。

目前沒有元件庫、前端套件、自動生成工具、通用排版引擎或深色主題，也不需要前端建置步驟。截圖需手動更新；若未另行提供繁中字型，會依指南使用替代字型。

專案原創程式碼、文件與素材採用 [MIT License](LICENSE)。附帶及內嵌的 Lato 字型保留原有的 [SIL Open Font License 1.1](assets/fonts/OFL.txt)。
