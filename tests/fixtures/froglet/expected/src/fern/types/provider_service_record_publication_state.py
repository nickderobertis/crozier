

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderServiceRecordPublicationState(enum.StrEnum):
    ACTIVE = "active"
    HIDDEN = "hidden"

    def visit(self, active: typing.Callable[[], T_Result], hidden: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderServiceRecordPublicationState.ACTIVE:
            return active()
        if self is ProviderServiceRecordPublicationState.HIDDEN:
            return hidden()
