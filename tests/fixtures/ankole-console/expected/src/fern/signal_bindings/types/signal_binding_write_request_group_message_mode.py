

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SignalBindingWriteRequestGroupMessageMode(enum.StrEnum):
    ADDRESSED_ONLY = "addressed_only"
    OBSERVE_ALL = "observe_all"
    MAY_INTERVENE = "may_intervene"

    def visit(
        self,
        addressed_only: typing.Callable[[], T_Result],
        observe_all: typing.Callable[[], T_Result],
        may_intervene: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignalBindingWriteRequestGroupMessageMode.ADDRESSED_ONLY:
            return addressed_only()
        if self is SignalBindingWriteRequestGroupMessageMode.OBSERVE_ALL:
            return observe_all()
        if self is SignalBindingWriteRequestGroupMessageMode.MAY_INTERVENE:
            return may_intervene()
