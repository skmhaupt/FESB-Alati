from typing import TYPE_CHECKING
import new_gui.settings as gui_settings
import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.group_gen import group_gen_frame

class ScraperFrame(ctk.CTkFrame):
    def __init__(self, master: group_gen_frame, controller: group_gen_frame):
        super().__init__(master)

        self.controller = controller

        logger = logging.getLogger("my_app.group_gen.scraper")
        logger.setLevel("INFO")

        self.grid_columnconfigure((0, 4), weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.scraper_label =  ctk.CTkLabel(self, text="Preuzimanje rasporeda studenata:", font=("Arial", 16))
        self.scraper_label.grid(row=0, column=1, padx=10, pady=(20,0))