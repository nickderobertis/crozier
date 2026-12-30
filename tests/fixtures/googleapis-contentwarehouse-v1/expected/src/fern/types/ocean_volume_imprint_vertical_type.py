

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OceanVolumeImprintVerticalType(enum.StrEnum):
    BOOK = "BOOK"
    JOURNAL = "JOURNAL"
    MAGAZINE = "MAGAZINE"
    NEWSPAPER = "NEWSPAPER"

    def visit(
        self,
        book: typing.Callable[[], T_Result],
        journal: typing.Callable[[], T_Result],
        magazine: typing.Callable[[], T_Result],
        newspaper: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OceanVolumeImprintVerticalType.BOOK:
            return book()
        if self is OceanVolumeImprintVerticalType.JOURNAL:
            return journal()
        if self is OceanVolumeImprintVerticalType.MAGAZINE:
            return magazine()
        if self is OceanVolumeImprintVerticalType.NEWSPAPER:
            return newspaper()
