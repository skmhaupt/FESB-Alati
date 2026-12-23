from scripts.startup import loggers
from typing import TYPE_CHECKING

import new_gui.settings as gui_settings
import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.group_gen import group_gen_frame

class DataBarFrame(ctk.CTkFrame):
    def __init__(self, master: group_gen_frame, controller: group_gen_frame):
        super().__init__(master)

        self.logger = logging.getLogger(loggers.group_gen.name)

        cours_data_frame = CoursDataFrame(self)
        cours_data_frame.grid(row=0, column=0, padx=5, pady=5, sticky='nswe')

class CoursDataFrame(ctk.CTkFrame):
    def __init__(self, master: DataBarFrame):
        super().__init__(master)

        cours_name_label = ctk.CTkLabel(self, text=f"Predmet: {gui_settings.cours_name}")
        cours_name_label.grid(row=0, column=0, padx=5, pady=(5,0), sticky='w')

        cours_number_label = ctk.CTkLabel(self, text=f"Smjer: {gui_settings.cours_number}")
        cours_number_label.grid(row=1, column=0, padx=5, pady=0, sticky='w')

        year_label = ctk.CTkLabel(self, text=f"Ak.God.: {gui_settings.acad_year}")
        year_label.grid(row=2, column=0, padx=5, pady=(0,5), sticky='w')