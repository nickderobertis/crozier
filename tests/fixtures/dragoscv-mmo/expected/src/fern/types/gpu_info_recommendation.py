

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GpuInfoRecommendation(enum.StrEnum):
    READY = "ready"
    INSTALL_ONNX_GPU = "install_onnx_gpu"
    INSTALL_CUDA_RUNTIME = "install_cuda_runtime"
    NO_GPU = "no_gpu"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        install_onnx_gpu: typing.Callable[[], T_Result],
        install_cuda_runtime: typing.Callable[[], T_Result],
        no_gpu: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GpuInfoRecommendation.READY:
            return ready()
        if self is GpuInfoRecommendation.INSTALL_ONNX_GPU:
            return install_onnx_gpu()
        if self is GpuInfoRecommendation.INSTALL_CUDA_RUNTIME:
            return install_cuda_runtime()
        if self is GpuInfoRecommendation.NO_GPU:
            return no_gpu()
