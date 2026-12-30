

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsDeviceInformationDeviceType(enum.StrEnum):
    """
    Type of device used
    """

    MOBILE = "Mobile"
    DESKTOP = "Desktop"
    TABLET = "Tablet"
    WEARABLE = "Wearable"
    OTHER = "Other"

    def visit(
        self,
        mobile: typing.Callable[[], T_Result],
        desktop: typing.Callable[[], T_Result],
        tablet: typing.Callable[[], T_Result],
        wearable: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsDeviceInformationDeviceType.MOBILE:
            return mobile()
        if self is AeDebtorIndicatorsDeviceInformationDeviceType.DESKTOP:
            return desktop()
        if self is AeDebtorIndicatorsDeviceInformationDeviceType.TABLET:
            return tablet()
        if self is AeDebtorIndicatorsDeviceInformationDeviceType.WEARABLE:
            return wearable()
        if self is AeDebtorIndicatorsDeviceInformationDeviceType.OTHER:
            return other()
