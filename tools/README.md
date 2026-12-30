# 工具 / Tools

| 檔案 / File | 說明 / Description |
|---|---|
| `replay_verify.py` | 從冷開機重播按鍵紀錄（JSON 或 FM2），計算 GP、RTA、分段、8-4 各房、死亡與違規按鍵，並和 `verification/p68_expected.json` 比對。/ Replays an input movie (JSON or FM2) from cold boot, computes GP, RTA, splits, 8-4 rooms, deaths and illegal inputs, and compares with `verification/p68_expected.json`. |
| `libretro_nes.py` | 最小 libretro 包裝，載入 Nestopia 核心。/ Minimal libretro wrapper that loads the Nestopia core. |
| `requirements.txt` | Python 相依套件。/ Python dependencies. |

## 需求 / Requirements

- Python 3.9+
- numpy, Pillow
- libretro Nestopia 核心（`nestopia_libretro.so`）。Debian/Ubuntu：`sudo apt install libretro-nestopia`。其他系統請用 `--core` 或環境變數 `NESTOPIA_CORE` 指定路徑。
  The libretro Nestopia core. On Debian/Ubuntu: `sudo apt install libretro-nestopia`. Elsewhere pass `--core` or set `NESTOPIA_CORE`.
- 自備合法取得的日版 ROM，SHA256 `f61548fdf1670cffefcc4f0b7bdcdd9eaba0c226e3b74f8666071496988248de`。/ Your own legally obtained Japanese ROM with that SHA256.
- 選擇性：錄影需要 `ffmpeg`。/ Optional: `ffmpeg` for video output.

## 使用 / Usage

```bash
pip install -r tools/requirements.txt
python3 tools/replay_verify.py --rom /path/to/smb1_jp.nes
python3 tools/replay_verify.py --rom /path/to/smb1_jp.nes --inputs inputs/p68_inputs.fm2
python3 tools/replay_verify.py --rom /path/to/smb1_jp.nes --video out/p68.mp4
python3 tools/replay_verify.py --rom /path/to/smb1_jp.nes --out verification/my_replay.json
```

結束碼 / Exit codes: 0 = 驗證通過 / verified; 1 = 結果不符或違反規則 / mismatch or legality failure; 2 = ROM 雜湊不符 / ROM hash mismatch.

## 本專案的驗證結果 / Verification in this repository

- JSON 重播與 FM2 重播結果相同；JSON 重播連跑兩次結果相同（`verification/`）。
  The JSON and FM2 replays give identical results, and two JSON replays are identical (`verification/`).
- GP 17,685 幀 = 4:54.265；RTA 17,840 幀 = 4:56.844；0 死亡；L+R 0；U+D 0；全程小瑪利歐。
- 分段：1-1 2,290 / 1-2 1,495 / 4-1 2,603 / 4-2 1,349 / 8-1 3,046 / 8-2 2,143 / 8-3 2,101 / 8-4 2,658（695 / 440 / 369 / 873 / 281）。

計時判定：1-1 可操作首幀為 `OperMode == 1`、`OperMode_Task ($0772) == 3`、`Player_State == 8` 的第一幀（開機初期標題畫面會短暫出現 `Player_State == 8`，因此加上 Task 條件）。斧頭以 `OperMode == 2` 判定。

Timing detection: the first controllable 1-1 frame is the first frame with `OperMode == 1`, `OperMode_Task ($0772) == 3` and `Player_State == 8` (the title screen briefly shows `Player_State == 8` early after boot, hence the Task condition). The axe is detected by `OperMode == 2`.
