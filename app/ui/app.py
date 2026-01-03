import tkinter as tk
from typing import Callable, Literal, TypedDict

import customtkinter as ctk

from app.config import Config
from app.core.manager import MacroManager
from app.utils.paths import resource_path

VoidFn = Callable[[], None]


class ControlsWidgets(TypedDict):
    master_button: ctk.CTkButton
    help_var: tk.BooleanVar
    heal_var: tk.BooleanVar
    help_switch: ctk.CTkSwitch
    heal_switch: ctk.CTkSwitch
    help_badge_label: ctk.CTkLabel


class ConfigWidgets(TypedDict):
    threshold_slider: ctk.CTkSlider
    threshold_label: ctk.CTkLabel
    monitor: ctk.CTkComboBox
    cooldown: ctk.CTkEntry
    interval: ctk.CTkEntry


ButtonMap = dict[str, ctk.CTkButton]


BG_COLOR = "#0b0b0b"
CARD_COLOR = "#121212"
CARD_BORDER = "#1b1b1b"
TEXT_CARBON_BLACK = "#1C1C1C"
TEXT_MUTED = "#E5E5E5"
ACCENT = "#F5C518"
ACCENT_DARKER = "#D8AD16"
TAB_BG = "#141414"
TAB_ACTIVE = "#1f1f1f"
FONT_FAMILY = "Inter"
FONT_PATH = resource_path("assets/fonts/inter.ttf")


def _font(size: int, weight: Literal["normal", "bold"] | None = None) -> ctk.CTkFont:
    if weight:
        return ctk.CTkFont(size=size, weight=weight)
    return ctk.CTkFont(size=size)


def _section_title(parent: ctk.CTkFrame, text: str) -> ctk.CTkLabel:
    return ctk.CTkLabel(parent, text=text, font=_font(18, "bold"))


def _section_subtitle(parent: ctk.CTkFrame, text: str) -> ctk.CTkLabel:
    return ctk.CTkLabel(parent, text=text, text_color=TEXT_MUTED)


def _card(parent: ctk.CTkFrame) -> ctk.CTkFrame:
    return ctk.CTkFrame(
        parent,
        fg_color=CARD_COLOR,
        border_color=CARD_BORDER,
        border_width=1,
        corner_radius=14,
    )


def _build_controls_tab(
    parent: ctk.CTkFrame,
    on_master_toggle: VoidFn,
) -> ControlsWidgets:
    parent.grid_columnconfigure(0, weight=1)
    parent.grid_rowconfigure(2, weight=1)

    master = _card(parent)
    master.grid(row=0, column=0, padx=16, pady=(16, 12), sticky="ew")
    master.grid_columnconfigure(0, weight=1)

    _section_title(master, "Master Control").grid(
        row=0, column=0, padx=16, pady=(14, 6), sticky="w"
    )
    _section_subtitle(master, "Start or stop all active macros").grid(
        row=1, column=0, padx=16, pady=(0, 12), sticky="w"
    )
    master_button = ctk.CTkButton(
        master,
        text="Start Macros",
        fg_color=ACCENT,
        hover_color=ACCENT_DARKER,
        text_color=TEXT_CARBON_BLACK,
        font=_font(14, "bold"),
        command=on_master_toggle,
    )
    master_button.grid(row=2, column=0, padx=16, pady=(0, 16), sticky="ew")

    cards = ctk.CTkFrame(parent, fg_color="transparent")
    cards.grid(row=1, column=0, padx=16, pady=(0, 16), sticky="ew")
    cards.grid_columnconfigure(0, weight=1, uniform="cards")
    cards.grid_columnconfigure(1, weight=1, uniform="cards")

    help_card = _card(cards)
    help_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
    help_card.grid_columnconfigure(0, weight=1)
    _section_title(help_card, "Help Friends").grid(
        row=0, column=0, padx=16, pady=(14, 3), sticky="w"
    )
    help_badge = ctk.CTkFrame(
        help_card,
        fg_color=BG_COLOR,
        corner_radius=10,
        border_color=CARD_BORDER,
        border_width=1,
    )
    help_badge.grid(row=0, column=1, padx=(0, 16), pady=(14, 3), sticky="e")
    help_badge_label = ctk.CTkLabel(
        help_badge,
        text="0",
        text_color="white",
    )
    help_badge_label.grid(row=0, column=0, padx=10, pady=4)
    _section_subtitle(help_card, "Auto-click handshake icons to help friends").grid(
        row=1, column=0, columnspan=2, padx=16, pady=(0, 12), sticky="w"
    )
    help_card.grid_columnconfigure(1, weight=0)

    help_var = tk.BooleanVar(value=False)
    help_toggle_row = ctk.CTkFrame(help_card, fg_color="transparent")
    help_toggle_row.grid(
        row=2, column=0, columnspan=2, padx=16, pady=(0, 12), sticky="ew"
    )
    help_toggle_row.grid_columnconfigure(0, weight=1)
    ctk.CTkLabel(help_toggle_row, text="Enable Macro", font=_font(12, "bold")).grid(
        row=0, column=0, sticky="w"
    )
    help_switch = ctk.CTkSwitch(
        help_toggle_row,
        text="",
        width=48,
        variable=help_var,
    )
    help_switch.grid(row=0, column=1, sticky="e")

    heal_card = _card(cards)
    heal_card.grid(row=0, column=1, padx=(8, 0), sticky="nsew")
    heal_card.grid_columnconfigure(0, weight=1)
    _section_title(heal_card, "Auto Heal Soldiers").grid(
        row=0, column=0, padx=16, pady=(14, 6), sticky="w"
    )
    _section_subtitle(heal_card, "Automatically heal wounded soldiers").grid(
        row=1, column=0, padx=16, pady=(0, 12), sticky="w"
    )
    heal_card.grid_columnconfigure(1, weight=0)

    heal_var = tk.BooleanVar(value=False)
    heal_toggle_row = ctk.CTkFrame(heal_card, fg_color="transparent")
    heal_toggle_row.grid(
        row=2, column=0, columnspan=2, padx=16, pady=(0, 16), sticky="ew"
    )
    heal_toggle_row.grid_columnconfigure(0, weight=1)
    ctk.CTkLabel(heal_toggle_row, text="Enable Macro", font=_font(12, "bold")).grid(
        row=0, column=0, sticky="w"
    )
    heal_switch = ctk.CTkSwitch(
        heal_toggle_row,
        text="",
        width=48,
        variable=heal_var,
    )
    heal_switch.grid(row=0, column=1, sticky="e")

    return {
        "master_button": master_button,
        "help_var": help_var,
        "heal_var": heal_var,
        "help_switch": help_switch,
        "heal_switch": heal_switch,
        "help_badge_label": help_badge_label,
    }


def _build_config_tab(parent: ctk.CTkFrame) -> ConfigWidgets:
    parent.grid_columnconfigure(0, weight=1)
    parent.grid_rowconfigure(0, weight=1)

    card = _card(parent)
    card.grid(row=0, column=0, padx=16, pady=16, sticky="nsew")
    card.grid_columnconfigure(0, weight=1)

    _section_title(card, "Detection & Timing Settings").grid(
        row=0, column=0, padx=16, pady=(14, 6), sticky="w"
    )
    _section_subtitle(
        card, "Adjust how the automation detects and interacts with the game"
    ).grid(row=1, column=0, padx=16, pady=(0, 16), sticky="w")

    slider_row = ctk.CTkFrame(card, fg_color="transparent")
    slider_row.grid(row=2, column=0, padx=16, pady=(0, 8), sticky="ew")
    slider_row.grid_columnconfigure(0, weight=1)
    slider_row.grid_columnconfigure(1, weight=0)

    ctk.CTkLabel(slider_row, text="Confidence Threshold").grid(
        row=0, column=0, sticky="w"
    )
    value_label = ctk.CTkLabel(slider_row, text="0.80", text_color=TEXT_MUTED)
    value_label.grid(row=0, column=1, sticky="e")

    def on_threshold_change(value: float) -> None:
        value_label.configure(text=f"{value / 100:.2f}")

    slider = ctk.CTkSlider(
        card,
        from_=0,
        to=100,
        command=on_threshold_change,
        button_color=ACCENT_DARKER,
        button_hover_color=ACCENT,
    )
    slider.set(80)
    slider.grid(row=3, column=0, padx=16, pady=(0, 6), sticky="ew")
    _section_subtitle(
        card, "Higher values require more accurate matches for image detection"
    ).grid(row=4, column=0, padx=16, pady=(0, 14), sticky="w")

    ctk.CTkLabel(card, text="Monitor Selection").grid(
        row=5, column=0, padx=16, pady=(0, 6), sticky="w"
    )
    monitor = ctk.CTkComboBox(
        card,
        values=["Monitor 1 (Primary)", "Monitor 2"],
        width=240,
        state="readonly",
    )
    monitor.set("Monitor 1 (Primary)")
    monitor.grid(row=6, column=0, padx=16, pady=(0, 12), sticky="w")
    monitor.bind("<Button-1>", lambda _event: monitor._clicked())
    _section_subtitle(card, "Which monitor to scan for game window").grid(
        row=7, column=0, padx=16, pady=(0, 14), sticky="w"
    )

    ctk.CTkLabel(card, text="Click Cooldown (ms)").grid(
        row=8, column=0, padx=16, pady=(0, 6), sticky="w"
    )
    cooldown = ctk.CTkEntry(card)
    cooldown.insert(0, "1000")
    cooldown.grid(row=9, column=0, padx=16, pady=(0, 12), sticky="ew")
    _section_subtitle(card, "Minimum delay between consecutive clicks").grid(
        row=10, column=0, padx=16, pady=(0, 14), sticky="w"
    )

    ctk.CTkLabel(card, text="Scan Interval (seconds)").grid(
        row=11, column=0, padx=16, pady=(0, 6), sticky="w"
    )
    interval = ctk.CTkEntry(card)
    interval.insert(0, "5")
    interval.grid(row=12, column=0, padx=16, pady=(0, 16), sticky="ew")
    _section_subtitle(card, "How often to scan the screen for targets").grid(
        row=13, column=0, padx=16, pady=(0, 18), sticky="w"
    )

    return {
        "threshold_slider": slider,
        "threshold_label": value_label,
        "monitor": monitor,
        "cooldown": cooldown,
        "interval": interval,
    }


def _build_activity_tab(parent: ctk.CTkFrame) -> ctk.CTkTextbox:
    parent.grid_columnconfigure(0, weight=1)
    parent.grid_rowconfigure(0, weight=1)

    card = _card(parent)
    card.grid(row=0, column=0, padx=16, pady=16, sticky="nsew")
    card.grid_columnconfigure(0, weight=1)
    card.grid_rowconfigure(2, weight=1)

    _section_title(card, "Activity Log").grid(
        row=0, column=0, padx=16, pady=(14, 6), sticky="w"
    )
    _section_subtitle(card, "Real-time status updates and macro events").grid(
        row=1, column=0, padx=16, pady=(0, 12), sticky="w"
    )

    log = ctk.CTkTextbox(card)
    log.insert("1.0", "No activity yet. Start a macro to see logs here.\n")
    log.configure(state="disabled")
    log.grid(row=2, column=0, padx=16, pady=(0, 16), sticky="nsew")

    return log


def create_app() -> ctk.CTk:
    ctk.set_appearance_mode("dark")
    if FONT_PATH.exists():
        ctk.FontManager.load_font(str(FONT_PATH))
        ctk.ThemeManager.theme["CTkFont"]["family"] = FONT_FAMILY
        ctk.ThemeManager.theme["CTkFont"]["size"] = 12

    root = ctk.CTk()
    root.title("Last War Automation")
    root.geometry("960x720")
    root.minsize(1024, 640)
    root.configure(fg_color=BG_COLOR)
    icon_path = resource_path("assets/images/app.ico")
    if icon_path.exists():
        root.iconbitmap(str(icon_path))

    # 3-column layout: spacer | content | spacer
    root.grid_columnconfigure(0, weight=1)  # Left spacer
    root.grid_columnconfigure(1, weight=0)  # Content (fixed width)
    root.grid_columnconfigure(2, weight=1)  # Right spacer
    root.grid_rowconfigure(2, weight=1)

    # Content column with fixed width matching min window width
    content_column = ctk.CTkFrame(root, fg_color="transparent")
    content_column.grid(row=0, column=1, rowspan=3, sticky="nsew")
    content_column.configure(width=1024)
    content_column.grid_propagate(False)
    content_column.grid_columnconfigure(0, weight=1)
    content_column.grid_rowconfigure(2, weight=1)

    header = ctk.CTkFrame(content_column, fg_color=BG_COLOR, corner_radius=0)
    header.grid(row=0, column=0, sticky="ew", padx=24, pady=(18, 8))
    header.grid_columnconfigure(0, weight=1)

    ctk.CTkLabel(header, text="Last War Automation", font=_font(26, "bold")).grid(
        row=0, column=0, sticky="w"
    )
    _section_subtitle(header, "Control and configure your game macros").grid(
        row=1, column=0, sticky="w", pady=(2, 0)
    )

    status = ctk.CTkFrame(header, fg_color=TAB_BG, corner_radius=10)
    status.grid(row=0, column=1, rowspan=2, sticky="e", padx=(0, 4))
    status_label = ctk.CTkLabel(status, text="Stopped", text_color="white")
    status_label.grid(row=0, column=0, padx=10, pady=4)

    tab_bar = ctk.CTkFrame(content_column, fg_color=TAB_BG, corner_radius=12)
    tab_bar.grid(row=1, column=0, sticky="ew", padx=24, pady=(0, 8))
    tab_bar.grid_columnconfigure(0, weight=1)
    tab_bar.grid_columnconfigure(1, weight=1)
    tab_bar.grid_columnconfigure(2, weight=1)

    content = ctk.CTkFrame(content_column, fg_color=BG_COLOR, corner_radius=0)
    content.grid(row=2, column=0, sticky="nsew")
    content.grid_columnconfigure(0, weight=1)
    content.grid_rowconfigure(0, weight=1)

    pages: dict[str, ctk.CTkFrame] = {
        "Controls": ctk.CTkFrame(content, fg_color=BG_COLOR, corner_radius=0),
        "Configuration": ctk.CTkFrame(content, fg_color=BG_COLOR, corner_radius=0),
        "Activity": ctk.CTkFrame(content, fg_color=BG_COLOR, corner_radius=0),
    }
    for page in pages.values():
        page.grid(row=0, column=0, sticky="nsew")

    manager: MacroManager = MacroManager()
    config_widgets: ConfigWidgets = _build_config_tab(pages["Configuration"])
    log_box: ctk.CTkTextbox = _build_activity_tab(pages["Activity"])

    help_clicks = 0

    def append_log(message: str) -> None:
        def _write() -> None:
            if log_box.get("1.0", "end-1c").strip().startswith("No activity yet"):
                log_box.configure(state="normal")
                log_box.delete("1.0", "end")
            log_box.configure(state="normal")
            log_box.insert("end", message + "\n")
            log_box.configure(state="disabled")
            log_box.see("end")

        root.after(0, _write)

    def parse_float(text: str, fallback: float) -> float:
        try:
            return float(text)
        except ValueError:
            return fallback

    def current_config() -> Config:
        cfg = Config()
        threshold = config_widgets["threshold_slider"].get() / 100
        monitor_value = config_widgets["monitor"].get()
        monitor_index = 1
        if monitor_value.strip().startswith("Monitor 2"):
            monitor_index = 2
        click_cooldown_ms = parse_float(config_widgets["cooldown"].get(), 1000.0)
        loop_sleep = parse_float(config_widgets["interval"].get(), cfg.loop_sleep)
        return Config(
            monitor_index=monitor_index,
            threshold=threshold,
            click_cooldown=click_cooldown_ms / 1000.0,
            loop_sleep=loop_sleep,
        )

    def refresh_status() -> None:
        running = manager.running()
        if running:
            status_label.configure(text="Running", text_color="#2fb344")
            controls["master_button"].configure(text="Stop Macros")
        else:
            status_label.configure(text="Stopped", text_color="white")
            controls["master_button"].configure(text="Start Macros")
        update_master_enabled()

    def on_click(macro_name: str) -> None:
        nonlocal help_clicks
        if macro_name != "handshake":
            return
        help_clicks += 1

        def _update() -> None:
            controls["help_badge_label"].configure(text=str(help_clicks))

        root.after(0, _update)

    def on_master_toggle() -> None:
        manager.set_config(current_config())
        running = manager.running()
        if running:
            manager.stop_all()
            append_log("[INFO] Stopped all macros")
        else:
            started = False
            if controls["help_var"].get():
                manager.start("handshake", on_log=append_log, on_click=on_click)
                started = True
            if controls["heal_var"].get():
                manager.start("heal_soldiers", on_log=append_log, on_click=on_click)
                started = True
            if not started:
                append_log("[INFO] No macros enabled")
        refresh_status()

    controls: ControlsWidgets = _build_controls_tab(
        pages["Controls"],
        on_master_toggle=on_master_toggle,
    )

    def update_toggle_colors() -> None:
        if controls["help_var"].get():
            controls["help_switch"].configure(
                button_color=ACCENT_DARKER,
                progress_color="#D5D9DE",
                button_hover_color=ACCENT,
            )
        else:
            controls["help_switch"].configure(
                button_color="#D5D9DE",
                button_hover_color="gray100",
            )
        if controls["heal_var"].get():
            controls["heal_switch"].configure(
                button_color=ACCENT_DARKER,
                progress_color="#D5D9DE",
                button_hover_color=ACCENT,
            )
        else:
            controls["heal_switch"].configure(
                button_color="#D5D9DE",
                button_hover_color="gray100",
            )

    def update_master_enabled() -> None:
        running = bool(manager.running())
        enabled = controls["help_var"].get() or controls["heal_var"].get()
        if running:
            controls["help_switch"].configure(state="disabled")
            controls["heal_switch"].configure(state="disabled")
            controls["master_button"].configure(
                state="normal",
                fg_color="#b42318",
                hover_color="#9c1c13",
                text_color="white",
            )
            return
        controls["help_switch"].configure(state="normal")
        controls["heal_switch"].configure(state="normal")
        if not enabled:
            controls["master_button"].configure(
                state="disabled",
                fg_color="#2a2a2a",
                hover_color="#2a2a2a",
                text_color="#7a7a7a",
            )
            return
        controls["master_button"].configure(
            state="normal",
            fg_color=ACCENT,
            hover_color=ACCENT_DARKER,
            text_color=TEXT_CARBON_BLACK,
        )

    controls["help_var"].trace_add("write", lambda *_: update_master_enabled())
    controls["heal_var"].trace_add("write", lambda *_: update_master_enabled())
    controls["help_var"].trace_add("write", lambda *_: update_toggle_colors())
    controls["heal_var"].trace_add("write", lambda *_: update_toggle_colors())

    update_toggle_colors()
    update_master_enabled()
    refresh_status()

    buttons: ButtonMap = {}

    def set_active(name: str) -> None:
        for key, page in pages.items():
            if key == name:
                page.tkraise()
        for key, button in buttons.items():
            if key == name:
                button.configure(fg_color=TAB_ACTIVE, text_color="white")
            else:
                button.configure(fg_color=TAB_BG, text_color=TEXT_MUTED)

    for idx, name in enumerate(["Controls", "Configuration", "Activity"]):
        btn = ctk.CTkButton(
            tab_bar,
            text=name,
            fg_color=TAB_BG,
            hover_color=TAB_ACTIVE,
            text_color=TEXT_MUTED,
            corner_radius=10,
            height=36,
        )
        btn.configure(command=lambda n=name: set_active(n))
        btn.grid(row=0, column=idx, padx=6, pady=6, sticky="ew")
        buttons[name] = btn

    set_active("Controls")

    return root


def main() -> None:
    app = create_app()
    app.mainloop()


if __name__ == "__main__":
    main()
