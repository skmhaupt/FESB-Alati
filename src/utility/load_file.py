from utility.error_logging import append_error_note
from utility.startup import loggers
from pathlib import Path
from shutil import copy
# from os import path

import logging, glob


def LoadStudentsFile(new_file: str) -> tuple[str,int]:
    logger = logging.getLogger(loggers.new_sort_setup.name)

    try:
        _delete_old_file(extension=".csv", logger=logger)
        new_path = _copy_new_file(new_file, logger)
        total_students_number = _get_participants_recap(new_path, logger)
        return (new_path, total_students_number)
    except Exception as e:
        append_error_note(e, "new_sort.setup.LoadStudentsFile()")
        raise


def LoadRepeatsFile(new_file: str) -> str:
    logger = logging.getLogger(loggers.new_sort_setup.name)

    try:
        _delete_old_file(extension=".xlsx", logger=logger)
        new_path = _copy_new_file(new_file, logger)
        return new_path
    except Exception as e:
        append_error_note(e, "new_sort.setup.LoadStudentsFile()")
        raise
    

def _delete_old_file(extension: str, logger: logging.Logger):
    #get path to old existing .csv file and delete it
    try:
        fpath: Path = ""
        fpaths: list = glob.glob(f"data/*{extension}")
        if(len(fpaths) == 0):
            logger.info(f"No old {extension} file found!")
        elif(len(fpaths) > 1):    # this is unexpected and schould ony happen if there is a bug
            logger.critical(f"Found {len(fpaths)} {extension} files, there has to be only one!")
            for fpath in fpaths:
                logger.critical(f"Erasing {fpath}")
                delpath = Path(fpath)
                delpath.unlink()
        else:
            fpath = Path(fpaths[0])
            fpath.unlink()
            logger.info(f"Deleted old {extension} file {fpath}!")
    except Exception as e:
        logger.critical(f"Failed to delete old {extension} file {fpath}")
        append_error_note(e, "delete_old_file()")
        raise


def _copy_new_file(new_file, logger) -> str:
    fpath = Path(new_file)
    try:
        new_path = copy(fpath, "data/")
        logger.info(f"Copied new file: {fpath}!")
        return new_path
    except Exception as e:
        logger.critical(f"Failed to copy new file: {fpath}!")
        append_error_note(e, "copy_new_file()")
        raise


def _get_participants_recap(path: str, logger: logging.Logger) -> tuple[str,int]:
    try:
        with open(path) as f:
            rows = sum(1 for line in f)
        total_students_number = rows - 1
    except Exception as e:
        logger.critical(f"Failed to get recap on new csv file!")
        append_error_note(e, "get_recap()")
        raise
    return total_students_number