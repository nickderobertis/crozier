

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderControlOfferRecordPublicationState(enum.StrEnum):
    ACTIVE = "active"
    HIDDEN = "hidden"

    def visit(self, active: typing.Callable[[], T_Result], hidden: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderControlOfferRecordPublicationState.ACTIVE:
            return active()
        if self is ProviderControlOfferRecordPublicationState.HIDDEN:
            return hidden()
