

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LibraryRekordboxExportRequestTranscode(enum.StrEnum):
    NONE = "none"
    INCOMPATIBLE = "incompatible"
    ALL = "all"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        incompatible: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LibraryRekordboxExportRequestTranscode.NONE:
            return none()
        if self is LibraryRekordboxExportRequestTranscode.INCOMPATIBLE:
            return incompatible()
        if self is LibraryRekordboxExportRequestTranscode.ALL:
            return all_()
