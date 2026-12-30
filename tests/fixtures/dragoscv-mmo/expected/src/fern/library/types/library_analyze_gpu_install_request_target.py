

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LibraryAnalyzeGpuInstallRequestTarget(enum.StrEnum):
    ONNX = "onnx"
    TORCH = "torch"
    ALL = "all"

    def visit(
        self,
        onnx: typing.Callable[[], T_Result],
        torch: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LibraryAnalyzeGpuInstallRequestTarget.ONNX:
            return onnx()
        if self is LibraryAnalyzeGpuInstallRequestTarget.TORCH:
            return torch()
        if self is LibraryAnalyzeGpuInstallRequestTarget.ALL:
            return all_()
