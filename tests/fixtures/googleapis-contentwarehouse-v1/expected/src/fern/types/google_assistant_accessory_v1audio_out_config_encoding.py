

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantAccessoryV1AudioOutConfigEncoding(enum.StrEnum):
    """
    *Required* The encoding of audio data to be returned in all `audio_out` messages.
    """

    ENCODING_UNSPECIFIED = "ENCODING_UNSPECIFIED"
    LINEAR16 = "LINEAR16"
    MP3 = "MP3"
    OGG_OPUS = "OGG_OPUS"
    MULAW = "MULAW"
    OPUS_CONTAINERLESS = "OPUS_CONTAINERLESS"

    def visit(
        self,
        encoding_unspecified: typing.Callable[[], T_Result],
        linear16: typing.Callable[[], T_Result],
        mp3: typing.Callable[[], T_Result],
        ogg_opus: typing.Callable[[], T_Result],
        mulaw: typing.Callable[[], T_Result],
        opus_containerless: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantAccessoryV1AudioOutConfigEncoding.ENCODING_UNSPECIFIED:
            return encoding_unspecified()
        if self is GoogleAssistantAccessoryV1AudioOutConfigEncoding.LINEAR16:
            return linear16()
        if self is GoogleAssistantAccessoryV1AudioOutConfigEncoding.MP3:
            return mp3()
        if self is GoogleAssistantAccessoryV1AudioOutConfigEncoding.OGG_OPUS:
            return ogg_opus()
        if self is GoogleAssistantAccessoryV1AudioOutConfigEncoding.MULAW:
            return mulaw()
        if self is GoogleAssistantAccessoryV1AudioOutConfigEncoding.OPUS_CONTAINERLESS:
            return opus_containerless()
