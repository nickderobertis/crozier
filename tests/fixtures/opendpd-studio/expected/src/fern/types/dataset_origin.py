

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetOrigin(enum.StrEnum):
    MEASURED = "measured"
    SYNTHETIC = "synthetic"
    UNKNOWN = "unknown"

    def visit(
        self,
        measured: typing.Callable[[], T_Result],
        synthetic: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatasetOrigin.MEASURED:
            return measured()
        if self is DatasetOrigin.SYNTHETIC:
            return synthetic()
        if self is DatasetOrigin.UNKNOWN:
            return unknown()
