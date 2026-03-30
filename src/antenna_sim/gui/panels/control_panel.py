"""
============================================================
Control Panel - GUI Controls
============================================================

Provides user controls for:
- Antenna selection
- Frequency input
- Gain control
- Beam steering
- Array configuration

Designed for integration with main_window and plot panel.

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk


# ============================================================
# Control Panel Class
# ============================================================

class ControlPanel(ctk.CTkFrame):
    def __init__(self, master, on_update_callback=None, **kwargs):
        super().__init__(master, **kwargs)

        self.on_update_callback = on_update_callback

        # Internal state
        self.state = {
            "antenna": "dipole",
            "frequency": 2.4e9,
            "gain": 1.0,
            "beam_angle": 0,
            "array_enabled": False,
            "elements": 8,
            "spacing": 0.5,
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
            text="Control Panel",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.grid(row=0, column=0, padx=10, pady=10)

        row = 1

        # ----------------------------------------------------
        # Antenna Type
        # ----------------------------------------------------
        self.antenna_dropdown = ctk.CTkOptionMenu(
            self,
            values=["dipole", "isotropic", "directional", "monopole", "patch"],
            command=self._on_change
        )
        self.antenna_dropdown.set("dipole")
        self.antenna_dropdown.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Frequency
        # ----------------------------------------------------
        self.freq_label = ctk.CTkLabel(self, text="Frequency (Hz)")
        self.freq_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.freq_entry = ctk.CTkEntry(self)
        self.freq_entry.insert(0, "2.4e9")
        self.freq_entry.grid(row=row, column=0, padx=10, pady=5, sticky="ew")
        self.freq_entry.bind("<KeyRelease>", self._on_change)

        row += 1

        # ----------------------------------------------------
        # Gain Slider
        # ----------------------------------------------------
        self.gain_label = ctk.CTkLabel(self, text="Gain")
        self.gain_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.gain_slider = ctk.CTkSlider(
            self,
            from_=0.1,
            to=10,
            command=self._on_slider
        )
        self.gain_slider.set(1.0)
        self.gain_slider.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Beam Angle
        # ----------------------------------------------------
        self.beam_label = ctk.CTkLabel(self, text="Beam Angle (°)")
        self.beam_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.beam_slider = ctk.CTkSlider(
            self,
            from_=-180,
            to=180,
            command=self._on_slider
        )
        self.beam_slider.set(0)
        self.beam_slider.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Array Toggle
        # ----------------------------------------------------
        self.array_switch = ctk.CTkSwitch(
            self,
            text="Enable Array",
            command=self._on_change
        )
        self.array_switch.grid(row=row, column=0, padx=10, pady=5, sticky="w")

        row += 1

        # ----------------------------------------------------
        # Elements Slider
        # ----------------------------------------------------
        self.elem_label = ctk.CTkLabel(self, text="Elements")
        self.elem_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.elem_slider = ctk.CTkSlider(
            self,
            from_=1,
            to=32,
            number_of_steps=31,
            command=self._on_slider
        )
        self.elem_slider.set(8)
        self.elem_slider.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

        row += 1

        # ----------------------------------------------------
        # Spacing Slider
        # ----------------------------------------------------
        self.spacing_label = ctk.CTkLabel(self, text="Element Spacing")
        self.spacing_label.grid(row=row, column=0, padx=10, sticky="w")

        row += 1

        self.spacing_slider = ctk.CTkSlider(
            self,
            from_=0.1,
            to=2.0,
            command=self._on_slider
        )
        self.spacing_slider.set(0.5)
        self.spacing_slider.grid(row=row, column=0, padx=10, pady=5, sticky="ew")

    # ========================================================
    # Event Handlers
    # ========================================================

    def _on_slider(self, event=None):
        self._update_state()
        self._trigger_update()

    def _on_change(self, event=None):
        self._update_state()
        self._trigger_update()

    # ========================================================
    # State Management
    # ========================================================

    def _update_state(self):
        try:
            self.state["antenna"] = self.antenna_dropdown.get()
            self.state["frequency"] = float(self.freq_entry.get())
            self.state["gain"] = self.gain_slider.get()
            self.state["beam_angle"] = self.beam_slider.get()
            self.state["array_enabled"] = self.array_switch.get()
            self.state["elements"] = int(self.elem_slider.get())
            self.state["spacing"] = self.spacing_slider.get()
        except ValueError:
            pass  # ignore invalid input during typing

    def get_state(self):
        return self.state.copy()

    # ========================================================
    # Callback Trigger
    # ========================================================

    def _trigger_update(self):
        if self.on_update_callback:
            self.on_update_callback(self.get_state())