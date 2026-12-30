

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CsvOptionsHeader(enum.StrEnum):
    AUTO = "auto"
    PRESENT = "present"
    ABSENT = "absent"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        present: typing.Callable[[], T_Result],
        absent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CsvOptionsHeader.AUTO:
            return auto()
        if self is CsvOptionsHeader.PRESENT:
            return present()
        if self is CsvOptionsHeader.ABSENT:
            return absent()
