

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TranscodePolicy(enum.StrEnum):
    """
    Transcode policy
    """

    ALL = "all"
    OPTIMAL = "optimal"
    BITRATE = "bitrate"
    REQUIRED = "required"
    DISABLED = "disabled"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        optimal: typing.Callable[[], T_Result],
        bitrate: typing.Callable[[], T_Result],
        required: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TranscodePolicy.ALL:
            return all_()
        if self is TranscodePolicy.OPTIMAL:
            return optimal()
        if self is TranscodePolicy.BITRATE:
            return bitrate()
        if self is TranscodePolicy.REQUIRED:
            return required()
        if self is TranscodePolicy.DISABLED:
            return disabled()
