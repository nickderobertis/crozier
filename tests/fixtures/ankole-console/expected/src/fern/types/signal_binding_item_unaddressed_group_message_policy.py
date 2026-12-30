

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalBindingItemUnaddressedGroupMessagePolicy(enum.StrEnum):
    IGNORE = "ignore"
    RECORD_ONLY = "record_only"
    MAY_INTERVENE = "may_intervene"

    def visit(
        self,
        ignore: typing.Callable[[], T_Result],
        record_only: typing.Callable[[], T_Result],
        may_intervene: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignalBindingItemUnaddressedGroupMessagePolicy.IGNORE:
            return ignore()
        if self is SignalBindingItemUnaddressedGroupMessagePolicy.RECORD_ONLY:
            return record_only()
        if self is SignalBindingItemUnaddressedGroupMessagePolicy.MAY_INTERVENE:
            return may_intervene()
