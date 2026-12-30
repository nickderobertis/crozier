

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLegRequestSampleFormat(enum.StrEnum):
    """
    On-the-wire PCM sample encoding for websocket legs. v1 only supports `s16le`.
    """

    S16LE = "s16le"

    def visit(self, s16le: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateLegRequestSampleFormat.S16LE:
            return s16le()
