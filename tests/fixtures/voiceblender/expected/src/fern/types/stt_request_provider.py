

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SttRequestProvider(enum.StrEnum):
    """
    STT provider: "elevenlabs" (default), "deepgram" (/v1/listen), "deepgram_flux" (/v2/listen, conversational turn detection), "azure" or "speechmatics"
    """

    ELEVENLABS = "elevenlabs"
    DEEPGRAM = "deepgram"
    DEEPGRAM_FLUX = "deepgram_flux"
    AZURE = "azure"
    SPEECHMATICS = "speechmatics"

    def visit(
        self,
        elevenlabs: typing.Callable[[], T_Result],
        deepgram: typing.Callable[[], T_Result],
        deepgram_flux: typing.Callable[[], T_Result],
        azure: typing.Callable[[], T_Result],
        speechmatics: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SttRequestProvider.ELEVENLABS:
            return elevenlabs()
        if self is SttRequestProvider.DEEPGRAM:
            return deepgram()
        if self is SttRequestProvider.DEEPGRAM_FLUX:
            return deepgram_flux()
        if self is SttRequestProvider.AZURE:
            return azure()
        if self is SttRequestProvider.SPEECHMATICS:
            return speechmatics()
