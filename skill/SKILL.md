---
name: smb1-any-percent-speedrun-techniques
description: Techniques, engine facts, disproven ideas and a verification methodology for Super Mario Bros. (1985, Japanese Famicom) Any% speedruns under human rules (controller 1 only, no L+R or U+D, cold boot, no save states). Use when planning, optimizing, testing or verifying an SMB1 Any% route, analysing framerules and subpixel margins, or checking whether a proposed time save is legal and real.
---

# SMB1 Any% speedrun techniques (human rules)

Scope: *Super Mario Bros.* (1985), Japanese Famicom release, NTSC 60.0988138974405 fps.
Reference result: 17,685 frames = 4:54.265 gameplay time, which ties the known RTA-rules TAS and is 2 frames faster than the human world record of 17,687 frames (4:54.299).

## 0. Rules assumed by this skill

- Controller port 1 only.
- Never press Left+Right together, never press Up+Down together.
- Every input must be pressable by a human hand (no memory edits, no Game Genie, no second controller).
- Start from a cold boot. No save states or resets during the run.
- No deaths. Gameplay (GP) time = first controllable frame of 1-1 → touching the axe in 8-4.
- ACE (arbitrary code execution) routes are a different category and out of scope: the published ones use L+R/U+D or controller 2.

Any claim of a faster time must be re-checked against these rules before it is accepted.

## 1. Timing model

- **Framerule (FR) = 21 frames ≈ 0.3494 s.** In stages 1-1 through 8-3 the end-of-stage sequence (flagpole / pipe / warp-zone transition) is gated by `IntervalTimerControl ($077F)`, which cycles every 21 frames. Saving 1–20 frames inside such a stage usually changes nothing; the stage only gets faster when a whole framerule is crossed (−21f).
- **8-4 is the only stage without framerule quantisation.** Each frame saved in an 8-4 room is a frame saved in the final time. This is why the last frames of a record chase are fought in 8-4.
- Measure a stage's framerule margin ("slack" = frames you could still lose without dropping a framerule; "shortfall" = 21 − slack = frames you must still save to reach the earlier framerule). Flagpole stages: read `$077F` when `StarFlagTaskControl ($0746) == 4`. Pipe stages (1-2, 4-2): read `$077F` when `ScreenTimer ($07A0)` is written to 7.
- Measured shortfalls to the next earlier framerule on the reference run (no L+R): 1-1 5f, 1-2 11f, 4-1 12f, 4-2 16f, 8-1 19f, 8-2 19f, 8-3 8f. Even the TAS that allows L+R sits in the same framerule in all seven stages.

## 2. Title-screen START delay and the PRNG

- The enemy/cannon PRNG (`PseudoRandomBitReg $07A7..$07AD`) advances every frame, including on the title screen. The framerule counter `$077F` also runs on the title screen and is **not** reset by START.
- Because the transition timers only tick when `$077F` wraps, START delays fall into 21-frame buckets. With the baseline of pressing START on boot frame 45: delays D = 0..16 all give the same 1-1 start; from D = 17 the 1-1 controllable frame moves in steps of 21 frames. Choosing D = 21k keeps the framerule phase and `FrameCounter ($09)` identical while advancing the PRNG by 21k steps.
- Result: a title-screen wait costs **0 GP frames** and lets you pick the enemy/cannon pattern of later stages. This unlocked the 8-2 cannon pattern needed for 2,143f.
- The demo starts if START is not pressed for a long time (demo begins around D = 466); during the demo START only returns to the title.
- Pressing START as early as possible (boot frame 40 in the reference setup) is also a valid PRNG choice. In the reference run it produced an 8-4 room 3 without the flying Cheep-Cheep that blocked the 369f route under the long title wait.
- Always re-check downstream stages after changing the START timing: a PRNG change can move Hammer Bros, Cheep-Cheeps or Bowser.

## 3. Flagpole techniques

Flagpole stages: 1-1, 4-1, 8-1, 8-2, 8-3.

- **Flagpole glitch / True FPG.** If Mario grabs the flagpole at `Player_Y >= $A2` (162), the slide is skipped and the end sequence starts immediately. A *True FPG* grabs at y = 162..164: Mario is pushed up onto the top of the block (`y & $0F < 5`), skips the slide (about 36 frames saved) and still walks into the castle. Used in 1-1, 4-1, 8-1 and 8-3 of the reference run.
- **True BBG (bottom bounce glitch).** Grab at y = 165..175 with high horizontal speed (vx = 40) within one frame of a stomp: the horizontal collision pushes Mario left and clears collision bit 0, so the walk-to-castle animation is skipped as well (about 135–142 frames saved versus a normal finish in the measured case). Used in 8-2.
- **Full-speed FPG.** Jump for the flagpole from the top step of the end staircase at full running speed instead of braking to set up the grab; saves several frames when the subpixel alignment works.
- **Fireworks.** After the flag, fireworks play if the last digit of the timer is 1, 3 or 6 (`GameTimerFireworks`). The timer stops on the frame the flag is touched, so grab height does not change the fireworks. In 8-3 the timer = 243 window (3 fireworks, +63f) is a dead zone; avoiding it needs the flag by df ≤ 1367, which is 3.20f (8.00 px) beyond the full-speed lower bound.

## 4. 8-2: cannon, Bullet Bill and Buzzy Beetle

- 8-2's fast finish is a True BBG set up by stomping a cannonball / Bullet Bill next to the flagpole base.
- **Cannon 3 firing window:** the cannon at x = 3056 fires a usable shot only while Mario is roughly at 3097 ≤ x ≤ ~3168 (at least 40 px right of the cannon, and the cannon not yet scrolled off the left edge).
- Cannon and enemy-slot behaviour depends on the PRNG, so the title-screen START delay (section 2) decides whether the needed shot exists at the right frame.
- Stomps are only evaluated on even `FrameCounter ($09)` frames. Stomping a cannonball forces `Player_Y_Speed = $FC` (−4), which sets the height at which Mario meets the flagpole.
- The terminal falling speed locks the vertical subpixel; the height at which Mario reaches terminal velocity (`y mod 4`) decides the stomp height. Adjust the run-up and the small ground jump before the stomp to change it.
- Mid-stage: land on the left lip of the 4-block pipe (x ≈ 2489, y = 112) and jump again to clear the Piranha Plant instead of hitting the pipe wall (a wall hit cost about 53 frames).

## 5. Movement physics

- Maximum horizontal speed: running vx = 40 (2.5 px/frame); walking vx = 24; underwater swimming vx = 24, underwater walking vx = 16.
- **Reverse air acceleration (0xD0).** In the air, if Mario faces the opposite direction to the held direction, acceleration is 0xD0 (208/256) instead of 0x98 (152/256), about 37% stronger. Setup when moving right: 1 frame of L+B (turn to face left) → 1 frame of A alone (jump while still facing left) → hold R(+B). Mirror it when moving left.
- **2HOP (double reverse-accel short hop).** On a pipe-top start, after the usual opening hop (`LB, B, RBA`), add a second 1-frame reverse-accel short hop just before running off the ledge (`L`, then `RBA`). It re-triggers 0xD0 in the air and reaches vx = 40 sooner. In 8-4 room 5 it turned 282f into 281f; later searches found openings up to +1.25 px faster than the TAS opening in room 2 and +0.3125 px in room 5.
- **Short hops.** Tap A briefly instead of holding it when a full jump is not needed; less airtime and earlier landings. Prefer short hops unless height is required.
- **Subspeed freeze.** Releasing the direction in the air keeps the horizontal subspeed (`$0705`) from accumulating, which lets you tune subpixel position. On the ground, Down+Right behaves like no direction for small Mario. In 8-4 room 2 this gained +0.3750 px and cut the gap from 0.5625 px to 0.1875 px.
- **Wall ejection.** Hitting a wall pushes Mario back 1.0 px. To stay embedded for a wall jump on a given frame, the position before ejection must be at least 1.0 px past the wall boundary.
- Small Mario cannot crouch (`$0714` stays 0), so crouch slides and crouch jumps do not apply.

## 6. 8-4 techniques

### Room 2
- Pipe-top 2HOP opening, full speed to the wall, wall jump up the side of the exit pipe, then drop into it.
- Best known legal margin: 0.1875 px short of entering one frame earlier (after subspeed freeze).

### Room 3
- The Piranha Plant at x = 3400 forces a minimum jump height and fixes the landing frame.
- **B release + R-only landing clamp.** Releasing B in the air clears the running state; landing on a frame holding only R triggers the walking-speed clamp, dropping vx from about 35 to 24 in one frame, which makes the skid-turnaround start earlier.
- Turn around on the ground first, then jump right for one frame so the camera reaches scroll x = 3345 in the air and loads the room-4 warp pointer (`$0750 = 2`). Without it, entering the pipe at x = 3392 loops back.
- Then a ~20-frame 0xD0 reverse-accel hop to the left, a short left jump onto the pipe top, and Down to enter. Reference: 369f.
- Flying Cheep-Cheeps in this room depend on the PRNG; a Cheep-Cheep on the return arc costs the frame.

### Room 4 (water)
- Stay swimming (vx = 24) rather than touching the floor (vx = 16). Delaying the last two swim (A) presses by 1 frame each kept Mario afloat at vx = 24 on the frame before the side pipe, entering one frame earlier: 874f → 873f.
- Underwater physics does not apply 0xD0 reverse acceleration.

### Room 5 (Bowser)
- Room entry is fixed: `InitializeArea` clears speed and subpixels, and the pipe-exit animation ignores input, so Mario always starts at x = 4152.00, vx = 0.
- The axe is detected only by the right foot (`x + 12` inside the axe tile column 4816..4831) while falling or standing, i.e. **x ≥ 4804.0**. Jumping or touching with the head or side cannot trigger it earlier.
- Best known legal margin: 0.6875 px short of the axe one frame earlier.

## 7. Subpixel and engine facts

- Positions are stored as pixels plus a subpixel byte (1/256 px). Many "almost" saves are decided by fractions of a pixel.
- **`InitializeArea` zeroes subpixels and speeds on room entry.** It clears `$0000..$074B` (except the stack) and the timers `$0780..$07A1`, so `Player_X_Speed`, subpixel move force (`$0400`) and subspeed (`$0705`) are reset. Nothing can be carried from one room to the next.
- Pipe transitions have fixed lengths: vertical pipes set `ChangeAreaTimer = $30` (48f); the horizontal side pipe counts `$34` (52f) down to 0. They do not depend on position.
- Stomping an enemy sets vertical speed only (−3 or −4) and never increases horizontal speed. A stomp bounce lifts Mario only about 8–12 px.
- Hitting a ceiling is handled as a vertical collision only; it never produces a horizontal push.
- The camera scroll follows Mario's integer x movement 1:1; it cannot be "pumped" faster than Mario moves.
- No lag frames occurred during gameplay in the reference run (`FrameCounter $09` paused only during the first 7 boot frames).

## 8. Pause

- A pause is started with START: `GamePauseTimer` is set to 43, counts down, START must be released, then START again resumes. The shortest pause cycle is **45 frozen frames**.
- While paused, the PRNG keeps advancing, but the framerule counter, the game timer control, the frame counter, Mario and enemies are frozen.
- Because the frozen frames are real time, pausing costs at least +45f of GP. It is **strictly worse than a title-screen wait**, which changes the PRNG at 0 GP cost. (An early note that pausing was free was wrong and was corrected by reading the pause routine.)

## 9. Disproven ideas (with numbers)

| Idea | Result |
|---|---|
| Get Big Mario, then take damage for invincibility to pass the room 3 Piranha Plant | Growing freezes 59f (measured; one test log says ~64f) and the shrink animation takes 55f. Growth freezes the framerule clock, so it cannot be hidden in slack. Net loss ≥ +74f. |
| Ceiling / hidden-block clips for a horizontal boost | 142 ceiling hits in room 5 and 58 hidden-block hits in room 2: +0.0000 px. |
| Carry position/subpixels across rooms | All five 8-4 room entries have `$0400 = 0`, `$0705 = 0`, vx = 0. |
| Scroll pumping in room 3 | The loop flag can be triggered 6 px earlier by moving back, but scroll is 1:1 with x, so moving back costs more than it saves. |
| Enemy springboards (stomp / shell) | Stomp bounce is vertical only (vy = −3/−4); shells do not raise Mario's vx. 14 of 150 PRNG setups stomped the flying Cheep-Cheep in room 3, still too low to reach the pipe top. |
| 8-3 fireworks dead zone | Even at vx = 40 from df = 50, the flag is reached at df ≈ 1370.20, 3.20f (8.00 px) too late; the timer subcounter resets to 24 on stage entry, so changing START timing does not help. |
| 4-2 wall clip / bonus room | Going past the wall shifts the camera (cam = 1219 > 1216) into the bonus room. Top-clip scans (510 small-Mario attempts) still leave 10–13f short without L+R. |
| Alternative pipes / loop skips in 8-4 | Other pipes are loop traps or cannot be reached with the needed scroll. |
| Starman speed boost | Starman does not raise maximum horizontal speed (still vx = 40). |
| Pause to change RNG for free | Pause costs ≥ 45f (section 8). |
| Mid-air camera trigger in room 3 | 37 mid-air triggers found, but air braking is weaker than ground skidding; no gain. |

## 10. Methodology

1. **Cold-boot record + independent verify.** Produce the official run from power-on, then repeat it from power-on in a separate process. All reported fields (GP, splits, room times, entry PRNG, deaths, illegal inputs) must match exactly.
2. **Hash everything.** Record SHA256 of the ROM, the input movie/recipes, the result JSON and the video. Verify the hashes before publishing.
3. **Legality audit.** Count frames with L+R, U+D, controller-2 input and non-controller bits; confirm no save-state load/save in the run script; confirm 0 deaths and Small Mario.
4. **Single-variable perturbation.** Change one input (one press, one frame earlier/later) and compare against the baseline; keep a hashed baseline so every comparison is against the same run.
5. **Diff against a TAS.** Replay a reference TAS input file in the same emulator, align the timing, and compare per stage and per room. Differences of 1 frame point directly at the inputs to study. Credit the TAS author.
6. **Measure margins in pixels.** For each stage/room compute how far the run is from the next threshold in pixels and subpixels, not just frames. A route that gains 1.25 px can still be 0.19 px short.
7. **Confirm with the disassembly.** When a trick seems to work, check the relevant 6502 routine (collision, pipe entry, area initialisation, pause) and re-test in the emulator.
8. **Log failures.** Record disproven ideas with their numbers so they are not retried blindly.
