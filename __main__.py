import ctypes
import threading
import time
import customtkinter as ctk
import pyMeow as pm
from cheats import *
from esp import draw_crosshair, run_esp

cheat = Cheats()
fov = 90.0

VK_MAP = {
    "INSERT": 0x2D,
    "HOME": 0x24,
    "END": 0x23,
    "F1": 0x70,
    "F2": 0x71,
}

KEYBINDS = ["INSERT", "HOME", "END", "F1", "F2"]

SW_RESTORE = 9
SW_MINIMIZE = 6

HWND_TOPMOST = -1
SWP_NOMOVE = 0x0002
SWP_NOSIZE = 0x0001
SWP_NOACTIVATE = 0x0010
SWP_SHOWWINDOW = 0x0040

WINDOW_TITLE = "Overlay Menu"


def set_always_on_top(hwnd: int) -> None:
    if hwnd:
        ctypes.windll.user32.SetWindowPos(
            hwnd,
            HWND_TOPMOST,
            0,
            0,
            0,
            0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_SHOWWINDOW,
        )


def menu_cheat() -> None:
    global fov

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title(WINDOW_TITLE)
    app.geometry("540x440")
    app.resizable(False, False)
    app.attributes("-topmost", True)

    state = {
        "esp_enabled": False,
        "esp_box": True,
        "esp_snaplines": False,
        "esp_health_bar": True,
        "esp_names": True,
        "esp_team_check": True,
        "esp_crosshair": False,
        "misc_infinite_ammo": False,
        "misc_fast_fire": False,
        "misc_fly": False,
        "misc_godMod": False,
        "misc_rapid_fire": False,
        "misc_fov": 90.0,
        "misc_keybind": "INSERT",
    }

    vars_map = {
        "esp_enabled": ctk.BooleanVar(value=state["esp_enabled"]),
        "esp_team_check": ctk.BooleanVar(value=state["esp_team_check"]),
        "esp_box": ctk.BooleanVar(value=state["esp_box"]),
        "esp_health_bar": ctk.BooleanVar(value=state["esp_health_bar"]),
        "esp_names": ctk.BooleanVar(value=state["esp_names"]),
        "esp_crosshair": ctk.BooleanVar(value=state["esp_crosshair"]),
        "misc_rapid_fire": ctk.BooleanVar(value=state["misc_rapid_fire"]),
        "misc_infinite_ammo": ctk.BooleanVar(value=state["misc_infinite_ammo"]),
        "misc_godMod": ctk.BooleanVar(value=state["misc_godMod"]),
        "misc_fly": ctk.BooleanVar(value=state["misc_fly"]),
        "misc_fov": ctk.DoubleVar(value=state["misc_fov"]),
        "misc_keybind": ctk.StringVar(value=state["misc_keybind"]),
    }

    def sync_state(*_args) -> None:
        global fov
        for key, var in vars_map.items():
            state[key] = var.get()
        fov = float(state["misc_fov"])

    for var in vars_map.values():
        var.trace_add("write", sync_state)

    def reset_defaults() -> None:
        defaults = {
            "esp_enabled": False,
            "esp_box": True,
            "esp_snaplines": False,
            "esp_health_bar": True,
            "esp_names": True,
            "esp_team_check": True,
            "esp_crosshair": False,
            "misc_infinite_ammo": False,
            "misc_fast_fire": False,
            "misc_fly": False,
            "misc_godMod": False,
            "misc_rapid_fire": False,
            "misc_fov": 90.0,
            "misc_keybind": "INSERT",
        }
        state.update(defaults)
        for key, val in defaults.items():
            if key in vars_map:
                vars_map[key].set(val)
        fov_value_label.configure(text=f"{int(defaults['misc_fov'])}")

    tabview = ctk.CTkTabview(app, width=520, height=400)
    tabview.pack(padx=10, pady=10, fill="both", expand=True)

    tab_esp = tabview.add("ESP")
    tab_misc = tabview.add("Misc")

    # Aba ESP
    esp_frame = ctk.CTkFrame(tab_esp, border_width=1)
    esp_frame.pack(padx=8, pady=8, fill="both", expand=True)

    ctk.CTkLabel(esp_frame, text="Visuals", font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", padx=12, pady=(10, 4))
    ctk.CTkFrame(esp_frame, height=1, fg_color="#3a3a48").pack(fill="x", padx=12, pady=(0, 8))

    esp_items = [
        ("Enable ESP", "esp_enabled"),
        ("Team Check", "esp_team_check"),
        ("Box", "esp_box"),
        ("Health Bar", "esp_health_bar"),
        ("Names", "esp_names"),
        ("Crosshair", "esp_crosshair"),
    ]
    for label, key in esp_items:
        ctk.CTkCheckBox(esp_frame, text=label, variable=vars_map[key]).pack(anchor="w", padx=16, pady=6)

    # Aba Misc
    misc_container = ctk.CTkFrame(tab_misc, fg_color="transparent")
    misc_container.pack(padx=4, pady=4, fill="both", expand=True)
    misc_container.grid_columnconfigure(0, weight=1)
    misc_container.grid_columnconfigure(1, weight=1)
    misc_container.grid_rowconfigure(0, weight=1)

    features_frame = ctk.CTkFrame(misc_container, border_width=1)
    features_frame.grid(row=0, column=0, padx=6, pady=4, sticky="nsew")

    ctk.CTkLabel(features_frame, text="Features", font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", padx=12, pady=(10, 4))
    ctk.CTkFrame(features_frame, height=1, fg_color="#3a3a48").pack(fill="x", padx=12, pady=(0, 8))

    misc_items = [
        ("Rapid Fire", "misc_rapid_fire"),
        ("Infinite Ammo", "misc_infinite_ammo"),
        ("God Mod", "misc_godMod"),
        ("Fly Hack", "misc_fly"),
    ]
    for label, key in misc_items:
        ctk.CTkCheckBox(features_frame, text=label, variable=vars_map[key]).pack(anchor="w", padx=16, pady=6)

    config_frame = ctk.CTkFrame(misc_container, border_width=1)
    config_frame.grid(row=0, column=1, padx=6, pady=4, sticky="nsew")

    ctk.CTkLabel(config_frame, text="Config", font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", padx=12, pady=(10, 4))
    ctk.CTkFrame(config_frame, height=1, fg_color="#3a3a48").pack(fill="x", padx=12, pady=(0, 8))

    fov_header = ctk.CTkFrame(config_frame, fg_color="transparent")
    fov_header.pack(fill="x", padx=14, pady=(6, 0))
    ctk.CTkLabel(fov_header, text="FOV").pack(side="left")
    fov_value_label = ctk.CTkLabel(fov_header, text=f"{int(state['misc_fov'])}")
    fov_value_label.pack(side="right")

    def on_fov_change(val: float) -> None:
        vars_map["misc_fov"].set(float(val))
        fov_value_label.configure(text=f"{int(val)}")

    ctk.CTkSlider(
        config_frame,
        from_=60.0,
        to=130.0,
        number_of_steps=70,
        variable=vars_map["misc_fov"],
        command=on_fov_change,
    ).pack(fill="x", padx=14, pady=(4, 12))

    ctk.CTkLabel(config_frame, text="Menu Key").pack(anchor="w", padx=14, pady=(4, 2))
    ctk.CTkOptionMenu(
        config_frame,
        values=KEYBINDS,
        variable=vars_map["misc_keybind"],
    ).pack(fill="x", padx=14, pady=(0, 14))

    ctk.CTkButton(config_frame, text="Reset Defaults", command=reset_defaults).pack(fill="x", padx=14, pady=(6, 10))

    stop_event = threading.Event()
    menu_visible = True

    def cheat_and_hotkey_loop() -> None:
        nonlocal menu_visible
        prev_key_down = False
        overlay_started = False
        hwnd = 0

        while not stop_event.is_set():
            if not hwnd:
                hwnd = ctypes.windll.user32.FindWindowW(None, WINDOW_TITLE)

            vk_code = VK_MAP.get(state["misc_keybind"], 0x2D)
            key_down = bool(ctypes.windll.user32.GetAsyncKeyState(vk_code) & 0x8000)

            if key_down and not prev_key_down:
                menu_visible = not menu_visible
                if menu_visible:
                    app.after(0, app.deiconify)
                    if hwnd:
                        ctypes.windll.user32.ShowWindow(hwnd, SW_RESTORE)
                else:
                    app.after(0, app.withdraw)
                    if hwnd:
                        ctypes.windll.user32.ShowWindow(hwnd, SW_MINIMIZE)
            prev_key_down = key_down

            try:
                cheat.update_rapid_fire(state["misc_rapid_fire"], value=0)
                cheat.update_god_mode(state["misc_godMod"], target_health=1337)
                cheat.fov_changer(fov_to_change=float(state["misc_fov"]))
                cheat.update_infinite_ammo(state["misc_infinite_ammo"])
                cheat.update_fly_hack(state["misc_fly"])

                if state["esp_enabled"] or state["esp_crosshair"]:
                    if not overlay_started:
                        pm.overlay_init(target="AssaultCube", fps=144, trackTarget=True)
                        overlay_started = True
                    if pm.overlay_loop():
                        pm.begin_drawing()
                        if state["esp_enabled"]:
                            run_esp(
                                enabled=state["esp_enabled"],
                                box=state["esp_box"],
                                name_esp=state["esp_names"],
                                health_bar=state["esp_health_bar"],
                                team_check=state["esp_team_check"],
                            )
                        if state["esp_crosshair"]:
                            draw_crosshair()
                        pm.end_drawing()

                if menu_visible:
                    set_always_on_top(hwnd)
            except NameError as e:
                print(e)
            except Exception as e:
                print(f"[Loop Erro] {e}")

            time.sleep(0.01)

    worker = threading.Thread(target=cheat_and_hotkey_loop, daemon=True)
    worker.start()

    def on_close() -> None:
        stop_event.set()
        app.destroy()

    app.protocol("WM_DELETE_WINDOW", on_close)
    app.mainloop()


def main() -> None:
    menu_cheat()


if __name__ == "__main__":
    main()
