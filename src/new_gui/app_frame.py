from new_gui.main_menu.main_menu_frame import MainMenuFrame
from new_gui.group_gen.group_gen_frame import GroupGenFrame
from scripts.startup import init_settings, loggers

from tkinter import messagebox

import customtkinter as ctk
import logging

global current_theme
current_theme = "new_gui/themes/cherry.json"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        logger = logging.getLogger(loggers.root.name)

        self.fatal_error = None

        init_settings(logger)
        
        self.title("FESB Alati")
        # self.geometry("500x300")
        #self.resizable(False, False)
        ctk.set_appearance_mode("System")

        ctk.set_default_color_theme(current_theme)
        ctk.ThemeManager.theme["CTkFont"]["size"] = 16
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.frames = {}

        for FrameClass in (MainMenuFrame, GroupGenFrame):
            frame = FrameClass(master=self, controller=self)
            self.frames[FrameClass] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(MainMenuFrame)


    # Global catcher for all exceptions bubbling up from any file
    def report_callback_exception(self, exc, val, tb):
        messagebox.showerror(f"Fatal error: {exc.__name__}", f"Neocekivana pogreska\n{exc.__name__}: {val}")
        self.fatal_error = val
        self.destroy()


    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()


    def ChangeFrame(self, frame: str):
        if frame == 'main_menu':
            self.show_frame(MainMenuFrame)
        elif frame == 'group_gen':
            self.show_frame(GroupGenFrame)
        elif frame == 'table_gen':
            pass
        elif frame == 'appts_gen':
            pass

    def build_main_ui(self, app):
        for widget in app.winfo_children():
            if not isinstance(widget, ctk.CTkToplevel):
                widget.destroy()
                
        app.frames = {}

        for FrameClass in (MainMenuFrame, GroupGenFrame):
            frame = FrameClass(master=app, controller=app)
            app.frames[FrameClass] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        app.show_frame(MainMenuFrame)
