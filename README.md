# Double Heart City Launcher v5

<<<<<<< HEAD
## 功能
- 進入雙心市：開啟 `https://cfx.re/join/el5kjb`。
- 開啟 FiveM 資料夾：先依目前 Windows 使用者的環境變數與常見安裝位置自動尋找。
- 若玩家使用自訂安裝位置，第一次按下按鈕時可自行選取 `FiveM.app` 或其上一層 `FiveM` 資料夾；選取結果會儲存在該玩家自己的 `%APPDATA%\DoubleHeartCityLauncher\config.json`。其他玩家不會共用或覆蓋這個路徑。
=======
- 進入雙心市：開啟 `https://cfx.re/join/el5kjb`，啟動器保持開啟。
- 開啟 FiveM 資料夾：自動尋找常見安裝位置 `%LOCALAPPDATA%\\FiveM\\FiveM.app`。
>>>>>>> a3edc299797334de8aa0730f7781fba8bbe1d1d1
- 開啟啟動器位置：開啟 EXE 所在資料夾。

## 玩家使用方式
從 GitHub Releases 下載 `DoubleHeartCityLauncher.exe`，下載後直接雙擊即可，不需要安裝 Python。

## 本機建置 EXE
1. Windows 安裝 Python 3.10 或更新版本（建議 3.12）。
2. 解壓縮專案。
3. 雙擊 `build_windows.bat`。
4. EXE 位於 `dist\DoubleHeartCityLauncher.exe`。

## 注意
- 每位玩家的 FiveM 資料夾路徑都由自己的電腦自動偵測或首次自行選取，不會寫死管理者的路徑。
- 如果 FiveM 之後被移動或重新安裝，玩家可刪除 `%APPDATA%\DoubleHeartCityLauncher\config.json`，再按按鈕重新選取。
- 進入伺服器仍需電腦已安裝 FiveM，且 Windows 的 cfx.re 網址關聯正常。
