

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SafesearchVideoContentSignalsVersionTag(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    V20220330 = "V20220330"
    V20220620 = "V20220620"
    V20230910 = "V20230910"
    V20231030 = "V20231030"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        v20220330: typing.Callable[[], T_Result],
        v20220620: typing.Callable[[], T_Result],
        v20230910: typing.Callable[[], T_Result],
        v20231030: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SafesearchVideoContentSignalsVersionTag.UNKNOWN:
            return unknown()
        if self is SafesearchVideoContentSignalsVersionTag.V20220330:
            return v20220330()
        if self is SafesearchVideoContentSignalsVersionTag.V20220620:
            return v20220620()
        if self is SafesearchVideoContentSignalsVersionTag.V20230910:
            return v20230910()
        if self is SafesearchVideoContentSignalsVersionTag.V20231030:
            return v20231030()
