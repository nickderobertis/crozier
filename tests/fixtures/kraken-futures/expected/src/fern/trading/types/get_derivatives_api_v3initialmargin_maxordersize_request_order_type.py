

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType(enum.StrEnum):
    LMT = "lmt"
    MKT = "mkt"

    def visit(self, lmt: typing.Callable[[], T_Result], mkt: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType.LMT:
            return lmt()
        if self is GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType.MKT:
            return mkt()
