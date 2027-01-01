

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ManagementInterfaceManagementInterfaceSpeedDuplex(enum.StrEnum):
    """
    Speed and duplex
    """

    AUTO_NEGOTIATE = "auto-negotiate"
    TEN_MBPS_HALF_DUPLEX = "10Mbps-half-duplex"
    TEN_MBPS_FULL_DUPLEX = "10Mbps-full-duplex"
    ONE_HUNDRED_MBPS_HALF_DUPLEX = "100Mbps-half-duplex"
    ONE_HUNDRED_MBPS_FULL_DUPLEX = "100Mbps-full-duplex"
    ONE_GBPS_HALF_DUPLEX = "1Gbps-half-duplex"
    ONE_GBPS_FULL_DUPLEX = "1Gbps-full-duplex"

    def visit(
        self,
        auto_negotiate: typing.Callable[[], T_Result],
        ten_mbps_half_duplex: typing.Callable[[], T_Result],
        ten_mbps_full_duplex: typing.Callable[[], T_Result],
        one_hundred_mbps_half_duplex: typing.Callable[[], T_Result],
        one_hundred_mbps_full_duplex: typing.Callable[[], T_Result],
        one_gbps_half_duplex: typing.Callable[[], T_Result],
        one_gbps_full_duplex: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.AUTO_NEGOTIATE:
            return auto_negotiate()
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.TEN_MBPS_HALF_DUPLEX:
            return ten_mbps_half_duplex()
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.TEN_MBPS_FULL_DUPLEX:
            return ten_mbps_full_duplex()
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.ONE_HUNDRED_MBPS_HALF_DUPLEX:
            return one_hundred_mbps_half_duplex()
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.ONE_HUNDRED_MBPS_FULL_DUPLEX:
            return one_hundred_mbps_full_duplex()
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.ONE_GBPS_HALF_DUPLEX:
            return one_gbps_half_duplex()
        if self is ManagementInterfaceManagementInterfaceSpeedDuplex.ONE_GBPS_FULL_DUPLEX:
            return one_gbps_full_duplex()
