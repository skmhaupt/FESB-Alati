from new_gui.UI_elements.file_entry import FileEntryFrame
from new_sort.setup.load_file import LoadStudentsFile
from scripts.error_logging import append_error_note
from scripts.startup import loggers
from typing import TYPE_CHECKING
from os import path

import new_gui.settings as gui_settings
import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.group_gen.group_gen_frame import GroupGenFrame

class ParticipantsFrame(ctk.CTkFrame):
    def __init__(self, master, controller: GroupGenFrame):
        super().__init__(master)

        self.controller = controller

        self.logger = logging.getLogger(loggers.group_gen_participants.name)

        self.grid_columnconfigure(0, weight=1)

        section_title_label = ctk.CTkLabel(self, text="Sudionici", font=("Helvetica", 24, "bold"))
        section_title_label.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")

        user_input_frame = FileEntryFrame(self, extension=".csv", logger=self.logger)
        user_input_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="we")

        self.frames = {}
        
        for FrameClass in (BlankFrame, RecapFrame):
            frame = FrameClass(self, height=50)
            self.frames[FrameClass] = frame
            frame.grid(row=2, column=0, padx=10, pady=(0, 15), sticky="nsew")

        self.show_frame(BlankFrame)

    def LoadData(self, input_csv_file):
        try:
            new_path, total_students_number = LoadStudentsFile(new_file=input_csv_file)
            gui_settings.csv_file = new_path
            gui_settings.total_students_number = total_students_number
            self.frames[RecapFrame].csv_file_name_label.configure(text=f"Ucitana datoteka: {path.basename(new_path)}")
            self.frames[RecapFrame].total_students_number_label.configure(text=f"Broj studenta: {total_students_number}")
            self.show_frame(RecapFrame)
        except Exception as e:
            append_error_note(e, "ParticipantsFrame.UploadAction()")
            self.logger.exception(f"Error: {e}. Partial Traceback")
            raise

    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()


class BlankFrame(ctk.CTkFrame):
    def __init__(self, master, height):
        super().__init__(master, height=height)


class RecapFrame(ctk.CTkFrame):
    def __init__(self, master: ParticipantsFrame, height):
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

        next_btn = ctk.CTkButton(
            subframe,
            text="DALJE",
            width=36,
            command=lambda: master.controller.ChangeFrame("repeats")
        )
        next_btn.grid(row=2, column=0, padx=40, pady=(5, 10), sticky="")
