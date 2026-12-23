from utility.startup import loggers
from typing import TYPE_CHECKING
from tkinter import messagebox

import new_gui.settings as gui_settings
import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.group_gen.group_gen_frame import GroupGenFrame

class DefineGroupsFrame(ctk.CTkFrame):
    def __init__(self, master, controller: GroupGenFrame):
        super().__init__(master)

        self.controller = controller

        logger = logging.getLogger(loggers.group_gen_define_groups.name)
        

        self.grid_columnconfigure(0, weight=1)

        row_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_frame.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")

        section_title_label = ctk.CTkLabel(row_frame, text="Grupe", font=("Helvetica", 24, "bold"))
        section_title_label.pack(side="left", padx=(0, 8))

        previous_btn = ctk.CTkButton(
            row_frame,
            text="NAZAD",
            width=36,
            command=lambda: controller.ChangeFrame("repeats")
        )
        previous_btn.pack(side="left")

        self.user_input_frame = UserInputFrame(self, logger)
        self.user_input_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="we")

        self.frames = {}
        
        for FrameClass in (BlankFrame, RecapFrame):
            frame = FrameClass(self,height=50, logger=logger)
            self.frames[FrameClass] = frame
            frame.grid(row=2, column=0, padx=10, pady=(0, 15), sticky="nsew")

        self.show_frame(BlankFrame)


    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()


class BlankFrame(ctk.CTkFrame):
    def __init__(self, master, height):
        super().__init__(master, height=height)


class RecapFrame(ctk.CTkFrame):
    def __init__(self, master: DefineGroupsFrame, height, logger: logging.Logger):
        super().__init__(master, height=height)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)


        recap_label = ctk.CTkLabel(self, text="Ucitani podatci:", font=("Helvetica", 16))
        recap_label.grid(row=0, column=0, padx=20, pady=(10, 0), sticky="w")

        subframe = ctk.CTkFrame(self)
        subframe.grid(row=1, column=0, padx=10, pady=(5, 10),sticky="nsew")

        subframe.grid_columnconfigure(0, weight=1)

        self.csv_file_name_label = ctk.CTkLabel(subframe, text="Trenutno nije ucitana .csv datoteka!", font=("Helvetica", 14))
        self.csv_file_name_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")

        self.total_students_number_label = ctk.CTkLabel(subframe, text="Trenutno nije ucitana .csv datoteka!", font=("Helvetica", 14))
        self.total_students_number_label.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")

        home_btn = ctk.CTkButton(
            subframe,
            text="DALJE",
            fg_color="transparent",
            width=36,
            command=lambda: master.controller.ChangeFrame("repeats")
        )
        home_btn.grid(row=2, column=0, padx=40, pady=(5, 10), sticky="e")


class UserInputFrame(ctk.CTkFrame):
    def __init__(self, master: DefineGroupsFrame, logger: logging.Logger):
        super().__init__(master)

        self.controller = master

        # self.grid_columnconfigure(1, weight=1)
        self.total_students_number_label = ctk.CTkLabel(self, text=f"Ukupan broj studenata: {gui_settings.total_students_number}")
        self.total_students_number_label.grid(row=0, column=0, padx=10, pady=15, sticky="w")

    def UpdateNumOfStudentsLabel(self):
        self.total_students_number_label.configure(text=f"Ukupan broj studenata: {gui_settings.total_students_number}")

