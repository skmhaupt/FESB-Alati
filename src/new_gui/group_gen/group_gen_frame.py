from new_gui.group_gen.define_groups_frame import DefineGroupsFrame
from new_gui.group_gen.participants_frame import ParticipantsFrame
from new_gui.group_gen.data_bar_frame import DataBarFrame
from new_gui.group_gen.scraper_frame import ScraperFrame
from new_gui.group_gen.repeats_frame import RepeatsFrame
from utility.startup import loggers
from typing import TYPE_CHECKING
from PIL import Image

import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.app_frame import App

class GroupGenFrame(ctk.CTkFrame):
    def __init__(self, master: App, controller: App):
        super().__init__(master)

        # self.controller = controller    #Is this needed?

        self.logger = logging.getLogger(loggers.group_gen.name)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        label_title = ctk.CTkLabel(self, text="Grupe", font=("Arial", 26, "bold"))
        label_title.grid(row=0, column=0, padx=10, pady=(20, 10), sticky="we")

        home_icon = ctk.CTkImage(
            Image.open("new_gui/assets/home_light.png"),
            Image.open("new_gui/assets/home_dark.png"),
            size=(24, 24)
        )
        home_btn = ctk.CTkButton(
            self,
            text="",
            image=home_icon,
            fg_color="transparent",
            width=36,
            command=lambda: controller.ChangeFrame("main_menu")
        )
        home_btn.grid(row=0, column=0, padx=40, pady=(20, 10), sticky="e")

        self.data_bar_frame = DataBarFrame(self,self)
        self.data_bar_frame.grid(row=1, column=0, padx=10, pady=5, sticky="we")

        self.frames = {}

        for FrameClass in (ParticipantsFrame, RepeatsFrame, DefineGroupsFrame, ScraperFrame):
            frame = FrameClass(master=self, controller=self)
            self.frames[FrameClass] = frame
            frame.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

        self.show_frame(ParticipantsFrame)


    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()


    def ChangeFrame(self, frame: str):
        if frame == "participants":
            self.show_frame(ParticipantsFrame)
        elif frame == "repeats":
            self.show_frame(RepeatsFrame)
        elif frame == "define_groups":
            define_groups_frame: DefineGroupsFrame = self.frames[DefineGroupsFrame]
            define_groups_frame.user_input_frame.UpdateNumOfStudentsLabel()
            self.show_frame(DefineGroupsFrame)
        elif frame == "scraper":
            self.show_frame(ScraperFrame)
        elif frame == "":
            pass