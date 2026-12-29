

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLegRequestType(enum.StrEnum):
    """
    Leg type
    """

    SIP = "sip"
    WHATSAPP = "whatsapp"
    WEBSOCKET = "websocket"
    LIVEKIT_ROOM = "livekit_room"

    def visit(
        self,
        sip: typing.Callable[[], T_Result],
        whatsapp: typing.Callable[[], T_Result],
        websocket: typing.Callable[[], T_Result],
        livekit_room: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateLegRequestType.SIP:
            return sip()
        if self is CreateLegRequestType.WHATSAPP:
            return whatsapp()
        if self is CreateLegRequestType.WEBSOCKET:
            return websocket()
        if self is CreateLegRequestType.LIVEKIT_ROOM:
            return livekit_room()
