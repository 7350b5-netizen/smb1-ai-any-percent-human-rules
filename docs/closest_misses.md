# 最接近的差距 / Closest misses

基準：P68，17,685 幀（4:54.265）。以下是各關、各房要再省 1 幀（前 7 關為再省 1 個 21 幀 Framerule）還差多少。數字取自研究日誌 §25、§26、§28 與 P69、P70 日誌。

Baseline: P68, 17,685 frames (4:54.265). Each row shows how far a stage or room is from saving one more frame (one 21-frame framerule for stages 1-1 to 8-3). Sources: research journal §25, §26, §28 and the P69/P70 journals.

| 關卡 / 房間 Stage / room | 目前 Current | 目標 Target | 差距 Gap | 卡點 Bottleneck |
|---|---:|---:|---:|---|
| 8-4 R2 | 440f | 439f | **0.1875 px**（3 subpixels；subspeed 凍結前為 0.5625 px / before subspeed freeze 0.5625 px） | 牆跳後 `x@269 = 2435.8750`，進管需 `≥ 2436.0`；提早 1 幀牆跳則差 0.6875 px / after the wall jump the pipe entry needs `x ≥ 2436.0` |
| 8-4 R5 | 281f | 280f | **0.6875 px** | `x@280 = 4803.3125`（套用 +0.3125 px 開場後），斧頭需 `x ≥ 4804.0` / axe requires `x ≥ 4804.0` |
| 8-4 R3 | 369f | 368f | **0.9375 px** | `x@198 = 3405.9375`，水管入口 `≤ 3404.99`；食人花鎖住最小跳高 / Piranha Plant fixes the minimum jump height |
| 8-4 R4 | 873f | 872f | **1.3125 px** | `x@698 = 1073.6875`，側管需 `≥ 1075.0`；水下全程游速 vx = 24 / full swim speed throughout |
| 8-4 R1 | 695f | 694f | **約 2.1 px / about 2.1 px**（§25：2.1250 px；P68、P69 日誌：2.1875 px） | `x@524 = 273.8750`，需 `≥ 276.0`；全程 vx = 40 |
| 1-1 | 2,290f | −21f | **5f** | 即使全程 vx = 40 並保留必要的 FPG 準備仍不足 5f / still 5f short even at full speed |
| 8-3 | 2,101f | −21f | **3.20f（8.00 px）**（另一份稽核以不同開場位置計為 2f / 5.0 px） | 煙火死區：需在 df ≤ 1367 觸旗，全速下界約 df 1370.20 / fireworks dead zone |
| 1-2 | 1,495f | −21f | 11f | 與 WR/TAS 同一 Framerule |
| 4-1 | 2,603f | −21f | 12f | 與 WR/TAS 同一 Framerule |
| 4-2 | 1,349f | −21f | 16f | 越牆會進入獎勵房；Top Clip 在無 L+R 下仍差 10–13f |
| 8-1 | 3,046f | −21f | 19f | 幾乎全程滿速 |
| 8-2 | 2,143f | −21f | 19f | 需要更早的砲彈 |

## 備註 / Notes

- 8-4 第 2 房找到比 Maru TAS 開場快 +1.25 px 的雙 0xD0 開場，並證明這是該平台上的上限；加上 subspeed 凍結後仍差 0.1875 px。
  A double-0xD0 opening in 8-4 room 2 is 1.25 px faster than the TAS opening and was shown to be the maximum on that platform; with subspeed freeze the room is still 0.1875 px short.
- 第 3 房的差距：§25 以門檻 3404.0 計算為 1.9375 px；P70 以水管入口 `≤ 3404.99` 計算為 0.9375 px。本表採用後者。
  Room 3 gap: §25 gives 1.9375 px against a 3404.0 threshold; P70 gives 0.9375 px against the pipe entry `≤ 3404.99`. This table uses the latter.
- 第 1 房的差距在不同紀錄中為 2.1250 px 或 2.1875 px，差別來自比較的取樣點。
  Room 1 is listed as 2.1250 px or 2.1875 px in different logs, depending on the sampling point compared.

## 補充實測：P71 盲跑與 §30 6502 機器碼封頂 / P71 Blind Exploration & §30 6502 Machine-Code Ceiling

2026-12-30 的兩項補充證據。結論不變：P68 仍是 17,685 幀（4:54.265），沒有找到更快的合法路線。

Two follow-up checks on 2026-12-30. The conclusion is unchanged: P68 remains 17,685 frames (4:54.265); no faster legal route was found.

### P71：14,662,330 幀無偏第一性原理探索 / 14,662,330-frame unbiased first-principles exploration

- 自寫的 C 語言 Nestopia 探索器，8 核心、34 組平行任務，全程不查網路。覆蓋 1-1、1-2、4-1、4-2、8-1、8-3，以及 8-4 全部五個房間。
- 結果：**0 次超速異常**。
- 探索過程中獨立撞出 SMB1 的卡牆／水管向右彈出（每幀約 `+1 px`）。實測這個彈出會把水平速度 `vx` 清成 0，彈出當幀的淨位移約 `1.0 px/f`，低於跑步上限 `2.5 px/f` 與游泳上限 `1.5 px/f`，所以換不到進度。
- 8-4 第 1 房 → 第 2 房的完整 2KB RAM 殘留稽核：所有水平物理／速度位元組在過房後都逐位元歸零。
- P68 在加速完成之後，第 1 房、第 4 房（654 幀）、第 5 房（236 幀）都是 **0 個停頓幀**。

- A custom C Nestopia runner, 8 cores, 34 parallel tasks, and no web search. Coverage: 1-1, 1-2, 4-1, 4-2, 8-1, 8-3, and all five rooms of 8-4.
- Result: **0 overspeed anomalies**.
- The search independently rediscovered the SMB1 wall/pipe rightward eject (about `+1 px` in that frame). The eject zeroes horizontal velocity `vx`; the net movement on that frame is about `1.0 px/f`, below the `2.5 px/f` run cap and the `1.5 px/f` swim cap, so it buys no progress.
- A full 2KB RAM carryover audit from 8-4 room 1 to room 2 found every horizontal physics/velocity byte bit-for-bit zeroed after the transition.
- After acceleration, P68 has **0 stall frames** in room 1, room 4 (654 frames) and room 5 (236 frames).

### §30：日版 `smb1_jp.nes` 的 6502 反組譯 / Direct 6502 disassembly of Japanese FC `smb1_jp.nes`

- **跨房初始化**：`InitializeArea`（`$8FE1`）清零 `$0000–$074B` 與 `$0780–$07A1`。留下來的位元組沒有任何一個會被水平物理讀取。
- **8-4 第 2 房（差 3 個次像素）**：對所有合法落點、以及每幀最大加速度（`$1A0`／`$1C8`／`$E4`）做精確 6502 算術上界。上限是按 Down 時 `2435.8125`、按 R+B 時 `2435.9375`，都**嚴格小於** `PipeDwnS`（`$DEE8`）要求的 `2436.0`。
- **8-4 第 5 房（差 11 個次像素）**：整份 ROM 裡唯一檢查斧頭（`CMP #$C5`）的地方是 `ChkFootMTile`（`$DD26`），而且要求 `vy >= 0` 且 `x >= 4804`。目前可達的最大值是 `4803.3125`。
- **8-4 第 3 房**：`MovePiranhaPlant` 只在 `FrameCounter` 為奇數時移動，行為是確定的，沒有可壓縮的亂數。
- **8-4 第 4 房**：讀取 `$0704` 的地方都沒有水平推力；水平水管入口被鎖在 `x & $0F = 3`，進管計時固定 52 幀。

- **Room transitions**: `InitializeArea` (`$8FE1`) zeroes `$0000–$074B` and `$0780–$07A1`. No surviving byte is read by the horizontal physics.
- **8-4 room 2 (3 subpixels short)**: an exact 6502 arithmetic upper bound over all legal landings and the maximum per-frame acceleration (`$1A0` / `$1C8` / `$E4`) is `2435.8125` when holding Down and `2435.9375` when holding R+B, both **strictly below** the `2436.0` required by `PipeDwnS` (`$DEE8`).
- **8-4 room 5 (11 subpixels short)**: the only axe check (`CMP #$C5`) in the entire ROM is `ChkFootMTile` (`$DD26`), which requires `vy >= 0` and `x >= 4804`. The maximum reachable position is `4803.3125`.
- **8-4 room 3**: `MovePiranhaPlant` moves only on odd `FrameCounter` values and is deterministic.
- **8-4 room 4**: reads of `$0704` apply no horizontal push; the horizontal pipe entry is hard-locked at `x & $0F = 3`, with a fixed 52-frame entry.
