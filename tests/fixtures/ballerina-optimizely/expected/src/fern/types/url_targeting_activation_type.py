

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UrlTargetingActivationType(enum.StrEnum):
    """
    How this page is activated.  See the full documentation on the Page object.
    """

    IMMEDIATE = "immediate"
    MANUAL = "manual"
    POLLING = "polling"
    CALLBACK = "callback"
    DOM_CHANGED = "dom_changed"
    URL_CHANGED = "url_changed"

    def visit(
        self,
        immediate: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        polling: typing.Callable[[], T_Result],
        callback: typing.Callable[[], T_Result],
        dom_changed: typing.Callable[[], T_Result],
        url_changed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UrlTargetingActivationType.IMMEDIATE:
            return immediate()
        if self is UrlTargetingActivationType.MANUAL:
            return manual()
        if self is UrlTargetingActivationType.POLLING:
            return polling()
        if self is UrlTargetingActivationType.CALLBACK:
            return callback()
        if self is UrlTargetingActivationType.DOM_CHANGED:
            return dom_changed()
        if self is UrlTargetingActivationType.URL_CHANGED:
            return url_changed()
