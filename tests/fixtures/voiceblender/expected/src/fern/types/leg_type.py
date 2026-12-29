

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LegType(enum.StrEnum):
    """
    Leg type
    """

    SIP_INBOUND = "sip_inbound"
    SIP_OUTBOUND = "sip_outbound"
    WEBRTC = "webrtc"
    WHATSAPP_IN = "whatsapp_in"
    WHATSAPP_OUT = "whatsapp_out"
    WEBSOCKET_IN = "websocket_in"
    WEBSOCKET_OUT = "websocket_out"
    MOQ_IN = "moq_in"
    LIVEKIT_PUBLISH = "livekit_publish"
    LIVEKIT_PARTICIPANT = "livekit_participant"

    def visit(
        self,
        sip_inbound: typing.Callable[[], T_Result],
        sip_outbound: typing.Callable[[], T_Result],
        webrtc: typing.Callable[[], T_Result],
        whatsapp_in: typing.Callable[[], T_Result],
        whatsapp_out: typing.Callable[[], T_Result],
        websocket_in: typing.Callable[[], T_Result],
        websocket_out: typing.Callable[[], T_Result],
        moq_in: typing.Callable[[], T_Result],
        livekit_publish: typing.Callable[[], T_Result],
        livekit_participant: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LegType.SIP_INBOUND:
            return sip_inbound()
        if self is LegType.SIP_OUTBOUND:
            return sip_outbound()
        if self is LegType.WEBRTC:
            return webrtc()
        if self is LegType.WHATSAPP_IN:
            return whatsapp_in()
        if self is LegType.WHATSAPP_OUT:
            return whatsapp_out()
        if self is LegType.WEBSOCKET_IN:
            return websocket_in()
        if self is LegType.WEBSOCKET_OUT:
            return websocket_out()
        if self is LegType.MOQ_IN:
            return moq_in()
        if self is LegType.LIVEKIT_PUBLISH:
            return livekit_publish()
        if self is LegType.LIVEKIT_PARTICIPANT:
            return livekit_participant()
