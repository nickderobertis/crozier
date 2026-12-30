

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamVerdictDecision(enum.StrEnum):
    ERROR = "ERROR"
    NO_ACTION = "NO_ACTION"
    GOOD = "GOOD"
    DELETE = "DELETE"
    INTERSTITIAL = "INTERSTITIAL"
    HIDE = "HIDE"
    BLACK_LIST = "BLACK_LIST"
    MARK_AS_SPAM = "MARK_AS_SPAM"
    REWRITE_LINKS = "REWRITE_LINKS"
    HIDE_AND_NOTIFY = "HIDE_AND_NOTIFY"
    FREEZE_SERVICE = "FREEZE_SERVICE"
    SUSPEND_SERVICE = "SUSPEND_SERVICE"
    SMS_DISABLE = "SMS_DISABLE"
    NOTIFY = "NOTIFY"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        no_action: typing.Callable[[], T_Result],
        good: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        interstitial: typing.Callable[[], T_Result],
        hide: typing.Callable[[], T_Result],
        black_list: typing.Callable[[], T_Result],
        mark_as_spam: typing.Callable[[], T_Result],
        rewrite_links: typing.Callable[[], T_Result],
        hide_and_notify: typing.Callable[[], T_Result],
        freeze_service: typing.Callable[[], T_Result],
        suspend_service: typing.Callable[[], T_Result],
        sms_disable: typing.Callable[[], T_Result],
        notify: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamVerdictDecision.ERROR:
            return error()
        if self is AbuseiamVerdictDecision.NO_ACTION:
            return no_action()
        if self is AbuseiamVerdictDecision.GOOD:
            return good()
        if self is AbuseiamVerdictDecision.DELETE:
            return delete()
        if self is AbuseiamVerdictDecision.INTERSTITIAL:
            return interstitial()
        if self is AbuseiamVerdictDecision.HIDE:
            return hide()
        if self is AbuseiamVerdictDecision.BLACK_LIST:
            return black_list()
        if self is AbuseiamVerdictDecision.MARK_AS_SPAM:
            return mark_as_spam()
        if self is AbuseiamVerdictDecision.REWRITE_LINKS:
            return rewrite_links()
        if self is AbuseiamVerdictDecision.HIDE_AND_NOTIFY:
            return hide_and_notify()
        if self is AbuseiamVerdictDecision.FREEZE_SERVICE:
            return freeze_service()
        if self is AbuseiamVerdictDecision.SUSPEND_SERVICE:
            return suspend_service()
        if self is AbuseiamVerdictDecision.SMS_DISABLE:
            return sms_disable()
        if self is AbuseiamVerdictDecision.NOTIFY:
            return notify()
