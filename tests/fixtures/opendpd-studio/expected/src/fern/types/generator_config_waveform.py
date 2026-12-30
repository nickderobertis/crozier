

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigWaveform(enum.StrEnum):
    OFDM = "ofdm"
    QAM = "qam"
    PSK = "psk"
    FSK = "fsk"
    GFSK = "gfsk"
    TONE = "tone"
    MULTITONE = "multitone"
    CHIRP = "chirp"
    NOISE = "noise"

    def visit(
        self,
        ofdm: typing.Callable[[], T_Result],
        qam: typing.Callable[[], T_Result],
        psk: typing.Callable[[], T_Result],
        fsk: typing.Callable[[], T_Result],
        gfsk: typing.Callable[[], T_Result],
        tone: typing.Callable[[], T_Result],
        multitone: typing.Callable[[], T_Result],
        chirp: typing.Callable[[], T_Result],
        noise: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratorConfigWaveform.OFDM:
            return ofdm()
        if self is GeneratorConfigWaveform.QAM:
            return qam()
        if self is GeneratorConfigWaveform.PSK:
            return psk()
        if self is GeneratorConfigWaveform.FSK:
            return fsk()
        if self is GeneratorConfigWaveform.GFSK:
            return gfsk()
        if self is GeneratorConfigWaveform.TONE:
            return tone()
        if self is GeneratorConfigWaveform.MULTITONE:
            return multitone()
        if self is GeneratorConfigWaveform.CHIRP:
            return chirp()
        if self is GeneratorConfigWaveform.NOISE:
            return noise()
