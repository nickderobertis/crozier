

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VoiceClapEmbedRequestDevice(enum.StrEnum):
    CPU = "cpu"
    CUDA = "cuda"

    def visit(self, cpu: typing.Callable[[], T_Result], cuda: typing.Callable[[], T_Result]) -> T_Result:
        if self is VoiceClapEmbedRequestDevice.CPU:
            return cpu()
        if self is VoiceClapEmbedRequestDevice.CUDA:
            return cuda()
