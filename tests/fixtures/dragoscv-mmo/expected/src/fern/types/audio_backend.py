

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AudioBackend(enum.StrEnum):
    AUTO = "auto"
    ASIO = "asio"
    WASAPI = "wasapi"
    COREAUDIO = "coreaudio"
    ALSA = "alsa"
    JACK = "jack"
    PULSE = "pulse"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        asio: typing.Callable[[], T_Result],
        wasapi: typing.Callable[[], T_Result],
        coreaudio: typing.Callable[[], T_Result],
        alsa: typing.Callable[[], T_Result],
        jack: typing.Callable[[], T_Result],
        pulse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AudioBackend.AUTO:
            return auto()
        if self is AudioBackend.ASIO:
            return asio()
        if self is AudioBackend.WASAPI:
            return wasapi()
        if self is AudioBackend.COREAUDIO:
            return coreaudio()
        if self is AudioBackend.ALSA:
            return alsa()
        if self is AudioBackend.JACK:
            return jack()
        if self is AudioBackend.PULSE:
            return pulse()
