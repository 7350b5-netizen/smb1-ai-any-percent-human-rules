# AI 以人類規則跑出《超級瑪利歐兄弟》Any% 4:54.265：打破人類世界紀錄 2 幀，追平已知理論極限

# AI Super Mario Bros. Any% in 4:54.265 under human rules: 2 frames faster than the human world record, tying the known theoretical limit

> **沒有作弊，沒有超能力，只是不犯錯。理論上，人類只要照著按、完全不失誤，也能跑出一樣的成績。**
>
> **No cheating, no superpowers, just no mistakes. In theory, a human who follows these inputs without a single error could achieve the same result.**

---

## 遊戲版本 / Game version

| 項目 / Item | 內容 / Value |
|---|---|
| 遊戲 / Game | **Super Mario Bros. (超級瑪利歐兄弟, 1985)** |
| 版本 / Release | **日本 Famicom（FC，紅白機）日版 / Japanese Famicom (FC) release** |
| ROM SHA256 | `f61548fdf1670cffefcc4f0b7bdcdd9eaba0c226e3b74f8666071496988248de` |
| 規格 / Timing | NTSC，**60.0988138974405 fps**（所有時間 = 幀數 ÷ 60.0988138974405） |
| 模擬器 / Emulator | **libretro Nestopia**（Nestopia 1.53.0，Linux x86_64 版 `nestopia_libretro.so`） |
| ROM 是否附上 / ROM included | **否 / No.** 請自備合法取得的 ROM / supply your own legally obtained ROM |

- 日版是 SMB1 速通的標準版本，Niftski 的人類世界紀錄也是在日版上跑出來的。/ The Japanese release is the standard version for SMB1 speedrunning; Niftski's human world record was also set on it.
- 檢查你的 ROM / Check your ROM:
  - Windows PowerShell: `Get-FileHash .\smb1_jp.nes -Algorithm SHA256`
  - macOS / Linux: `shasum -a 256 smb1_jp.nes` or `sha256sum smb1_jp.nes`
  - 雜湊不同就代表版本或檔案不同，本專案的按鍵紀錄無法同步重播。/ A different hash means a different version or dump, and the input movie will desync.

---

## 繁體中文

### 影片

觀看 Grok Bot 的這趟速通：

- [YouTube 完整解析（英文字幕）](https://youtu.be/ToWSFqoyBZ4)
- [YouTube 中文短片](https://youtube.com/shorts/Nui8po4exC0)
- [X 上的英文短片](https://x.com/WuHungRue/status/2138634108318478539)

這是 Grok Bot 在模擬器上完成的速通，所有按鍵都是人手按得出來的；未提交至排行榜。

### 結果

| 項目 | 幀數 | 時間 (GP) |
|---|---:|---:|
| **本專案 AI 跑法（P68，2026-12-30）** | **17,685** | **4:54.265** |
| Maru 的 RTA 規則 TAS（無 L+R） | 17,685 | 4:54.265 |
| Niftski 人類世界紀錄（2026-10-31） | 17,687 | 4:54.299 |

- 比人類世界紀錄快 **2 幀（0.033 秒）**，與 Maru 在 RTA（人類）規則下做出的 TAS 完全相同。
- GP（Gameplay）計時：從 1-1 瑪利歐第一次可以操作，到 8-4 碰到斧頭。RTA（從按下 START 到斧頭）為 17,840 幀 = 4:56.844。
- 第一次超越世界紀錄的是 P67：17,686 幀（4:54.282），快 1 幀。

### 請先看：誠實聲明

1. **這是 AI 在模擬器上跑出來的**，按鍵精準到每一幀，但每一個按鍵都是人手按得出來的。它不是真人在實機上的成績，**不能登上人類排行榜**。
2. **8-2 和 8-4 第三房的操作是從 Maru 的 RTA 規則 TAS 學來的**（YouTube `giMUAlZvryI`）；8-4 第四房的改法，是把我們的跑法跟這份 TAS 逐幀比對後找出來的。其餘關卡與房間是我們自己的操作。
3. 4:54.265 是**目前已知**在人類規則下的極限，不是已被證明的絕對極限。我們逐關、逐房檢查過，並試了十幾種新點子，都沒有找到更快的合法路線；但未來若有人發現新技巧，仍有可能再快。
4. 很多按鍵必須精準到 1/60 秒，而且要連續很多次都不失手，所以比較準確的說法是「人類理論上做得到」，而不是「人人都做得到」。

### 規則（與人類規則相同或更嚴）

- 只使用 1 號手把。
- 不同時按左＋右，也不同時按上＋下。
- 冷開機開始，不使用存檔／讀檔，不重置。
- 0 死亡，全程小瑪利歐。
- 正式紀錄（record）與另一次獨立的冷開機複驗（verify）逐幀一致。

### 分段

| 關卡 / 房間 | 幀數 | 進入時 PRNG (`$07A7..$07AD`) |
|---|---:|---|
| 1-1 | 2,290 | `82c3c641cd4ed4` |
| 1-2 | 1,495 | `e720eeaf722cc8` |
| 4-1 | 2,603 | `42fe7b87707e9e` |
| 4-2 | 1,349 | `5d1fa59ad1e447` |
| 8-1 | 3,046 | `06e0ed2cf6af42` |
| 8-2（True BBG） | 2,143 | `0cb2abce990436` |
| 8-3（True FPG） | 2,101 | `3a6c18c0f17092` |
| 8-4 合計 | **2,658** | `b6ddb00b6b7dab` |
| — 8-4 第 1 房 | 695 | |
| — 8-4 第 2 房 | 440 | |
| — 8-4 第 3 房 | 369 | |
| — 8-4 第 4 房（水中） | 873 | |
| — 8-4 第 5 房（庫巴） | 281 | |
| **GP 合計** | **17,685** | **4:54.265** |

分段定義：旗桿關與水管關以「該關第一次可以操作」到「下一關第一次可以操作」計算；8-4 以碰到斧頭為終點。8-4 各房以該房第一次可以操作為起點。

### 進展（P53 → P68）

| 階段 | 幀數 | GP | 與人類 WR 相差 | 關鍵 |
|---|---:|---:|---:|---|
| P53（2026-12-29 晚） | 17,716 | 4:54.781 | +29f | 4-2、8-1 各省 1 個 Framerule（−42f） |
| P54 | 17,714 | 4:54.748 | +27f | 8-4 第 3 房 −1f、第 5 房 −1f（2HOP 開場） |
| P56 | 17,712 | 4:54.715 | +25f | 8-4 第 2 房 −1f、第 3 房 −1f |
| P64（2026-12-30） | 17,691 | 4:54.365 | +4f | 標題畫面延遲按 START，解開 8-2 的砲台亂數，8-2 達到 2,143f（−21f） |
| P65 | 17,689 | 4:54.332 | +2f | 8-4 第 1 房 697f → 695f |
| P66 | 17,687 | 4:54.299 | 0f | 追平世界紀錄：8-4 第 3 房 372f → 370f |
| P67 | 17,686 | 4:54.282 | **−1f** | **首次超越世界紀錄**：8-4 第 4 房 874f → 873f |
| **P68** | **17,685** | **4:54.265** | **−2f** | **追平 TAS**：提早按 START，讓 8-4 第 3 房避開飛魚，370f → 369f |
| P69–P70 | 17,685 | 4:54.265 | −2f | 繼續尋找更快路線，未找到合法的更快跑法 |

P55、P57–P63 是研究階段，沒有刷新正式紀錄。

### 補充證據：P71 盲跑與 §30 6502 封頂

2026-12-30 另外做了兩項檢查，都沒有找到更快的合法路線。細節見 [`docs/closest_misses.md`](docs/closest_misses.md)。

- **P71 盲跑 14,662,330 幀**：自寫 C 語言 Nestopia 探索器，8 核心、34 組平行任務，不查網路，覆蓋 1-1、1-2、4-1、4-2、8-1、8-3 與 8-4 全部五房。**0 次超速異常**。過程中獨立撞出卡牆／水管向右彈出（約 `+1 px`），但彈出會把 `vx` 清成 0，當幀淨位移約 `1.0 px/f`，低於跑步 `2.5 px/f` 與游泳 `1.5 px/f`。第 1 房到第 2 房的 2KB RAM 稽核顯示，水平物理與速度位元組全部逐位元歸零。P68 加速完成後，第 1 房、第 4 房（654 幀）與第 5 房（236 幀）都是 0 個停頓幀。
- **§30 直接反組譯日版 `smb1_jp.nes`**：`InitializeArea`（`$8FE1`）清零 `$0000–$074B` 與 `$0780–$07A1`，留下來的位元組不會被水平物理讀取。第 2 房在所有合法落點與最大加速度下，算術上限為 `2435.8125`（Down）／`2435.9375`（R+B），都小於進管所需的 `2436.0`。第 5 房唯一的斧頭判定在 `ChkFootMTile`（`$DD26`），要求 `vy >= 0` 且 `x >= 4804`，目前最大可達 `4803.3125`。第 3 房食人花只在奇數 `FrameCounter` 移動，行為確定；第 4 房讀取 `$0704` 不會水平推動，水平水管鎖在 `x & $0F = 3`，進管固定 52 幀。

### 內容

| 路徑 | 說明 |
|---|---|
| [`skill/SKILL.md`](skill/SKILL.md) | 可重複使用的「SMB1 Any% 速通技巧」技能：Framerule、旗桿技巧、8-4 各房技巧、次像素事實、已證偽的點子與研究方法 |
| [`inputs/`](inputs/) | P68 每一幀的按鍵紀錄（JSON 與 FM2）與播放說明 |
| [`tools/`](tools/) | 從冷開機重播並驗證按鍵紀錄的最小腳本 |
| [`verification/`](verification/) | 預期結果與重播輸出 |
| [`docs/closest_misses.md`](docs/closest_misses.md) | 各關、各房離再省 1 幀還差多少 |
| [`docs/timeline.md`](docs/timeline.md) | 從開始到 P68 的時間線 |
| [`docs/screenshots/`](docs/screenshots/) | P68 的關鍵截圖 |

完整通關影片（`any_percent_p68_best.mp4`，約 58 MB，SHA256 `d5ceab0568a357c50f08c8ce368866fa1b73138e73bc57ab8cddaf57c4cbfb7a`）不放在版本庫裡，之後會以 Release 附件提供。

### 自己驗證

```bash
pip install -r tools/requirements.txt
python3 tools/replay_verify.py --rom /path/to/your/smb1_jp.nes
```

成功時會印出 `VERIFIED: GP 17685f = 4:54.265 (NTSC), -2f vs human WR 17687f`。詳見 [`tools/README.md`](tools/README.md)。

### 致謝

- **Niftski**：人類世界紀錄 4:54.299 的保持者。這份紀錄是整個挑戰的標竿，我們研究了他的跑法來學習如何省時間。
- **Maru**：RTA 規則 TAS（4:54.265）的作者。8-2 與 8-4 第三房的操作來自這份 TAS，第四房的改法也是比對它找出來的。感謝他公開輸入檔。
- 專案發起人：Ray（吳閎叡）。

### 授權

- 程式（`tools/`）：MIT
- 文件、技能與按鍵紀錄（`README.md`、`skill/`、`docs/`、`inputs/`、`verification/`）：CC BY 4.0
- 遊戲本身的著作權屬於任天堂。本專案不包含 ROM。

---

## English

### Videos

Watch Grok Bot's speedrun:

- [Full breakdown on YouTube (English subtitles)](https://youtu.be/ToWSFqoyBZ4)
- [Chinese Short on YouTube](https://youtube.com/shorts/Nui8po4exC0)
- [English short video on X](https://x.com/WuHungRue/status/2138634108318478539)

This is an emulator run by Grok Bot using human-reproducible inputs. It is not a leaderboard submission.

### Result

| Run | Frames | Time (GP) |
|---|---:|---:|
| **This project's AI run (P68, 2026-12-30)** | **17,685** | **4:54.265** |
| Maru's RTA-rules TAS (no L+R) | 17,685 | 4:54.265 |
| Niftski's human world record (2026-10-31) | 17,687 | 4:54.299 |

- **2 frames (0.033 s) faster** than the human world record, and identical in frame count to Maru's TAS made under RTA (human) rules.
- Gameplay (GP) time runs from the first frame Mario can be controlled in 1-1 to touching the axe in 8-4. RTA time (first START press to the axe) is 17,840 frames = 4:56.844.
- The first run to beat the world record was P67: 17,686 frames (4:54.282), 1 frame faster.

### Please read first: honest caveats

1. **This is an AI run on an emulator.** The inputs are frame-perfect, but every input can be pressed by a human hand. It is not a human playing on real hardware and **is not eligible for human leaderboards**.
2. **The 8-2 and 8-4 room 3 inputs were learned from Maru's RTA-rules TAS** (YouTube `giMUAlZvryI`). The 8-4 room 4 fix was found by diffing our run against that TAS frame by frame. The other stages and rooms are our own inputs.
3. 4:54.265 is the **known** limit under human rules, not a proven absolute limit. We checked every stage and every 8-4 room and tried more than a dozen new ideas without finding a faster legal route, but a future discovery could still go faster.
4. Many inputs must be timed to 1/60 s, repeatedly and without error, so the accurate claim is "a human could theoretically reproduce this", not "anyone can do this".

### Rules (equal to or stricter than the human rules)

- Controller port 1 only.
- No simultaneous Left+Right and no simultaneous Up+Down.
- Cold boot; no save states, no resets.
- 0 deaths; Small Mario throughout.
- The official record pass and a separate cold-boot verify pass are frame-identical.

### Splits

| Stage / room | Frames | Entry PRNG (`$07A7..$07AD`) |
|---|---:|---|
| 1-1 | 2,290 | `82c3c641cd4ed4` |
| 1-2 | 1,495 | `e720eeaf722cc8` |
| 4-1 | 2,603 | `42fe7b87707e9e` |
| 4-2 | 1,349 | `5d1fa59ad1e447` |
| 8-1 | 3,046 | `06e0ed2cf6af42` |
| 8-2 (True BBG) | 2,143 | `0cb2abce990436` |
| 8-3 (True FPG) | 2,101 | `3a6c18c0f17092` |
| 8-4 total | **2,658** | `b6ddb00b6b7dab` |
| — 8-4 room 1 | 695 | |
| — 8-4 room 2 | 440 | |
| — 8-4 room 3 | 369 | |
| — 8-4 room 4 (water) | 873 | |
| — 8-4 room 5 (Bowser) | 281 | |
| **GP total** | **17,685** | **4:54.265** |

A stage split runs from the first controllable frame of that stage to the first controllable frame of the next stage; 8-4 ends when the axe is touched. 8-4 rooms start at the first controllable frame of each room.

### Progression (P53 → P68)

| Phase | Frames | GP | vs human WR | Key change |
|---|---:|---:|---:|---|
| P53 (evening of 2026-12-29) | 17,716 | 4:54.781 | +29f | One framerule saved in each of 4-2 and 8-1 (−42f) |
| P54 | 17,714 | 4:54.748 | +27f | 8-4 R3 −1f, R5 −1f (2HOP opening) |
| P56 | 17,712 | 4:54.715 | +25f | 8-4 R2 −1f, R3 −1f |
| P64 (2026-12-30) | 17,691 | 4:54.365 | +4f | Delayed title-screen START unlocked the 8-2 cannon RNG; 8-2 reached 2,143f (−21f) |
| P65 | 17,689 | 4:54.332 | +2f | 8-4 R1 697f → 695f |
| P66 | 17,687 | 4:54.299 | 0f | Tied the WR: 8-4 R3 372f → 370f |
| P67 | 17,686 | 4:54.282 | **−1f** | **First WR-beating run**: 8-4 R4 874f → 873f |
| **P68** | **17,685** | **4:54.265** | **−2f** | **Tied the TAS**: earliest START press let 8-4 R3 avoid a flying Cheep-Cheep, 370f → 369f |
| P69–P70 | 17,685 | 4:54.265 | −2f | Continued search; no faster legal route found |

P55 and P57–P63 were research phases that did not set a new official best.

### Follow-up evidence: P71 blind exploration and the §30 6502 ceiling

Two further checks on 2026-12-30 found no faster legal route. Details are in [`docs/closest_misses.md`](docs/closest_misses.md).

- **P71, 14,662,330 blind frames**: a custom C Nestopia runner, 8 cores, 34 parallel tasks, no web search, covering 1-1, 1-2, 4-1, 4-2, 8-1, 8-3 and all five rooms of 8-4. **0 overspeed anomalies**. The search independently rediscovered the wall/pipe rightward eject (about `+1 px`), but the eject zeroes `vx`; the net movement that frame is about `1.0 px/f`, below the `2.5 px/f` run cap and the `1.5 px/f` swim cap. A 2KB RAM carryover audit from room 1 to room 2 found every horizontal physics and velocity byte bit-for-bit zeroed. After acceleration, P68 has 0 stall frames in room 1, room 4 (654 frames) and room 5 (236 frames).
- **§30, direct 6502 disassembly of Japanese `smb1_jp.nes`**: `InitializeArea` (`$8FE1`) zeroes `$0000–$074B` and `$0780–$07A1`, and no surviving byte is read by the horizontal physics. In room 2, the arithmetic upper bound over all legal landings and maximum per-frame acceleration is `2435.8125` (Down) / `2435.9375` (R+B), both below the `2436.0` needed to enter the pipe. In room 5, the only axe check is `ChkFootMTile` (`$DD26`), requiring `vy >= 0` and `x >= 4804`; the maximum reachable position is `4803.3125`. In room 3, the Piranha Plant moves only on odd `FrameCounter` values and is deterministic. In room 4, reads of `$0704` apply no horizontal push, and the horizontal pipe is locked at `x & $0F = 3` with a fixed 52-frame entry.

### Contents

| Path | Description |
|---|---|
| [`skill/SKILL.md`](skill/SKILL.md) | Reusable "SMB1 Any% speedrun techniques" skill: framerules, flagpole tricks, 8-4 room techniques, subpixel facts, disproven ideas, methodology |
| [`inputs/`](inputs/) | P68 per-frame inputs (JSON and FM2) and playback notes |
| [`tools/`](tools/) | Minimal scripts that replay and verify the inputs from cold boot |
| [`verification/`](verification/) | Expected result and replay outputs |
| [`docs/closest_misses.md`](docs/closest_misses.md) | How far each stage and room is from saving one more frame |
| [`docs/timeline.md`](docs/timeline.md) | Timeline up to P68 |
| [`docs/screenshots/`](docs/screenshots/) | Key screenshots from P68 |

The full-run video (`any_percent_p68_best.mp4`, about 58 MB, SHA256 `d5ceab0568a357c50f08c8ce368866fa1b73138e73bc57ab8cddaf57c4cbfb7a`) is not stored in the repository; it is planned as a Release asset.

### Verify it yourself

```bash
pip install -r tools/requirements.txt
python3 tools/replay_verify.py --rom /path/to/your/smb1_jp.nes
```

On success it prints `VERIFIED: GP 17685f = 4:54.265 (NTSC), -2f vs human WR 17687f`. See [`tools/README.md`](tools/README.md).

### Credits

- **Niftski**, holder of the human world record of 4:54.299, the benchmark for this challenge. We studied his run to learn where time is saved.
- **Maru**, author of the RTA-rules TAS (4:54.265). The 8-2 and 8-4 room 3 inputs come from that TAS, and the room 4 fix was found by comparing against it. Thank you for publishing the input file.
- Project initiated by Ray (Wu Hung-Jui).

### License

- Code (`tools/`): MIT
- Documentation, skill and input logs (`README.md`, `skill/`, `docs/`, `inputs/`, `verification/`): CC BY 4.0
- The game itself is copyright Nintendo. No ROM is included.

---

## 徵求點子：歡迎挑戰 / Call for ideas

**我們公開徵求大家的意見和想法。** 覺得哪裡還能更快？請用這個格式提出（GitHub Issue 或影片留言都可以）：

> **在哪個位置，如果怎麼做，會更好？**
> 例：「8-4 第二房，如果在水管頂多跳一下，會不會更快？」

我們會在相同規則下（只用一號手把、不同時按左右或上下、冷開機、零死亡）親自實測，公開結果（差幾幀或幾像素），有意思的會做成影片回應並標註提案者。

**We welcome ideas.** Think something can be faster? Tell us in this format (GitHub Issue or video comment):

> **Where, and what if you did what — would it be faster?**
> e.g. "8-4 room 2: what if you hop once more on the pipe top?"

We will test it ourselves under the same rules (controller 1 only, no L+R / U+D, cold boot, no deaths), publish the result in frames or pixels, and credit the proposer if we make a video about it.
