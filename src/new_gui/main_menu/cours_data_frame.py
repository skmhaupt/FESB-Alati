from scripts.error_logging import append_error_note
from scripts.startup import loggers

import new_gui.settings as gui_settings
import customtkinter as ctk
import logging, re, json


class CoursDataFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        self.logger = logging.getLogger(loggers.main_menu.name)

        self.grid_columnconfigure((0, 4), weight=1)
        self.grid_rowconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Podatci o predmetu:", font=("Arial", 16))
        title.grid(row=0, column=1, padx=10, pady=(20,0))
        
        self.cours_name_frame = CoursNameFrame(self)
        self.cours_name_frame.grid(row=1, column=1, padx=(10,5), pady=(0,20))

        self.cours_number_frame = CoursNumberFrame(self)
        self.cours_number_frame.grid(row=1, column=2, padx=5, pady=(0,20))

        self.year_frame = YearFrame(self)
        self.year_frame.grid(row=1, column=3, padx=(5,10), pady=(0,20))

        self.logger.info('Loading startup cours data.')
        self.LoadStartupCoursData()


    def LoadStartupCoursData(self):
        if not gui_settings.cours_name=='':
            self.cours_name_frame.cours_name_entry.insert(0,gui_settings.cours_name)
        if not gui_settings.cours_number=='':
            self.cours_number_frame.cours_number_entry.insert(0,gui_settings.cours_number)
        if not gui_settings.acad_year=='':
            self.year_frame.year_entry.insert(0,gui_settings.acad_year)


    def SetEntries(self):
        self.cours_name_frame.cours_name_entry.delete(0, 'end')
        self.cours_name_frame.cours_name_entry.insert(0,gui_settings.cours_name)
        self.cours_number_frame.cours_number_entry.delete(0, 'end')
        self.cours_number_frame.cours_number_entry.insert(0,gui_settings.cours_number)
        self.year_frame.year_entry.delete(0, 'end')
        self.year_frame.year_entry.insert(0,gui_settings.acad_year)
        self.logger.info('Cours entries set with internal data.')


    def GetEntries(self):
        gui_settings.cours_name = self.cours_name_frame.cours_name_entry.get()
        gui_settings.cours_number = self.cours_number_frame.cours_number_entry.get()
        gui_settings.acad_year = self.year_frame.year_entry.get()


    def SaveData(self):
        self.logger.info('Saving cours data from entry...')
        self.logger.debug(f'cours data: {gui_settings.cours_name} - {gui_settings.cours_number}; {gui_settings.acad_year}')
        
        self.GetEntries()

        try:    
            with open('data/data.json', 'r') as file:
                data:dict[str:str] = json.load(file)
            data['cours'] = gui_settings.cours_name
            data['cours_number'] = gui_settings.cours_number
            data['acad_year'] = gui_settings.acad_year

            json_object = json.dumps(data, indent=4)
            with open("data/data.json", "w") as file:
                file.write(json_object)

            self.logger.info(f"Data saved to data.json.")

        except Exception as e:
            self.logger.critical('Failed saving data!')
            append_error_note(e, "MainMenu.save_data()")
            self.logger.exception(f"Error: {e}. Partial Traceback")
            raise


class CoursNameFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        cours_name_label = ctk.CTkLabel(self, text='Predmet:')
        cours_name_label.grid(row=0, column=0, padx=(10, 5), pady=10, sticky='w')
        self.cours_name_entry = ctk.CTkEntry(self, placeholder_text='npr: PDS, SDOS, itd.')
        self.cours_name_entry.grid(row=0, column=1, padx=(0, 10), pady=10, sticky='e')


class CoursNumberFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        cours_number_label = ctk.CTkLabel(self, text='Smjer:')
        cours_number_label.grid(row=0, column=1, padx=(10, 5), pady=10, sticky='w')
        self.cours_number_entry = ctk.CTkEntry(self, placeholder_text='npr: 112, 222 itd.')
        self.cours_number_entry.grid(row=0, column=2, padx=(0, 10), pady=10, sticky='e')


class YearFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        validate_year = (self.register(self.YearCallback))
        year_label = ctk.CTkLabel(self, text='Akademska godina:')
        year_label.grid(row=0, column=4, padx=(10, 5), pady=10, sticky='w')
        self.year_entry = ctk.CTkEntry(self, validate='all', validatecommand=(validate_year, '%P'))
        self.year_entry.grid(row=0, column=5, padx=(0, 10), pady=10, sticky='e')
        self.year_entry.configure(placeholder_text='npr: yyyy/yy')


    def YearCallback(self, P):
        if P == 'npr: yyyy/yy': return True
        if re.fullmatch('[0-9]{0,3}', P): return True
        elif re.fullmatch('[0-9]{4}', P):
            year2 = int(P[-2:])+1
            self.year_entry.after(1, lambda: self.year_entry.insert(4,f'/{year2:02d}'))
            return True
        elif len(P)==6:
            self.year_entry.after(1, lambda: self.year_entry.delete(3,ctk.END))
            return True
        elif re.fullmatch('[0-9]{4}/[0-9]{2}', P): 
            return True
        else: return False