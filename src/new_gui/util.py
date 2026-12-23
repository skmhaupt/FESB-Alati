from shutil import copy, move
from pathlib import Path

import gui.settings as settings
import customtkinter as ctk
import os, logging, glob


def ValidateDate(date:str, logger:logging.Logger)->list:
        if not len(date.split('.'))==3:
            return [False, None, None, None]
        dd, mm, yyyy = date.split('.')
        if not dd.isdigit() or not 0 < int(dd) <= 31:
            logger.warning(f'Error with dd: {dd}')
            return [False, None, None, None]
        elif not mm.isdigit() or not 0 < int(mm) <= 12:
            logger.warning(f'Error with mm: {mm}')
            return [False, None, None, None]
        elif not yyyy.isdigit() or not 2024 < int(yyyy) < 2100:
            logger.warning(f'Error with yyyy: {yyyy}')
            return [False, None, None, None]
        else:
            return [True, int(dd), int(mm), int(yyyy)]

        
def CopyAndRename(srcpath: str, dstname: str):
    dest_dir = Path.home() / "Downloads"
    #srcfile = f"data/{srcname}"
    srcname = os.path.basename(srcpath)
    copy(srcpath, dest_dir)

    if not settings.cours_name: settings.cours_name = "predmet"
    if not settings.cours_number: settings.cours_number = "smjer"
    if not settings.acad_year: settings.acad_year = "yyyy/yy"

    acad_year1, acad_year2 = str.split(settings.acad_year,'/',1)
    
    new_name = f"{dest_dir}/{settings.cours_name}-{settings.cours_number}-{acad_year1}_{acad_year2}-{dstname}.xlsx"
    name, extension = os.path.splitext(new_name)
    if not os.path.isfile(new_name):
        move(f"{dest_dir}/{srcname}", new_name)
    else:
        i = 1
        new_name = f"{name}({i}){extension}"
        while os.path.isfile(new_name):
            i += 1
            new_name = f"{name}({i}){extension}"
        move(f"{dest_dir}/{srcname}", new_name)