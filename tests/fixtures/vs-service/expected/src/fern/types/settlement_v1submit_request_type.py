

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettlementV1SubmitRequestType(enum.StrEnum):
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    CAMP = "CAMP"

    def visit(self, type_unspecified: typing.Callable[[], T_Result], camp: typing.Callable[[], T_Result]) -> T_Result:
        if self is SettlementV1SubmitRequestType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is SettlementV1SubmitRequestType.CAMP:
            return camp()
