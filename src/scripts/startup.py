from scripts.error_logging import append_error_note
from new_sort import settings as sort_settings
from new_gui import settings as gui_settings
from pathlib import Path

import logging, logging.config, json

global loggers


class CustomFormatter(logging.Formatter):
    """Logging Formatter to add colors and count warning / errors"""

    grey = "\x1b[38m"
    yellow = "\x1b[33m"
    red = "\x1b[31;4m"
    bold_red = "\x1b[31;4;1m"
    reset = "\x1b[0m"
    format = "{asctime:<28} - {name:<18} - {levelname:<10}- {message:<43} ({filename}:{lineno})"

    FORMATS = {
        logging.DEBUG: grey + format + reset,
        logging.INFO: grey + format + reset,
        logging.WARNING: yellow + format + reset,
        logging.ERROR: red + format + reset,
        logging.CRITICAL: bold_red + format + reset
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt,style="{")
        return formatter.format(record)


class LoggerInfo:
    def __init__(self, name: str, level: str):
        self.name = name
        self.level = level
        logger = logging.getLogger(name)
        logger.setLevel(level)


class Loggers:
    def __init__(self):
        self.root = LoggerInfo(name="my_app", level="INFO")

        self.main_menu = LoggerInfo(name="my_app.main_menu", level="INFO")

        self.scraper = LoggerInfo(name="my_app.scraper", level="INFO")

        self.group_gen = LoggerInfo(name="my_app.group_gen", level="INFO")
        self.group_gen_participants = LoggerInfo(name="my_app.group_gen.participants", level="INFO")
        self.group_gen_repeats = LoggerInfo(name="my_app.group_gen.repeats", level="INFO")
        self.group_gen_define_groups = LoggerInfo(name="my_app.group_gen.define_groups", level="INFO")

        self.new_sort = LoggerInfo(name="my_app.new_sort", level="INFO")
        self.new_sort_setup = LoggerInfo(name="my_app.new_sort.setup", level="INFO")


loggers = Loggers()


def setup_logger():
    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "simple": {
                "format": "{levelname} - {name}: {message}",
                "style":"{"
            }
        },
        "handlers": {
            "stdout": {
                "class": "logging.StreamHandler",
                #"formatter": "simple",
                "stream": "ext://sys.stdout"
            },
            "debug_rotating_file_handler": {
                "class": "logging.handlers.RotatingFileHandler",
                "mode": "a",
                "filename": "debug.log",
                "maxBytes": 150000,
                "backupCount": 3,
                "encoding":"utf-8"
            }
        },
        "loggers": {
            "root": {"level": "DEBUG", "handlers": ["stdout", "debug_rotating_file_handler"]}
        }
    }
    logging.config.dictConfig(config=logging_config)
    ch = logging.getHandlerByName("stdout")
    ch1 = logging.getHandlerByName("debug_rotating_file_handler")
    ch.setFormatter(CustomFormatter())
    ch1.setFormatter(CustomFormatter())

    
def setup_data_dir(logger: logging.Logger):
    try:
        Path("data").mkdir(exist_ok=True)
        Path("data/timetables").mkdir(exist_ok=True)
        Path("data/group_finder").mkdir(exist_ok=True)
        Path("data/group_finder/timetables").mkdir(exist_ok=True)
    except Exception as e:
        logger.critical("Unexpected error during data dir setup!")
        append_error_note(e, "setup_data_dir()")
        raise


def init_settings(logger: logging.Logger):
    try:
        sort_settings.init()
        gui_settings.init()
        load_old_session_data(logger)
    except Exception as e:
        logger.critical("Unexpected error during settings init!")
        append_error_note(e, "init_settings()")
        raise


def load_old_session_data(logger: logging.Logger):
    #Expected data is dict {"cours", "cours_number", "acad_year", "startdate", "enddate"}
    try:
        logger.info("Loading data.json...")
        with open("data/data.json", "r") as file:
            data:dict[str:str] = json.load(file)
            gui_settings.cours_name = data["cours"]
            gui_settings.cours_number = data["cours_number"]
            gui_settings.acad_year = data["acad_year"]
            gui_settings.start_date = data["start_date"]
            gui_settings.end_date = data["end_date"]
        logger.debug(f"Loaded values: {gui_settings.cours_name}, {gui_settings.cours_number}, {gui_settings.acad_year}, {gui_settings.start_date}, {gui_settings.end_date}")
        logger.info("Data loaded from data.json.")

    # if no data.json file is found set default values
    except FileNotFoundError:
        logger.warning("The file 'data/data.json' was not found.")
        logger.info(f"Creating default data.json file.")
        logger.debug(f"Creating default data json with: {gui_settings.default_data_json}")
        data = gui_settings.default_data_json
        json_object = json.dumps(data, indent=4)
        with open("data/data.json", "w") as file:
            file.write(json_object)
        pass

    except IOError as e:
        logger.critical("Error opening data.json file!")
        append_error_note(e, "load_old_session_data()")
        raise
    except Exception as e:
        logger.critical("Unexpected error with data.jsonfile !")
        append_error_note(e, "load_old_session_data()")
        raise