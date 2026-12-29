

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventEventType(enum.StrEnum):
    """
    The type of this Event
    """

    CUSTOM = "custom"
    CLICK = "click"
    PAGEVIEW = "pageview"
    CLASSIC_CUSTOM = "classic_custom"
    CLASSIC_CLICK = "classic_click"
    CLASSIC_PAGEVIEW = "classic_pageview"
    CLASSIC_ENGAGEMENT = "classic_engagement"
    CLASSIC_REVENUE = "classic_revenue"
    CLASSIC_MOBILE_TAP = "classic_mobile_tap"
    CLASSIC_MOBILE_VIEW = "classic_mobile_view"
    CLASSIC_MOBILE_SESSION_LENGTH = "classic_mobile_session_length"
    CLASSIC_MOBILE_NUM_SESSION = "classic_mobile_num_session"

    def visit(
        self,
        custom: typing.Callable[[], T_Result],
        click: typing.Callable[[], T_Result],
        pageview: typing.Callable[[], T_Result],
        classic_custom: typing.Callable[[], T_Result],
        classic_click: typing.Callable[[], T_Result],
        classic_pageview: typing.Callable[[], T_Result],
        classic_engagement: typing.Callable[[], T_Result],
        classic_revenue: typing.Callable[[], T_Result],
        classic_mobile_tap: typing.Callable[[], T_Result],
        classic_mobile_view: typing.Callable[[], T_Result],
        classic_mobile_session_length: typing.Callable[[], T_Result],
        classic_mobile_num_session: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventEventType.CUSTOM:
            return custom()
        if self is EventEventType.CLICK:
            return click()
        if self is EventEventType.PAGEVIEW:
            return pageview()
        if self is EventEventType.CLASSIC_CUSTOM:
            return classic_custom()
        if self is EventEventType.CLASSIC_CLICK:
            return classic_click()
        if self is EventEventType.CLASSIC_PAGEVIEW:
            return classic_pageview()
        if self is EventEventType.CLASSIC_ENGAGEMENT:
            return classic_engagement()
        if self is EventEventType.CLASSIC_REVENUE:
            return classic_revenue()
        if self is EventEventType.CLASSIC_MOBILE_TAP:
            return classic_mobile_tap()
        if self is EventEventType.CLASSIC_MOBILE_VIEW:
            return classic_mobile_view()
        if self is EventEventType.CLASSIC_MOBILE_SESSION_LENGTH:
            return classic_mobile_session_length()
        if self is EventEventType.CLASSIC_MOBILE_NUM_SESSION:
            return classic_mobile_num_session()
