

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityQrewritePersonalContactDataLookupNameSource(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    SPELLING = "SPELLING"

    def visit(self, unknown: typing.Callable[[], T_Result], spelling: typing.Callable[[], T_Result]) -> T_Result:
        if self is QualityQrewritePersonalContactDataLookupNameSource.UNKNOWN:
            return unknown()
        if self is QualityQrewritePersonalContactDataLookupNameSource.SPELLING:
            return spelling()
