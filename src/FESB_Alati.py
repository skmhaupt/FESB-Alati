# from new_gui.app_frame import App
from scripts.startup import setup_data_dir, setup_logger, loggers
from scripts.error_logging import append_error_note
from new_gui.app_frame import App

import sys, logging

def main():
    try:
        setup_logger()
        logger = logging.getLogger(loggers.root.name)
        logger.info("Logger is ready!")
        
        setup_data_dir(logger)

        app = App()
        app.mainloop()
        
        if app.fatal_error:
            raise app.fatal_error

    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:
        append_error_note(e, "main()")
        logger.exception(f"Error: {e}. Full Traceback")
        sys.exit("Unexpected error")
    finally:
        logger.info("Closing program.")

if __name__ == "__main__":
    main()