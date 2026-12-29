

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetExperimentTimeseriesRequestDevice(enum.StrEnum):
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
        if self is GetExperimentTimeseriesRequestDevice.DESKTOP:
            return desktop()
        if self is GetExperimentTimeseriesRequestDevice.IPAD:
            return ipad()
        if self is GetExperimentTimeseriesRequestDevice.IPHONE:
            return iphone()
        if self is GetExperimentTimeseriesRequestDevice.MOBILE:
            return mobile()
        if self is GetExperimentTimeseriesRequestDevice.TABLET:
            return tablet()
