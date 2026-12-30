# P68 按鍵紀錄 / P68 input movie

- `p68_inputs.json`：JSON。`inputs[i]` 是開機後第 `i` 幀（`i = 0` 為開機後第一幀）送給 1 號手把的 libretro 按鍵位元遮罩。
  JSON. `inputs[i]` is the libretro joypad bitmask for controller 1 on frame `i` after power-on (`i = 0` is the first frame).
- `p68_inputs.fm2`：FCEUX FM2 格式，每行一幀，手把欄位順序為 `RLDUTSBA`，只有 1 號手把（`port0 1`, `port1 0`）。
  FCEUX FM2 format, one frame per line, pad order `RLDUTSBA`, controller 1 only.

兩個檔案都有 17,880 幀，從開機開始，到斧頭被判定的前一幀結束。START 第一次按下在第 40 幀；1-1 第一次可以操作在第 195 幀；斧頭在第 17,880 幀被判定。GP = 17,880 − 195 = 17,685 幀。

Both files contain 17,880 frames, from power-on to the frame before the axe is registered. START is first pressed on frame 40; 1-1 becomes controllable on frame 195; the axe is registered on frame 17,880. GP = 17,880 − 195 = 17,685 frames.

位元 / Bits: B=1, SELECT=4, START=8, UP=16, DOWN=32, LEFT=64, RIGHT=128, A=256.

合法性 / Legality: 0 幀同時按左右，0 幀同時按上下，沒有 SELECT，沒有其他位元。/ 0 frames of L+R, 0 frames of U+D, no SELECT, no other bits.

## 來源 / Provenance

按鍵紀錄是把 P68 原本的執行程式從冷開機重跑一次、逐幀記錄送出的按鍵而產生的。這次重跑的結果（GP、分段、8-4 各房、每關入口 PRNG）與 P68 原始的 record / verify 紀錄完全一致。

The movie was produced by re-running the original P68 driver from cold boot and logging every controller-1 input it sent. That re-run matched the original P68 record/verify results exactly (GP, splits, 8-4 rooms, entry PRNG).

8-2 和 8-4 第 3 房的操作來自 Maru 的 RTA 規則 TAS（YouTube `giMUAlZvryI`）。/ The 8-2 and 8-4 room 3 inputs were learned from Maru's RTA-rules TAS (YouTube `giMUAlZvryI`).

## 播放 / Playback

建議用本專案的驗證腳本，在 libretro Nestopia 上從冷開機重播（記錄時使用的模擬器）：

Use this project's verification script, which replays from cold boot on libretro Nestopia (the emulator used for the recording):

```bash
pip install -r tools/requirements.txt
python3 tools/replay_verify.py --rom /path/to/your/smb1_jp.nes                       # JSON
python3 tools/replay_verify.py --rom /path/to/your/smb1_jp.nes --inputs inputs/p68_inputs.fm2
```

FM2 也可以用 FCEUX 開啟，但不同模擬器的開機時序可能不同，可能造成失步；本專案只在 libretro Nestopia 1.53.0 上驗證過。

The FM2 can also be opened in FCEUX, but boot timing can differ between emulators and may desync; it has only been verified on libretro Nestopia 1.53.0.

ROM 不附在本專案中。請使用 SHA256 為 `f61548fdf1670cffefcc4f0b7bdcdd9eaba0c226e3b74f8666071496988248de` 的日版 ROM。

No ROM is included. Use the Japanese ROM with SHA256 `f61548fdf1670cffefcc4f0b7bdcdd9eaba0c226e3b74f8666071496988248de`.
