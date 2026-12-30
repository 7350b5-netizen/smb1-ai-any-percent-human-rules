#!/usr/bin/env python3
"""Replay a per-frame input movie of Super Mario Bros. (JP) from cold boot and verify it.

The movie is a plain list of libretro joypad bitmasks for controller port 1, one per
emulated frame, starting at power-on (frame 0). See inputs/README.md for the formats.

Usage:
  python3 tools/replay_verify.py --rom /path/to/smb1_jp.nes
  python3 tools/replay_verify.py --rom smb1.nes --inputs inputs/p68_inputs.json --core /path/to/nestopia_libretro.so
  python3 tools/replay_verify.py --rom smb1.nes --video out/p68.mp4      # optional, needs ffmpeg

Exit code 0 = the replay matches the expected P68 result and passes the legality audit.
"""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from libretro_nes import (  # noqa: E402
    LibretroNES, VideoRecorder,
    BTN_LEFT, BTN_RIGHT, BTN_UP, BTN_DOWN,
)

ROM_SHA256 = "f61548fdf1670cffefcc4f0b7bdcdd9eaba0c226e3b74f8666071496988248de"
NTSC_FPS = 60.0988138974405
WR_FRAMES = 17687  # Niftski human WR, 4:54.299
STAGES_ORDER = ["1-1", "1-2", "4-1", "4-2", "8-1", "8-2", "8-3", "8-4"]
DEFAULT_CORE = "/usr/lib/x86_64-linux-gnu/libretro/nestopia_libretro.so"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_time(frames):
    sec = frames / NTSC_FPS
    m = int(sec // 60)
    return f"{m}:{sec - m * 60:06.3f}"


def load_inputs(path):
    """Return a list of libretro button masks (port 1), one per frame from power-on."""
    if path.lower().endswith(".fm2"):
        masks = []
        order = "RLDUTSBA"  # FM2 NES pad order
        bits = {"R": 1 << 7, "L": 1 << 6, "D": 1 << 5, "U": 1 << 4,
                "T": 1 << 3, "S": 1 << 2, "B": 1 << 0, "A": 1 << 8}
        with open(path, encoding="utf-8") as f:
            for line in f:
                if not line.startswith("|"):
                    continue
                parts = line.rstrip("\n").split("|")
                pad = parts[2]
                m = 0
                for ch, name in zip(pad, order):
                    if ch != ".":
                        m |= bits[name]
                masks.append(m)
        return masks
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data["inputs"]
    return [int(x) for x in data]


def read_state(ram):
    world = int(ram[0x075F]) + 1
    level = int(ram[0x075C]) + 1
    return {
        "stage": f"{world}-{level}",
        "area_type": int(ram[0x074E]),
        "x": int(ram[0x006D]) * 256 + int(ram[0x0086]),
        "y": int(ram[0x00CE]),
        "p_state": int(ram[0x000E]),
        "game_mode": int(ram[0x0770]),
        "powerup": int(ram[0x0756]),
        "oper_mode_task": int(ram[0x0772]),
        "lives_page": int(ram[0x00B5]),
        "enemies": [int(ram[0x0016 + i]) for i in range(6) if ram[0x000F + i]],
        "prng": bytes(ram[0x07A7:0x07AE]).hex(),
    }


def replay(rom, inputs, core, video=None, screenshots=None, tail=0):
    nes = LibretroNES(rom, core_path=core)
    rec = VideoRecorder(video, fps=60, scale=3) if video else None
    splits, split_prng, r84, deaths = {}, {}, {}, []
    ctrl_start = None
    prev_stage = None
    in_death = False
    bowser = False
    axe = None
    post_axe = 0
    il_lr = il_ud = 0
    max_pw = 0
    start_presses = []
    ram_trace = hashlib.sha256()

    total = len(inputs) + tail
    for f in range(total):
        ram = nes.read_ram()
        st = read_state(ram)
        ram_trace.update(ram)
        if st["powerup"] > max_pw:
            max_pw = st["powerup"]

        if bowser and st["stage"] == "8-4" and st["p_state"] not in (6, 11):
            if st["game_mode"] == 2 or (st["area_type"] == 3 and st["x"] >= 700 and st["p_state"] != 8):
                if axe is None:
                    axe = f
                    if screenshots:
                        nes.save_screenshot(os.path.join(screenshots, "axe_8-4.png"), scale=3)
                post_axe += 1
                if tail == 0 or post_axe >= tail:
                    break

        if st["game_mode"] == 1 and st["oper_mode_task"] == 3 and st["p_state"] == 8:
            if ctrl_start is None:
                ctrl_start = f
            stg = st["stage"]
            if stg != prev_stage:
                if stg not in splits:
                    splits[stg] = f
                    split_prng[stg] = st["prng"]
                prev_stage = stg
            if stg == "8-4":
                if st["area_type"] == 3 and st["x"] <= 60 and "R1" not in r84:
                    r84["R1"] = f
                elif st["area_type"] == 3 and st["x"] == 1848 and st["y"] == 144 and "R2" not in r84:
                    r84["R2"] = f
                elif st["area_type"] == 3 and st["x"] == 3128 and st["y"] == 144 and "R3" not in r84:
                    r84["R3"] = f
                elif st["area_type"] == 0 and "R4" not in r84:
                    r84["R4"] = f
                elif st["area_type"] == 3 and "R4" in r84 and "R5" not in r84:
                    r84["R5"] = f
                if 0x2D in st["enemies"]:
                    bowser = True
            in_death = False
        else:
            is_dead = st["p_state"] in (6, 11) or (st["game_mode"] == 1 and st["lives_page"] >= 2)
            if is_dead and not in_death and ctrl_start and (f - ctrl_start) > 30:
                in_death = True
                deaths.append({"stage": st["stage"], "gp_frame": f - ctrl_start, "x": st["x"], "y": st["y"]})

        btn = inputs[f] if f < len(inputs) else 0
        if btn & 0x08:
            start_presses.append(f)
        if (btn & BTN_LEFT) and (btn & BTN_RIGHT):
            il_lr += 1
        if (btn & BTN_UP) and (btn & BTN_DOWN):
            il_ud += 1
        frame = nes.step(btn)
        if rec:
            rec.write(frame)

    if rec:
        rec.close()
    nes.close()

    gp = (axe - ctrl_start) if (axe is not None and ctrl_start is not None) else None
    stage_durs = {}
    for i, s in enumerate(STAGES_ORDER):
        if s in splits:
            nxt = splits.get(STAGES_ORDER[i + 1]) if i + 1 < len(STAGES_ORDER) else axe
            stage_durs[s] = (nxt - splits[s]) if nxt is not None else None
    r84_durs = {}
    rooms = ["R1", "R2", "R3", "R4", "R5"]
    for i, k in enumerate(rooms):
        if k in r84:
            nxt = r84.get(rooms[i + 1]) if i + 1 < len(rooms) else axe
            r84_durs[k] = (nxt - r84[k]) if nxt is not None else None

    first_start = start_presses[0] if start_presses else None
    return {
        "cleared": axe is not None,
        "gp": gp,
        "gp_time": fmt_time(gp) if gp else None,
        "rta": (axe - first_start) if (axe is not None and first_start is not None) else None,
        "rta_time": fmt_time(axe - first_start) if (axe is not None and first_start is not None) else None,
        "first_start_press_frame": first_start,
        "ctrl_start": ctrl_start,
        "axe_frame": axe,
        "gap_vs_human_wr_frames": (gp - WR_FRAMES) if gp else None,
        "deaths": deaths,
        "illegal_lr": il_lr,
        "illegal_ud": il_ud,
        "max_powerup": max_pw,
        "stage_durs": stage_durs,
        "split_prng": split_prng,
        "r84_durs": r84_durs,
        "ram_trace_sha256": ram_trace.hexdigest(),
        "input_frames": len(inputs),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rom", required=True, help="path to your legally obtained SMB1 (JP) ROM")
    ap.add_argument("--inputs", default=os.path.join(ROOT, "inputs", "p68_inputs.json"))
    ap.add_argument("--expected", default=os.path.join(ROOT, "verification", "p68_expected.json"))
    ap.add_argument("--core", default=os.environ.get("NESTOPIA_CORE", DEFAULT_CORE))
    ap.add_argument("--out", default=None, help="write the replay result JSON here")
    ap.add_argument("--video", default=None, help="optional MP4 output (requires ffmpeg)")
    ap.add_argument("--screenshots", default=None, help="optional directory for the axe screenshot")
    ap.add_argument("--allow-rom-mismatch", action="store_true")
    args = ap.parse_args()

    rom_hash = sha256_file(args.rom)
    if rom_hash != ROM_SHA256:
        msg = f"ROM SHA256 mismatch: {rom_hash} (expected {ROM_SHA256})"
        if not args.allow_rom_mismatch:
            print(msg, file=sys.stderr)
            return 2
        print("WARNING: " + msg, file=sys.stderr)

    inputs = load_inputs(args.inputs)
    # The movie ends on the last frame before the axe is registered; run a few neutral
    # frames afterwards (or the ending sequence when recording video) so the axe can be observed.
    tail = 500 if args.video else 8
    res = replay(args.rom, inputs, args.core, video=args.video, screenshots=args.screenshots, tail=tail)
    res["rom_sha256"] = rom_hash
    res["inputs_sha256"] = sha256_file(args.inputs)

    ok = True
    problems = []
    if os.path.exists(args.expected):
        exp = json.load(open(args.expected, encoding="utf-8"))
        for k in ["cleared", "gp", "rta", "ctrl_start", "first_start_press_frame",
                  "deaths", "illegal_lr", "illegal_ud", "max_powerup",
                  "stage_durs", "split_prng", "r84_durs"]:
            if k in exp and res.get(k) != exp[k]:
                ok = False
                problems.append(f"{k}: got {res.get(k)!r}, expected {exp[k]!r}")
    if not res["cleared"]:
        ok = False
        problems.append("run did not reach the axe")
    if res["illegal_lr"] or res["illegal_ud"] or res["deaths"]:
        ok = False
        problems.append("legality audit failed")

    res["verified"] = ok
    print(json.dumps(res, indent=2))
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2)
    if ok:
        print(f"VERIFIED: GP {res['gp']}f = {res['gp_time']} (NTSC), "
              f"{res['gap_vs_human_wr_frames']:+d}f vs human WR {WR_FRAMES}f", file=sys.stderr)
        return 0
    print("MISMATCH:\n  " + "\n  ".join(problems), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
