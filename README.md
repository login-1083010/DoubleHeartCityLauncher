# Double Heart City Launcher v4

## 品牌素材\n- 啟動器介面內使用雙心市紅金圓形 DH Logo。\n- Windows 工作列、視窗左上角及 EXE 檔案圖示均使用雙心市自己的紅金 DH Logo。\n- 雙心市 Logo 與 ICO 圖示會一起打包進 EXE，玩家不需要另外下載素材。\n\n## 功能
- 進入雙心市：開啟 `https://cfx.re/join/el5kjb`，啟動器保持開啟。
- 開啟 FiveM 資料夾：自動尋找常見安裝位置 `%LOCALAPPDATA%\\FiveM\\FiveM.app`。
- 開啟啟動器位置：開啟 EXE 所在資料夾。

## 玩家使用方式
從 GitHub Releases 下載 `DoubleHeartCityLauncher.exe`，下載後直接雙擊即可，不需要安裝 Python。

## 將啟動器發布成公開下載連結（管理者操作一次即可）
1. 登入 GitHub，建立一個新的 repository（建議名稱 `DoubleHeartCityLauncher`）。
2. 將本專案所有檔案上傳到 repository。Repository 若要讓所有玩家下載，請設為 **Public**。
3. 在 repository 的 **Settings → Actions → General → Workflow permissions** 確認允許 workflow 執行；此專案 workflow 已宣告 `contents: write`。
4. 在本機專案資料夾開啟終端機，依序執行：
   ```bash
   git init
   git add .
   git commit -m "Double Heart City Launcher v4"
   git branch -M main
   git remote add origin https://github.com/你的GitHub帳號/DoubleHeartCityLauncher.git
   git push -u origin main
   ```
5. 建立並推送版本標籤：
   ```bash
   git tag v4.0.0
   git push origin v4.0.0
   ```
6. GitHub 會自動使用 Windows 建置環境產生獨立 EXE，並將 `DoubleHeartCityLauncher.exe` 放到 **Releases** 頁面。

## 公開下載網址
發布完成後，玩家可從：
`https://github.com/你的GitHub帳號/DoubleHeartCityLauncher/releases/latest`
下載最新版本。把網址中的 `你的GitHub帳號` 換成實際帳號即可。

## 本機建置 EXE（備用）
1. Windows 安裝 Python 3.10 或更新版本（建議 3.12）。
2. 解壓縮專案。
3. 雙擊 `build_windows.bat`。
4. EXE 位於 `dist\\DoubleHeartCityLauncher.exe`。

## 注意
- 目前提供的是原始碼與自動發布設定，不是已編譯的 EXE；GitHub Actions 需要由 repository 管理者推送版本標籤後才會產生公開下載檔。
- FiveM 資料夾按鈕會檢查常見預設位置；若安裝在自訂路徑，可能需要後續加入手動選擇資料夾功能。
- 進入伺服器仍需電腦已安裝 FiveM，且 Windows 的 cfx.re 網址關聯正常。
