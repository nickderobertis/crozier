

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCampaignResultsCsvRequestDevice(enum.StrEnum):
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
        if self is GetCampaignResultsCsvRequestDevice.DESKTOP:
            return desktop()
        if self is GetCampaignResultsCsvRequestDevice.IPAD:
            return ipad()
        if self is GetCampaignResultsCsvRequestDevice.IPHONE:
            return iphone()
        if self is GetCampaignResultsCsvRequestDevice.MOBILE:
            return mobile()
        if self is GetCampaignResultsCsvRequestDevice.TABLET:
            return tablet()
