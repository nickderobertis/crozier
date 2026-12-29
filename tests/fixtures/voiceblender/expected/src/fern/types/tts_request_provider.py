

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TtsRequestProvider(enum.StrEnum):
    """
    TTS provider: "elevenlabs" (default), "aws", "google", or "deepgram"
    """

    ELEVENLABS = "elevenlabs"
    AWS = "aws"
    GOOGLE = "google"
    DEEPGRAM = "deepgram"

    def visit(
        self,
        elevenlabs: typing.Callable[[], T_Result],
        aws: typing.Callable[[], T_Result],
        google: typing.Callable[[], T_Result],
        deepgram: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TtsRequestProvider.ELEVENLABS:
            return elevenlabs()
        if self is TtsRequestProvider.AWS:
            return aws()
        if self is TtsRequestProvider.GOOGLE:
            return google()
        if self is TtsRequestProvider.DEEPGRAM:
            return deepgram()
