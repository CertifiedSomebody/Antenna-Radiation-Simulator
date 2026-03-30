"""
============================================================
Dropdown Widgets - Reusable UI Components
============================================================

Provides styled dropdown components for:
- Antenna selection
- Plot mode
- Scaling options
- Generic selection use

Designed for consistency across GUI.

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk

# ============================================================
# Base Dropdown Component
# ============================================================

class BaseDropdown(ctk.CTkFrame):
    def __init__(
        self,
        master,
        label="Select",
        values=None,
        default=None,
        command=None,
        width=200,
        **kwargs
    ):
        super().__init__(master, **kwargs)

        self.command = command
        self.values = values or []
        self.variable = ctk.StringVar()

        self.grid_columnconfigure(0, weight=1)

        # Label
        self.label_widget = ctk.CTkLabel(
            self,
            text=label
        )
        self.label_widget.grid(row=0, column=0, sticky="w", padx=5)

        # Dropdown
        self.dropdown = ctk.CTkOptionMenu(
            self,
            values=self.values,
            variable=self.variable,
            command=self._on_change,
            width=width
        )
        self.dropdown.grid(row=1, column=0, padx=5, pady=5, sticky="ew")

        # Default value
        if default and default in self.values:
            self.variable.set(default)
        elif self.values:
            self.variable.set(self.values[0])

    # ========================================================
    # Events
    # ========================================================

    def _on_change(self, value):
        if self.command:
            self.command(value)

    # ========================================================
    # Public API
    # ========================================================

    def get(self):
        return self.variable.get()

    def set(self, value):
        if value in self.values:
            self.variable.set(value)
            self._on_change(value)

    def update_values(self, values):
        self.values = values
        self.dropdown.configure(values=values)

        if values:
            self.variable.set(values[0])


# ============================================================
# Specialized Dropdowns
# ============================================================

class AntennaDropdown(BaseDropdown):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Antenna Type",
            values=["dipole", "isotropic", "directional", "monopole", "patch"],
            default="dipole",
            command=command,
            **kwargs
        )


class PlotModeDropdown(BaseDropdown):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Plot Mode",
            values=["polar", "cartesian"],
            default="polar",
            command=command,
            **kwargs
        )


class ScaleDropdown(BaseDropdown):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(
            master,
            label="Scale",
            values=["linear", "db"],
            default="linear",
            command=command,
            **kwargs
        )


# ============================================================
# Utility Factory (Advanced Use)
# ============================================================

def create_dropdown(master, config, command=None):
    """
    Create dropdown dynamically from config dict

    Example:
        create_dropdown(root, {
            "label": "Test",
            "values": ["a", "b"],
            "default": "a"
        })
    """

    return BaseDropdown(
        master,
        label=config.get("label", "Select"),
        values=config.get("values", []),
        default=config.get("default"),
        command=command
    )


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    app = ctk.CTk()

    def on_change(val):
        print("Selected:", val)

    dropdown = AntennaDropdown(app, command=on_change)
    dropdown.pack(padx=20, pady=20)

    app.mainloop()