

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiGacsCapabilitiesTtsEncoding(enum.StrEnum):
    """
    DEPRECATED: Format of TTS audio requested by the device.
    """

    LINEAR16BIT = "LINEAR_16BIT"
    MULAW = "MULAW"
    ALAW = "ALAW"
    MP3 = "MP3"
    MP364KBPS = "MP3_64KBPS"
    SPEEX = "SPEEX"
    SPEEX_WITH_HEADER_BYTE = "SPEEX_WITH_HEADER_BYTE"
    SPEEX_IN_OGG = "SPEEX_IN_OGG"
    OPUS_IN_OGG = "OPUS_IN_OGG"
    OPUS24KBPS_IN_OGG = "OPUS_24KBPS_IN_OGG"
    OPUS16KBPS_IN_OGG = "OPUS_16KBPS_IN_OGG"
    OPUS12KBPS_IN_OGG = "OPUS_12KBPS_IN_OGG"
    OPUS16KBPS_CONTAINERLESS = "OPUS_16KBPS_CONTAINERLESS"
    OPUS24KBPS_CONTAINERLESS = "OPUS_24KBPS_CONTAINERLESS"
    OPUS32KBPS_CONTAINERLESS = "OPUS_32KBPS_CONTAINERLESS"

    def visit(
        self,
        linear16bit: typing.Callable[[], T_Result],
        mulaw: typing.Callable[[], T_Result],
        alaw: typing.Callable[[], T_Result],
        mp3: typing.Callable[[], T_Result],
        mp364kbps: typing.Callable[[], T_Result],
        speex: typing.Callable[[], T_Result],
        speex_with_header_byte: typing.Callable[[], T_Result],
        speex_in_ogg: typing.Callable[[], T_Result],
        opus_in_ogg: typing.Callable[[], T_Result],
        opus24kbps_in_ogg: typing.Callable[[], T_Result],
        opus16kbps_in_ogg: typing.Callable[[], T_Result],
        opus12kbps_in_ogg: typing.Callable[[], T_Result],
        opus16kbps_containerless: typing.Callable[[], T_Result],
        opus24kbps_containerless: typing.Callable[[], T_Result],
        opus32kbps_containerless: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiGacsCapabilitiesTtsEncoding.LINEAR16BIT:
            return linear16bit()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.MULAW:
            return mulaw()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.ALAW:
            return alaw()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.MP3:
            return mp3()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.MP364KBPS:
            return mp364kbps()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.SPEEX:
            return speex()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.SPEEX_WITH_HEADER_BYTE:
            return speex_with_header_byte()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.SPEEX_IN_OGG:
            return speex_in_ogg()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS_IN_OGG:
            return opus_in_ogg()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS24KBPS_IN_OGG:
            return opus24kbps_in_ogg()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS16KBPS_IN_OGG:
            return opus16kbps_in_ogg()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS12KBPS_IN_OGG:
            return opus12kbps_in_ogg()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS16KBPS_CONTAINERLESS:
            return opus16kbps_containerless()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS24KBPS_CONTAINERLESS:
            return opus24kbps_containerless()
        if self is AssistantApiGacsCapabilitiesTtsEncoding.OPUS32KBPS_CONTAINERLESS:
            return opus32kbps_containerless()
