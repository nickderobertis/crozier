

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChargeRail(enum.StrEnum):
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
        if self is ChargeRail.CARD:
            return card()
        if self is ChargeRail.ACH:
            return ach()
        if self is ChargeRail.WIRE:
            return wire()
        if self is ChargeRail.RTP:
            return rtp()
        if self is ChargeRail.FEDNOW:
            return fednow()
