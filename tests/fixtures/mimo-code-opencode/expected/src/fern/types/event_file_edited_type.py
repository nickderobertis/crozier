

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventFileEditedType(enum.StrEnum):
    FILE_EDITED = "file.edited"

    def visit(self, file_edited: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventFileEditedType.FILE_EDITED:
            return file_edited()
