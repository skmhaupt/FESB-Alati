from new_gui.main_menu.cours_data_frame import CoursDataFrame
from new_gui.main_menu.buttons_frame import ButtonsFrame
from typing import TYPE_CHECKING
from pathlib import Path
from PIL import Image

import customtkinter as ctk

if TYPE_CHECKING:
    from new_gui.app_frame import App

class MainMenuFrame(ctk.CTkFrame):
    def __init__(self, master: App, controller: App):
        super().__init__(master)

        self.controller = controller

        label_title = ctk.CTkLabel(self, text="Main Menu", font=("Arial", 26, "bold"))
        label_title.grid(row=0, column=0, padx=10, pady=20, sticky='we')

        icon_frame = ctk.CTkFrame(self,  fg_color="transparent")
        icon_frame.grid(row=0, column=0, padx=10, pady=20, sticky='e')

        theme_icon = ctk.CTkImage(
            Image.open("new_gui/assets/palette_light.png"),
            Image.open("new_gui/assets/palette_dark.png"),
            size=(24, 24)
        )
        theme_btn = ctk.CTkButton(
            icon_frame,
            text="",
            image=theme_icon,
            fg_color="transparent",
            width=36,
            command=self.OpenThemePopup
        )
        theme_btn.pack(side="left", padx=(0, 8))

        light_dark_icon = ctk.CTkImage(
            Image.open("new_gui/assets/dark_mode.png"),
            Image.open("new_gui/assets/light_mode.png"),
            size=(24, 24)
        )
        light_dark_btn = ctk.CTkButton(
            icon_frame,
            text="",
            image=light_dark_icon,
            fg_color="transparent",
            width=36,
            command=self.ChangeMode
        )
        light_dark_btn.pack(side="left")

        self.cours_data = CoursDataFrame(self)
        self.cours_data.grid(row=1, column=0, padx=10, pady=(20, 10), sticky='we')

        self.buttons_frame = ButtonsFrame(self, self)
        self.buttons_frame.grid(row=2, column=0, padx=10, pady=20, sticky='we')

    def ChangeFrame(self, frame: str):
        self.cours_data.SaveData()
        self.controller.ChangeFrame(frame)

    def ChangeMode(self):
        if ctk.get_appearance_mode() == "Dark":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")

    def OpenThemePopup(self):
        popup = ctk.CTkToplevel(self)
        popup.title("Select Theme")
        popup.resizable(False, False)

        popup.transient(self.controller)
        popup.grab_set()

        ctk.CTkLabel(popup, text="Odaberi boju:").grid(row=0, column=0, pady=(18, 12))

        themes_folder = Path("new_gui/themes")
        themes = []
        for p in themes_folder.iterdir():
            if p.is_file():
                themes.append((p.stem, p))

        def apply_theme(selected):
            global current_theme
            current_theme = selected
            ctk.set_default_color_theme(selected)
            popup.destroy()
            self.controller.build_main_ui(self.controller)

        left=True
        i=1
        j=0
        for theme in themes:
            ctk.CTkButton(
                popup,
                text=theme[0].title(),
                command=lambda t=theme[1]: apply_theme(t)
            ).grid(row=i, column=j, padx=30, pady=6)
            if left:
                j+=1
                left=False
            else:
                i+=1
                j=0
                left=True