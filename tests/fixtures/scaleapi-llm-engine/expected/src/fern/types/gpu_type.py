

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GpuType(enum.StrEnum):
    """
    Lists allowed GPU types for Launch.
    """

    NVIDIA_TESLA_T4 = "nvidia-tesla-t4"
    NVIDIA_AMPERE_A10 = "nvidia-ampere-a10"
    NVIDIA_AMPERE_A100 = "nvidia-ampere-a100"
    NVIDIA_AMPERE_A100E = "nvidia-ampere-a100e"
    NVIDIA_HOPPER_H100 = "nvidia-hopper-h100"
    NVIDIA_HOPPER_H1001G20GB = "nvidia-hopper-h100-1g20gb"
    NVIDIA_HOPPER_H1003G40GB = "nvidia-hopper-h100-3g40gb"

    def visit(
        self,
        nvidia_tesla_t4: typing.Callable[[], T_Result],
        nvidia_ampere_a10: typing.Callable[[], T_Result],
        nvidia_ampere_a100: typing.Callable[[], T_Result],
        nvidia_ampere_a100e: typing.Callable[[], T_Result],
        nvidia_hopper_h100: typing.Callable[[], T_Result],
        nvidia_hopper_h1001g20gb: typing.Callable[[], T_Result],
        nvidia_hopper_h1003g40gb: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GpuType.NVIDIA_TESLA_T4:
            return nvidia_tesla_t4()
        if self is GpuType.NVIDIA_AMPERE_A10:
            return nvidia_ampere_a10()
        if self is GpuType.NVIDIA_AMPERE_A100:
            return nvidia_ampere_a100()
        if self is GpuType.NVIDIA_AMPERE_A100E:
            return nvidia_ampere_a100e()
        if self is GpuType.NVIDIA_HOPPER_H100:
            return nvidia_hopper_h100()
        if self is GpuType.NVIDIA_HOPPER_H1001G20GB:
            return nvidia_hopper_h1001g20gb()
        if self is GpuType.NVIDIA_HOPPER_H1003G40GB:
            return nvidia_hopper_h1003g40gb()
