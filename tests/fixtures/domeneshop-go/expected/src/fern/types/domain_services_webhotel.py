

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DomainServicesWebhotel(enum.StrEnum):
    NONE = "none"
    WEBMEDIUM = "webmedium"
    WEBSMALL = "websmall"
    WEBLARGE = "weblarge"
    WEBXLARGE = "webxlarge"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        webmedium: typing.Callable[[], T_Result],
        websmall: typing.Callable[[], T_Result],
        weblarge: typing.Callable[[], T_Result],
        webxlarge: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DomainServicesWebhotel.NONE:
            return none()
        if self is DomainServicesWebhotel.WEBMEDIUM:
            return webmedium()
        if self is DomainServicesWebhotel.WEBSMALL:
            return websmall()
        if self is DomainServicesWebhotel.WEBLARGE:
            return weblarge()
        if self is DomainServicesWebhotel.WEBXLARGE:
            return webxlarge()
