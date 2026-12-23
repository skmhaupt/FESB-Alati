from customtkinter import filedialog
from typing import TYPE_CHECKING
from tkinter import messagebox

import customtkinter as ctk
import logging

if TYPE_CHECKING:
    from new_gui.group_gen.participants_frame import ParticipantsFrame

class FileEntryFrame(ctk.CTkFrame):
    def __init__(self, master: ParticipantsFrame, extension:str, logger: logging.Logger):
        super().__init__(master)

        self.controller = master
        self.logger = logger
        
        self.grid_columnconfigure(0, weight=1)

        row_frame = ctk.CTkFrame(self, fg_color="transparent")
        row_frame.grid(row=0, column=0, padx=10, pady=(15, 0), sticky="")

        entry_label = ctk.CTkLabel(row_frame, text="Ulazna datoteka:")
        entry_label.pack(side="left", padx=(0, 8))
        entry_label.bind("<Button-1>", lambda event:self.BrowseAction(("Files", f"*{extension}")))

        self.file_entry = ctk.CTkEntry(row_frame, width=450, placeholder_text=f"{extension} datoteka")
        self.file_entry.configure(state="readonly")
        self.file_entry.pack(side="left", padx=(0, 8))
        self.file_entry.bind("<Button-1>", lambda event:self.BrowseAction(("Files", f"*{extension}")))

        browse_button = ctk.CTkButton(
            row_frame,
            text="Pretrazi",
            width=60 ,
            command=lambda:self.BrowseAction(("Files", f"*{extension}"))
        )
        browse_button.pack(side="left")


        upload_button = ctk.CTkButton(
            self,
            text="Ucitaj datoteku",
            width=60,
            command=lambda:self.UploadAction(extension)
        )
        upload_button.grid(row=1, column=0, padx=10, pady=15)


    def UploadAction(self, extension:str):
        try:
            input_file = self.file_entry.get()
            if input_file.endswith(f"{extension}"):
                self.logger.info(f"File to upload: {input_file}")
            elif(input_file==""):
                self.logger.warning("No file selected befor uploading.")
                raise ValueError("Nije zadana datoteka.")
                return
            else:
                self.logger.warning(f"Input file is not a {extension} file.")
                raise ValueError(f"Zadana neispravna datoteka. Potrebna je {extension} datoteka!")
                return
        except ValueError as e:
            messagebox.showerror("Greska u unosu.", str(e))
            return

        self.controller.LoadData(input_file)
       

    def BrowseAction(self, file_types:tuple[str,str]):
            filename = filedialog.askopenfilename(filetypes=[file_types])
            self.file_entry.configure(state="normal")
            self.file_entry.delete(0, "end")
            self.file_entry.insert(0,filename)
            self.file_entry.configure(state="readonly")
            self.logger.info(f"Selected file: {filename}")
