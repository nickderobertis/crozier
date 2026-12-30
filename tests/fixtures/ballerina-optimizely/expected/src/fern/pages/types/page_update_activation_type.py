

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PageUpdateActivationType(enum.StrEnum):
    """
    Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
    'Immediate' activation mode activates the page as soon as the snippet loads.
    'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
    'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
    'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
    'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
    'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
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
        if self is PageUpdateActivationType.IMMEDIATE:
            return immediate()
        if self is PageUpdateActivationType.MANUAL:
            return manual()
        if self is PageUpdateActivationType.POLLING:
            return polling()
        if self is PageUpdateActivationType.CALLBACK:
            return callback()
        if self is PageUpdateActivationType.DOM_CHANGED:
            return dom_changed()
        if self is PageUpdateActivationType.URL_CHANGED:
            return url_changed()
