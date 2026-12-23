from new_sort.setup.load_file import LoadStudentsFile
from scripts.error_logging import append_error_note
from new_gui.util import BrowseAction
from scripts.startup import loggers
from typing import TYPE_CHECKING
from tkinter import messagebox
from os import path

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

        user_input_frame = UserInputFrame(self, logger)
        user_input_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="we")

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
    def __init__(self, master, height, logger: logging.Logger):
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
        print(f"Total number of students:  {gui_settings.total_students_number}")
        total_students_number_label = ctk.CTkLabel(self, text=f"Ukupan broj studenata: {gui_settings.total_students_number}")
        total_students_number_label.grid(row=0, column=0, padx=10, pady=15, sticky="w")

        entry_row = ctk.CTkFrame(self, fg_color="transparent")
        entry_row.grid(row=1, column=0, padx=10, pady=0, sticky="w")

        entry_label = ctk.CTkLabel(entry_row, text="Ulazna datoteka:")
        entry_label.pack(side="left", padx=(0, 8))

        self.csv_file_entry = ctk.CTkEntry(entry_row, width=300, placeholder_text=".csv datoteka")
        self.csv_file_entry.configure(state="readonly")
        self.csv_file_entry.pack(side="left", padx=(0, 8))

        browse_button = ctk.CTkButton(entry_row,width=60 , text="Pretrazi", command=lambda:BrowseAction(("CSV Files", "*.csv"),self.csv_file_entry,logger))
        browse_button.pack(side="left")

        upload_button = ctk.CTkButton(self,width=125 , text="Ucitaj datoteku", command=self.UploadAction)
        upload_button.grid(row=2, column=0, padx=10, pady=15)


    def UploadAction(self):
        logger = logging.getLogger("my_app.group_gen.participants")

        try:
            input_csv_file = self.csv_file_entry.get()
            if input_csv_file.endswith(".csv"):
                logger.info(f"File to upload: {input_csv_file}")
            elif(input_csv_file==""):
                logger.warning("No .csv file selected befor uploading.")
                raise ValueError("Nije zadana .csv datoteka.")
                return
            else:
                logger.warning("Input file is not a .csv file.")
                raise ValueError("Zadana neispravna datoteka.")
                return
        except ValueError as e:
            logger.warning("No .csv file selected befor uploading.")
            messagebox.showerror("Greska u unosu.", str(e))
            return

        try:
            new_path, total_students_number = LoadStudentsFile(new_file=input_csv_file)
            gui_settings.csv_file = new_path
            gui_settings.total_students_number = total_students_number
            self.controller.frames[RecapFrame].csv_file_name_label.configure(text=f"Ucitana datoteka: {path.basename(new_path)}")
            self.controller.frames[RecapFrame].total_students_number_label.configure(text=f"Broj studenta: {total_students_number}")
            self.controller.show_frame(RecapFrame)

        except Exception as e:
            append_error_note(e, "ParticipantsFrame.UploadAction()")
            logger.exception(f"Error: {e}. Partial Traceback")
            raise
