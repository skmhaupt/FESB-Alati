def append_error_note(exc: BaseException, text: str, sep: str = " -> ") -> None:
    if getattr(exc, "__notes__", None):
        exc.__notes__[0] = f"{text}{sep}" + exc.__notes__[0]
    else:
        exc.add_note(text)