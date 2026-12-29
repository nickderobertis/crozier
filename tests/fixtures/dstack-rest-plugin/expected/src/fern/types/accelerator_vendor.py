

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AcceleratorVendor(enum.StrEnum):
    """
    An enumeration.
    """

    NVIDIA = "nvidia"
    AMD = "amd"
    GOOGLE = "google"
    INTEL = "intel"
    TENSTORRENT = "tenstorrent"

    def visit(
        self,
        nvidia: typing.Callable[[], T_Result],
        amd: typing.Callable[[], T_Result],
        google: typing.Callable[[], T_Result],
        intel: typing.Callable[[], T_Result],
        tenstorrent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AcceleratorVendor.NVIDIA:
            return nvidia()
        if self is AcceleratorVendor.AMD:
            return amd()
        if self is AcceleratorVendor.GOOGLE:
            return google()
        if self is AcceleratorVendor.INTEL:
            return intel()
        if self is AcceleratorVendor.TENSTORRENT:
            return tenstorrent()
