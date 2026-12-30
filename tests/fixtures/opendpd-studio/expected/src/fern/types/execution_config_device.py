

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecutionConfigDevice(enum.StrEnum):
    CPU = "cpu"
    CUDA = "cuda"
    MPS = "mps"

    def visit(
        self,
        cpu: typing.Callable[[], T_Result],
        cuda: typing.Callable[[], T_Result],
        mps: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExecutionConfigDevice.CPU:
            return cpu()
        if self is ExecutionConfigDevice.CUDA:
            return cuda()
        if self is ExecutionConfigDevice.MPS:
            return mps()
