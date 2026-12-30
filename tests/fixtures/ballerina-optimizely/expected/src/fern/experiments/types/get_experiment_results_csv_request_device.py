

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetExperimentResultsCsvRequestDevice(enum.StrEnum):
    DESKTOP = "desktop"
    IPAD = "ipad"
    IPHONE = "iphone"
    MOBILE = "mobile"
    TABLET = "tablet"

    def visit(
        self,
        desktop: typing.Callable[[], T_Result],
        ipad: typing.Callable[[], T_Result],
        iphone: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        tablet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetExperimentResultsCsvRequestDevice.DESKTOP:
            return desktop()
        if self is GetExperimentResultsCsvRequestDevice.IPAD:
            return ipad()
        if self is GetExperimentResultsCsvRequestDevice.IPHONE:
            return iphone()
        if self is GetExperimentResultsCsvRequestDevice.MOBILE:
            return mobile()
        if self is GetExperimentResultsCsvRequestDevice.TABLET:
            return tablet()
