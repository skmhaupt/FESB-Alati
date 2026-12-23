from utility.startup import loggers
from typing import TYPE_CHECKING

import new_gui.settings as gui_settings
import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.main_menu.main_menu_frame import MainMenuFrame

class ButtonsFrame(ctk.CTkFrame):
    def __init__(self, master, controller: MainMenuFrame):
        super().__init__(master)

        self.logger = logging.getLogger(loggers.main_menu.name)

        self.grid_columnconfigure((0, 4), weight=1)
        self.grid_rowconfigure(0, weight=1)

        group_gen_btn = ctk.CTkButton(
            self,
            text="Grupe",
            command=lambda: controller.ChangeFrame('group_gen'),
            # **gui_settings.primary_btn
        )
        group_gen_btn.grid(row=0, column=1, padx=15, pady=20)

        table_gen_btn = ctk.CTkButton(
            self,
            text="Tablice",
            command=lambda: controller.ChangeFrame('table_gen'),
            # **gui_settings.secondary_btn
        )
        table_gen_btn.grid(row=0, column=2, padx=15, pady=20)

        appts_gen_btn = ctk.CTkButton(
            self,
            text="Nadoknade",
            command=lambda: controller.ChangeFrame('appts_gen'),
            # **gui_settings.accent_btn
        )
        appts_gen_btn.grid(row=0, column=3, padx=15, pady=20)