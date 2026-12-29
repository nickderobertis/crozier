

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SweepDraftDevice(enum.StrEnum):
    CPU = "cpu"
    CUDA = "cuda"
    MPS = "mps"

    def visit(
        self,
        cpu: typing.Callable[[], T_Result],
        cuda: typing.Callable[[], T_Result],
        mps: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SweepDraftDevice.CPU:
            return cpu()
        if self is SweepDraftDevice.CUDA:
            return cuda()
        if self is SweepDraftDevice.MPS:
            return mps()
