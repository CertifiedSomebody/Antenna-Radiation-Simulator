"""
============================================================
Settings Panel - Application & Visualization Controls
============================================================

Provides controls for:
- Plot mode (polar / cartesian)
- Scale (linear / dB)
- Theme (dark / light)
- Grid toggle
- Live update toggle

Acts as secondary configuration layer for UI + visualization.

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk


# ============================================================
# Settings Panel Class
# ============================================================

class SettingsPanel(ctk.CTkFrame):
    def __init__(self, master, on_update_callback=None, **kwargs):
        super().__init__(master, **kwargs)

        self.on_update_callback = on_update_callback

        self.state = {
            "plot_mode": "polar",
            "scale": "linear",
            "theme": "dark",
            "show_grid": True,
            "live_update": True,
        }

        self._build_ui()

    # ========================================================
    # UI Construction
    # ========================================================

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)

        # Title
        title = ctk.CTkLabel(
            self,
            text="Settings",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.grid(row=0, column=0, padx=10, pady=10)

        row = 1

        # ----------------------------------------------------
        # Plot Mode
        # ----------------------------------------------------
        self.plot_mode_label = ctk.CTkLabel(self, text="Plot Mode")
        self.plot_mode_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.plot_mode_menu = ctk.CTkOptionMenu(
            self,
            values=["polar", "cartesian"],
            command=self._on_change
        )
        self.plot_mode_menu.set("polar")
        self.plot_mode_menu.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Scale (Linear / dB)
        # ----------------------------------------------------
        self.scale_label = ctk.CTkLabel(self, text="Scale")
        self.scale_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.scale_menu = ctk.CTkOptionMenu(
            self,
            values=["linear", "db"],
            command=self._on_change
        )
        self.scale_menu.set("linear")
        self.scale_menu.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Theme
        # ----------------------------------------------------
        self.theme_label = ctk.CTkLabel(self, text="Theme")
        self.theme_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.theme_menu = ctk.CTkOptionMenu(
            self,
            values=["dark", "light"],
            command=self._on_theme_change
        )
        self.theme_menu.set("dark")
        self.theme_menu.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Grid Toggle
        # ----------------------------------------------------
        self.grid_switch = ctk.CTkSwitch(
            self,
            text="Show Grid",
            command=self._on_change
        )
        self.grid_switch.select()
        self.grid_switch.grid(row=row, column=0, padx=10, pady=5, sticky="w")

        row += 1

        # ----------------------------------------------------
        # Live Update Toggle
        # ----------------------------------------------------
        self.live_switch = ctk.CTkSwitch(
            self,
            text="Live Update",
            command=self._on_change
        )
        self.live_switch.select()
        self.live_switch.grid(row=row, column=0, padx=10, pady=5, sticky="w")

    # ========================================================
    # Event Handling
    # ========================================================

    def _on_change(self, event=None):
        self._update_state()
        self._trigger_update()

    def _on_theme_change(self, value):
        self._update_state()

        # Apply theme globally
        if value == "dark":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

        self._trigger_update()

    # ========================================================
    # State Management
    # ========================================================

    def _update_state(self):
        self.state["plot_mode"] = self.plot_mode_menu.get()
        self.state["scale"] = self.scale_menu.get()
        self.state["theme"] = self.theme_menu.get()
        self.state["show_grid"] = bool(self.grid_switch.get())
        self.state["live_update"] = bool(self.live_switch.get())

    def get_state(self):
        return self.state.copy()

    # ========================================================
    # Callback Trigger
    # ========================================================

    def _trigger_update(self):
        if self.on_update_callback:
            self.on_update_callback(self.get_state())