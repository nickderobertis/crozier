

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TranscodeHwAccel(enum.StrEnum):
    """
    Transcode hardware acceleration
    """

    NVENC = "nvenc"
    QSV = "qsv"
    VAAPI = "vaapi"
    RKMPP = "rkmpp"
    DISABLED = "disabled"

    def visit(
        self,
        nvenc: typing.Callable[[], T_Result],
        qsv: typing.Callable[[], T_Result],
        vaapi: typing.Callable[[], T_Result],
        rkmpp: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TranscodeHwAccel.NVENC:
            return nvenc()
        if self is TranscodeHwAccel.QSV:
            return qsv()
        if self is TranscodeHwAccel.VAAPI:
            return vaapi()
        if self is TranscodeHwAccel.RKMPP:
            return rkmpp()
        if self is TranscodeHwAccel.DISABLED:
            return disabled()
