from new_gui.UI_elements.file_entry import FileEntryFrame
from utility.load_file import LoadRepeatsFile
from utility.error_logging import append_error_note
from utility.startup import loggers
from typing import TYPE_CHECKING
from os import path

import new_gui.settings as gui_settings
import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.group_gen.group_gen_frame import GroupGenFrame

class RepeatsFrame(ctk.CTkFrame):
    def __init__(self, master, controller: GroupGenFrame):
        super().__init__(master)

        self.controller = controller

        self.grid_columnconfigure(0, weight=1)

        row_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_frame.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")

        section_title_label = ctk.CTkLabel(row_frame, text="Ponavljaci", font=("Helvetica", 24, "bold"))
        section_title_label.pack(side="left", padx=(0, 8))

        previous_btn = ctk.CTkButton(
            row_frame,
            text="NAZAD",
            width=36,
            command=lambda: controller.ChangeFrame("participants")
        )
        previous_btn.pack(side="left", padx=(30,0))

        row_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_frame.grid(row=1, column=0, columnspan=3, padx=10, pady=(15,0), sticky="w")

        description_label = ctk.CTkLabel(row_frame, justify="left", text="Ovaj korak nije obavezan.\nUkoliko se ne zeli voditi evidencija ili osloboditi ponavljace moze se preskociti.")
        description_label.pack(side="left", padx=(5, 8),pady=(0, 5))

        next_btn = ctk.CTkButton(
            row_frame,
            text="PRESKOCI",
            width=36,
            command=lambda: controller.ChangeFrame("define_groups")
        )
        next_btn.pack(side="left", padx=(30,0), pady=(0, 5))

        user_input_frame = UserInputFrame(self, height=100)
        user_input_frame.grid(row=2, column=0, padx=10, pady=(0, 10), sticky="we")

        self.frames = {}
        
        for FrameClass in (BlankFrame, RecapFrame):
            frame = FrameClass(master=self, height=50)
            self.frames[FrameClass] = frame
            frame.grid(row=3, column=0, padx=10, pady=(0, 15), sticky="nsew")

        self.show_frame(BlankFrame)

    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()


class BlankFrame(ctk.CTkFrame):
    def __init__(self, master, height):
        super().__init__(master, height=height)


class RecapFrame(ctk.CTkFrame):
    def __init__(self, master: RepeatsFrame, height):
        super().__init__(master, height=height)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        recap_label = ctk.CTkLabel(self, text="Ucitani podatci:", font=("Helvetica", 16))
        recap_label.grid(row=0, column=0, padx=20, pady=(10, 0), sticky="w")

        subframe = ctk.CTkFrame(self)
        subframe.grid(row=1, column=0, padx=10, pady=(5, 10),sticky="nsew")

        subframe.grid_columnconfigure(0, weight=1)

        self.xlsx_file_name_label = ctk.CTkLabel(subframe, text="Trenutno nije ucitana .xlsx datoteka!", font=("Helvetica", 14))
        self.xlsx_file_name_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        next_btn = ctk.CTkButton(
            subframe,
            text="DALJE",
            width=36,
            command=lambda: master.controller.ChangeFrame("define_groups")
        )
        next_btn.grid(row=2, column=0, padx=40, pady=(5, 10), sticky="")


class UserInputFrame(ctk.CTkFrame):
    def __init__(self, master: RepeatsFrame, height):
        super().__init__(master, height=height)

        self.grid_columnconfigure(0, weight=1)

        self.logger = logging.getLogger(loggers.group_gen_repeats.name)
        
        self.controller = master

        repeat_options_frame = RepeatsOptionsFrame(self)
        repeat_options_frame.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="we")

        description_1_label = ctk.CTkLabel(self, text="Za ulaznu datoteku se koristi tablica prosle Ak.God. ili tablica ponavljaca.")
        description_1_label.grid(row=2, column=0, columnspan=3, padx=15, pady=(15,0), sticky="w")

        entry_frame = FileEntryFrame(self, extension=".xlsx", logger=self.logger)
        entry_frame.grid(row=3, column=0, padx=10, pady=(0, 15), sticky="we")

    def LoadData(self, input_xlsx_file):
        try:
            new_path = LoadRepeatsFile(new_file=input_xlsx_file)
            gui_settings.xlsx_file = new_path
            self.controller.frames[RecapFrame].xlsx_file_name_label.configure(text=f"Ucitana datoteka: {path.basename(new_path)}")
            self.controller.show_frame(RecapFrame)

        except Exception as e:
            append_error_note(e, "RepeatsFrame.UploadAction()")
            self.logger.exception(f"Error: {e}. Partial Traceback")
            raise


class RepeatsOptionsFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        # self.grid_rowconfigure(1, weight=1)

        row_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_frame.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        exempt_label = ctk.CTkLabel(row_frame, text='Osloboditi ponavljace:')
        exempt_label.pack(side="left", padx=(0, 8))

        exempt_checkbox = ctk.CTkCheckBox(row_frame, text='', command=self.toggle_rules_window, variable=gui_settings.exempting_students, onvalue=True, offvalue=False)
        exempt_checkbox.pack(side="left")

        exempt_label.bind("<Button-1>", lambda event: exempt_checkbox.toggle())

        self.subframes = {}
                
        for FrameClass in (BlankFrame, RepeatsRulesFrame):
            frame = FrameClass(master=self, height=50)
            self.subframes[FrameClass] = frame
            frame.grid(row=1, column=0, padx=10, pady=(0,10), sticky="nesw")

        self.toggle_rules_window()   #On startup this will hide rules

    def toggle_rules_window(self):
        if gui_settings.exempting_students.get():
            frame = self.subframes[RepeatsRulesFrame]
        else:
            frame = self.subframes[BlankFrame]
        frame.tkraise()


class RepeatsRulesFrame(ctk.CTkFrame):
    def __init__(self, master, height):
        super().__init__(master, height=height)

        self.grid_columnconfigure(0, weight=1)

        row_1_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_1_frame.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        passed_exemption_label = ctk.CTkLabel(row_1_frame, text='Oslobođeni ako su položili prethodne godine:')
        passed_exemption_label.pack(side="left", padx=(0, 8))

        passed_exemption_checkbox = ctk.CTkCheckBox(row_1_frame, text='', width=24, variable=gui_settings.freed_if_passed_last, onvalue=True, offvalue=False)
        passed_exemption_checkbox.pack(side="left")

        row_2_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_2_frame.grid(row=1, column=0, padx=10, pady=(0,10), sticky="w")

        conditional_exemption_label = ctk.CTkLabel(row_2_frame, text='Takoder oslobođeni ako su položili barem')
        conditional_exemption_label.pack(side="left", padx=(0, 8))

        v_num_passes = (self.register(self.num_passes_callback))
        num_of_needed_passes_entry = ctk.CTkEntry(row_2_frame, width=35, justify='center', validate='all', validatecommand=(v_num_passes, '%P'))
        num_of_needed_passes_entry.pack(side="left", padx=(0, 8))
        num_of_needed_passes_entry.insert(0, gui_settings.num_of_needed_passes)

        conditional_exemption_label_ending = ctk.CTkLabel(row_2_frame, text='puta.')
        conditional_exemption_label_ending.pack(side="left")

    def num_passes_callback(self, P):
        if str.isdigit(P):
            gui_settings.num_of_needed_passes = int(P)
            return True
        elif P == '':
            gui_settings.num_of_needed_passes = 0
            return True
        else: return False