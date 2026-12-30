

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LibraryRekordboxExportRequestAutoCratesItem(enum.StrEnum):
    GENRE = "genre"
    BPM = "bpm"
    KEY = "key"

    def visit(
        self,
        genre: typing.Callable[[], T_Result],
        bpm: typing.Callable[[], T_Result],
        key: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LibraryRekordboxExportRequestAutoCratesItem.GENRE:
            return genre()
        if self is LibraryRekordboxExportRequestAutoCratesItem.BPM:
            return bpm()
        if self is LibraryRekordboxExportRequestAutoCratesItem.KEY:
            return key()
