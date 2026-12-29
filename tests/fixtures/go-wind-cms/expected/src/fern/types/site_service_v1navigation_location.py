

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SiteServiceV1NavigationLocation(enum.StrEnum):
    """
    渲染位置
    """

    NAVIGATION_LOCATION_UNSPECIFIED = "NAVIGATION_LOCATION_UNSPECIFIED"
    HEADER = "HEADER"
    FOOTER = "FOOTER"
    SIDEBAR = "SIDEBAR"
    MOBILE = "MOBILE"
    TOP_BAR = "TOP_BAR"
    OFFCANVAS = "OFFCANVAS"

    def visit(
        self,
        navigation_location_unspecified: typing.Callable[[], T_Result],
        header: typing.Callable[[], T_Result],
        footer: typing.Callable[[], T_Result],
        sidebar: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        top_bar: typing.Callable[[], T_Result],
        offcanvas: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SiteServiceV1NavigationLocation.NAVIGATION_LOCATION_UNSPECIFIED:
            return navigation_location_unspecified()
        if self is SiteServiceV1NavigationLocation.HEADER:
            return header()
        if self is SiteServiceV1NavigationLocation.FOOTER:
            return footer()
        if self is SiteServiceV1NavigationLocation.SIDEBAR:
            return sidebar()
        if self is SiteServiceV1NavigationLocation.MOBILE:
            return mobile()
        if self is SiteServiceV1NavigationLocation.TOP_BAR:
            return top_bar()
        if self is SiteServiceV1NavigationLocation.OFFCANVAS:
            return offcanvas()
