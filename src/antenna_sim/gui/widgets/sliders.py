"""
============================================================
Slider Widgets - Reusable Control Components
============================================================

Provides styled slider components for:
- Gain control
- Beam angle adjustment
- Array elements
- Spacing control

Features:
- Value display
- Float & integer support
- Callback integration
- Clean UI layout

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk

# ============================================================
# Base Slider Component
# ============================================================

class BaseSlider(ctk.CTkFrame):
    def __init__(
        self,
        master,
        label="Slider",
        from_=0,
        to=1,
        default=0,
        step=None,
        is_int=False,
        command=None,
        width=200,
        **kwargs
    ):
        super().__init__(master, **kwargs)

        self.command = command
        self.is_int = is_int
        self.step = step

        self.grid_columnconfigure(0, weight=1)

        # Label
        self.label_widget = ctk.CTkLabel(self, text=label)
        self.label_widget.grid(row=0, column=0, sticky="w", padx=5)

        # Value Display
        self.value_var = ctk.StringVar()
        self.value_label = ctk.CTkLabel(self, textvariable=self.value_var)
        self.value_label.grid(row=0, column=1, sticky="e", padx=5)

        # Slider
        self.slider = ctk.CTkSlider(
            self,
            from_=from_,
            to=to,
            command=self._on_change,
            width=width
        )
        self.slider.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        # Set default
        self.set(default)

    # ========================================================
    # Event Handling
    # ========================================================

    def _on_change(self, value):
        value = self._process_value(value)

        self.value_var.set(str(value))

        if self.command:
            self.command(value)

    # ========================================================
    # Value Processing
    # ========================================================

    def _process_value(self, value):
        if self.step:
            value = round(value / self.step) * self.step

        if self.is_int:
            value = int(round(value))
        else:
            value = float(value)

        return value

    # ========================================================
    # Public API
    # ========================================================

    def get(self):
        return self._process_value(self.slider.get())

    def set(self, value):
        self.slider.set(value)
        self._on_change(value)


# ============================================================
# Specialized Sliders
# ============================================================

class GainSlider(BaseSlider):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Gain",
            from_=0.1,
            to=10.0,
            default=1.0,
            step=0.1,
            is_int=False,
            command=command,
            **kwargs
        )


class BeamAngleSlider(BaseSlider):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Beam Angle (°)",
            from_=-180,
            to=180,
            default=0,
            step=1,
            is_int=True,
            command=command,
            **kwargs
        )


class ElementsSlider(BaseSlider):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Elements",
            from_=1,
            to=32,
            default=8,
            step=1,
            is_int=True,
            command=command,
            **kwargs
        )


class SpacingSlider(BaseSlider):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Element Spacing",
            from_=0.1,
            to=2.0,
            default=0.5,
            step=0.1,
            is_int=False,
            command=command,
            **kwargs
        )


# ============================================================
# Utility Factory
# ============================================================

def create_slider(master, config, command=None):
    """
    Create slider dynamically from config dict

    Example:
        create_slider(root, {
            "label": "Test",
            "from_": 0,
            "to": 100,
            "default": 50
        })
    """

    return BaseSlider(
        master,
        label=config.get("label", "Slider"),
        from_=config.get("from_", 0),
        to=config.get("to", 1),
        default=config.get("default", 0),
        step=config.get("step"),
        is_int=config.get("is_int", False),
        command=command
    )


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    app = ctk.CTk()

    def on_change(val):
        print("Value:", val)

    slider = GainSlider(app, command=on_change)
    slider.pack(padx=20, pady=20)

    app.mainloop()