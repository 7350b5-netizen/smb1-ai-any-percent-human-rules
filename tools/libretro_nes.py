import ctypes
import os
import subprocess
import numpy as np
from PIL import Image

# Libretro constants
RETRO_ENVIRONMENT_SET_PIXEL_FORMAT = 10
RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY = 9
RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY = 31
RETRO_ENVIRONMENT_GET_CAN_DUPE = 3
RETRO_ENVIRONMENT_GET_VARIABLE = 15
RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE = 17
RETRO_ENVIRONMENT_SET_VARIABLES = 16
RETRO_ENVIRONMENT_GET_LOG_INTERFACE = 27
RETRO_ENVIRONMENT_SET_INPUT_DESCRIPTORS = 11
RETRO_ENVIRONMENT_SET_CONTROLLER_INFO = 35
RETRO_ENVIRONMENT_GET_RUMBLE_INTERFACE = 23

RETRO_PIXEL_FORMAT_0RGB1555 = 0
RETRO_PIXEL_FORMAT_XRGB8888 = 1
RETRO_PIXEL_FORMAT_RGB565 = 2

RETRO_DEVICE_JOYPAD = 1
RETRO_DEVICE_ID_JOYPAD_B = 0
RETRO_DEVICE_ID_JOYPAD_Y = 1
RETRO_DEVICE_ID_JOYPAD_SELECT = 2
RETRO_DEVICE_ID_JOYPAD_START = 3
RETRO_DEVICE_ID_JOYPAD_UP = 4
RETRO_DEVICE_ID_JOYPAD_DOWN = 5
RETRO_DEVICE_ID_JOYPAD_LEFT = 6
RETRO_DEVICE_ID_JOYPAD_RIGHT = 7
RETRO_DEVICE_ID_JOYPAD_A = 8

RETRO_MEMORY_SYSTEM_RAM = 2

# Button bitmasks for convenience
BTN_B      = 1 << RETRO_DEVICE_ID_JOYPAD_B
BTN_SELECT = 1 << RETRO_DEVICE_ID_JOYPAD_SELECT
BTN_START  = 1 << RETRO_DEVICE_ID_JOYPAD_START
BTN_UP     = 1 << RETRO_DEVICE_ID_JOYPAD_UP
BTN_DOWN   = 1 << RETRO_DEVICE_ID_JOYPAD_DOWN
BTN_LEFT   = 1 << RETRO_DEVICE_ID_JOYPAD_LEFT
BTN_RIGHT  = 1 << RETRO_DEVICE_ID_JOYPAD_RIGHT
BTN_A      = 1 << RETRO_DEVICE_ID_JOYPAD_A


class RetroGameInfo(ctypes.Structure):
    _fields_ = [
        ("path", ctypes.c_char_p),
        ("data", ctypes.c_void_p),
        ("size", ctypes.c_size_t),
        ("meta", ctypes.c_char_p),
    ]


ENV_CB = ctypes.CFUNCTYPE(ctypes.c_bool, ctypes.c_uint, ctypes.c_void_p)
VIDEO_CB = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_uint, ctypes.c_uint, ctypes.c_size_t)
AUDIO_SAMPLE_CB = ctypes.CFUNCTYPE(None, ctypes.c_int16, ctypes.c_int16)
AUDIO_BATCH_CB = ctypes.CFUNCTYPE(ctypes.c_size_t, ctypes.POINTER(ctypes.c_int16), ctypes.c_size_t)
INPUT_POLL_CB = ctypes.CFUNCTYPE(None)
INPUT_STATE_CB = ctypes.CFUNCTYPE(ctypes.c_int16, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint)


class LibretroNES:
    def __init__(self, rom_path, core_path="/usr/lib/x86_64-linux-gnu/libretro/nestopia_libretro.so"):
        self.core_path = core_path
        self.rom_path = os.path.abspath(rom_path)
        self.pixel_format = RETRO_PIXEL_FORMAT_0RGB1555
        self.last_frame = None  # numpy uint8 (H, W, 3) RGB
        self.buttons = 0
        self.frame_count = 0
        self._sys_dir = os.path.dirname(self.rom_path).encode("utf-8")
        self._save_dir = os.path.dirname(self.rom_path).encode("utf-8")

        self.lib = ctypes.CDLL(core_path)
        self._setup_signatures()

        # Keep references to callbacks so GC doesn't collect them
        self._cb_env = ENV_CB(self._on_env)
        self._cb_video = VIDEO_CB(self._on_video)
        self._cb_audio = AUDIO_SAMPLE_CB(self._on_audio)
        self._cb_audio_batch = AUDIO_BATCH_CB(self._on_audio_batch)
        self._cb_input_poll = INPUT_POLL_CB(self._on_input_poll)
        self._cb_input_state = INPUT_STATE_CB(self._on_input_state)

        self.lib.retro_set_environment(self._cb_env)
        self.lib.retro_init()
        self.lib.retro_set_video_refresh(self._cb_video)
        self.lib.retro_set_audio_sample(self._cb_audio)
        self.lib.retro_set_audio_sample_batch(self._cb_audio_batch)
        self.lib.retro_set_input_poll(self._cb_input_poll)
        self.lib.retro_set_input_state(self._cb_input_state)

        with open(self.rom_path, "rb") as f:
            self._rom_bytes = f.read()
        self._rom_buf = ctypes.create_string_buffer(self._rom_bytes)
        info = RetroGameInfo(
            path=self.rom_path.encode("utf-8"),
            data=ctypes.cast(self._rom_buf, ctypes.c_void_p),
            size=len(self._rom_bytes),
            meta=None,
        )
        ok = self.lib.retro_load_game(ctypes.byref(info))
        if not ok:
            raise RuntimeError(f"retro_load_game failed for {self.rom_path}")

        self._ram_ptr = self.lib.retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM)
        self._ram_size = self.lib.retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM)

    def _setup_signatures(self):
        self.lib.retro_set_environment.argtypes = [ENV_CB]
        self.lib.retro_set_video_refresh.argtypes = [VIDEO_CB]
        self.lib.retro_set_audio_sample.argtypes = [AUDIO_SAMPLE_CB]
        self.lib.retro_set_audio_sample_batch.argtypes = [AUDIO_BATCH_CB]
        self.lib.retro_set_input_poll.argtypes = [INPUT_POLL_CB]
        self.lib.retro_set_input_state.argtypes = [INPUT_STATE_CB]
        self.lib.retro_load_game.argtypes = [ctypes.POINTER(RetroGameInfo)]
        self.lib.retro_load_game.restype = ctypes.c_bool
        self.lib.retro_get_memory_data.argtypes = [ctypes.c_uint]
        self.lib.retro_get_memory_data.restype = ctypes.c_void_p
        self.lib.retro_get_memory_size.argtypes = [ctypes.c_uint]
        self.lib.retro_get_memory_size.restype = ctypes.c_size_t

    def _on_env(self, cmd, data):
        if cmd == RETRO_ENVIRONMENT_SET_PIXEL_FORMAT:
            fmt = ctypes.cast(data, ctypes.POINTER(ctypes.c_int)).contents.value
            self.pixel_format = fmt
            return True
        elif cmd == RETRO_ENVIRONMENT_GET_CAN_DUPE:
            ctypes.cast(data, ctypes.POINTER(ctypes.c_bool)).contents.value = True
            return True
        elif cmd == RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY:
            ctypes.cast(data, ctypes.POINTER(ctypes.c_char_p)).contents.value = self._sys_dir
            return True
        elif cmd == RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY:
            ctypes.cast(data, ctypes.POINTER(ctypes.c_char_p)).contents.value = self._save_dir
            return True
        elif cmd == RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE:
            ctypes.cast(data, ctypes.POINTER(ctypes.c_bool)).contents.value = False
            return True
        return False

    def _on_video(self, data, width, height, pitch):
        if not data:
            return
        if self.pixel_format == RETRO_PIXEL_FORMAT_XRGB8888:
            buf = (ctypes.c_uint8 * (height * pitch)).from_address(data)
            arr = np.frombuffer(buf, dtype=np.uint8).reshape(height, pitch)[:, : width * 4].reshape(height, width, 4)
            # Little-endian XRGB8888 in memory is B, G, R, X
            self.last_frame = arr[:, :, [2, 1, 0]].copy()
        elif self.pixel_format == RETRO_PIXEL_FORMAT_RGB565:
            buf = (ctypes.c_uint8 * (height * pitch)).from_address(data)
            raw = np.frombuffer(buf, dtype=np.uint8).reshape(height, pitch)[:, : width * 2]
            pix = np.ascontiguousarray(raw).view(np.uint16).reshape(height, width)
            r = ((pix >> 11) & 0x1F) * 255 // 31
            g = ((pix >> 5) & 0x3F) * 255 // 63
            b = (pix & 0x1F) * 255 // 31
            self.last_frame = np.stack([r, g, b], axis=-1).astype(np.uint8)
        else:
            # 0RGB1555
            buf = (ctypes.c_uint8 * (height * pitch)).from_address(data)
            raw = np.frombuffer(buf, dtype=np.uint8).reshape(height, pitch)[:, : width * 2]
            pix = np.ascontiguousarray(raw).view(np.uint16).reshape(height, width)
            r = ((pix >> 10) & 0x1F) * 255 // 31
            g = ((pix >> 5) & 0x1F) * 255 // 31
            b = (pix & 0x1F) * 255 // 31
            self.last_frame = np.stack([r, g, b], axis=-1).astype(np.uint8)

    def _on_audio(self, left, right):
        pass

    def _on_audio_batch(self, data, frames):
        return frames

    def _on_input_poll(self):
        pass

    def _on_input_state(self, port, device, index, id_):
        if port != 0 or device != RETRO_DEVICE_JOYPAD:
            return 0
        return 1 if (self.buttons & (1 << id_)) else 0

    def reset(self):
        self.lib.retro_reset()
        self.frame_count = 0

    def step(self, buttons=0):
        self.buttons = buttons
        self.lib.retro_run()
        self.frame_count += 1
        return self.last_frame

    def read_ram(self):
        """Read-only snapshot of 2KB NES system RAM as bytes."""
        if not self._ram_ptr or self._ram_size == 0:
            return b""
        return ctypes.string_at(self._ram_ptr, self._ram_size)

    def save_screenshot(self, path, scale=3):
        if self.last_frame is None:
            return
        img = Image.fromarray(self.last_frame, mode="RGB")
        if scale != 1:
            img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img.save(path)

    def close(self):
        try:
            self.lib.retro_unload_game()
            self.lib.retro_deinit()
        except Exception:
            pass


class VideoRecorder:
    def __init__(self, out_path, width=256, height=240, fps=60, scale=3):
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        self.out_path = out_path
        self.width = width
        self.height = height
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo",
            "-pix_fmt", "rgb24",
            "-s", f"{width}x{height}",
            "-r", str(fps),
            "-i", "-",
            "-vf", f"scale={width*scale}:{height*scale}:flags=neighbor",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-pix_fmt", "yuv420p",
            out_path,
        ]
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        self.frames_written = 0

    def write(self, frame):
        if frame is not None and self.proc.stdin:
            self.proc.stdin.write(frame.tobytes())
            self.frames_written += 1

    def close(self):
        if self.proc.stdin:
            self.proc.stdin.close()
        self.proc.wait()
