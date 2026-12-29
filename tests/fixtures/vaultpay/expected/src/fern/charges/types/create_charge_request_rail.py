

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateChargeRequestRail(enum.StrEnum):
    """
    Payment rail. Auto-detected from payment method if omitted.
    """

    CARD = "card"
    ACH = "ach"
    WIRE = "wire"
    RTP = "rtp"
    FEDNOW = "fednow"

    def visit(
        self,
        card: typing.Callable[[], T_Result],
        ach: typing.Callable[[], T_Result],
        wire: typing.Callable[[], T_Result],
        rtp: typing.Callable[[], T_Result],
        fednow: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateChargeRequestRail.CARD:
            return card()
        if self is CreateChargeRequestRail.ACH:
            return ach()
        if self is CreateChargeRequestRail.WIRE:
            return wire()
        if self is CreateChargeRequestRail.RTP:
            return rtp()
        if self is CreateChargeRequestRail.FEDNOW:
            return fednow()
