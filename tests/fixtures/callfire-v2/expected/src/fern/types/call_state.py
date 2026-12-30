

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallState(enum.StrEnum):
    """
    State of an action (READY, SELECTED, CALLBACK, DISABLED, FINISHED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    READY = "READY"
    SELECTED = "SELECTED"
    CALLBACK = "CALLBACK"
    FINISHED = "FINISHED"
    DISABLED = "DISABLED"
    SKIPPED = "SKIPPED"
    DNC = "DNC"
    DUP = "DUP"
    INVALID = "INVALID"
    TIMEOUT = "TIMEOUT"
    PERIOD_LIMIT = "PERIOD_LIMIT"
    RESTRICTED_NUMBER = "RESTRICTED_NUMBER"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        selected: typing.Callable[[], T_Result],
        callback: typing.Callable[[], T_Result],
        finished: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        dnc: typing.Callable[[], T_Result],
        dup: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
        period_limit: typing.Callable[[], T_Result],
        restricted_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CallState.READY:
            return ready()
        if self is CallState.SELECTED:
            return selected()
        if self is CallState.CALLBACK:
            return callback()
        if self is CallState.FINISHED:
            return finished()
        if self is CallState.DISABLED:
            return disabled()
        if self is CallState.SKIPPED:
            return skipped()
        if self is CallState.DNC:
            return dnc()
        if self is CallState.DUP:
            return dup()
        if self is CallState.INVALID:
            return invalid()
        if self is CallState.TIMEOUT:
            return timeout()
        if self is CallState.PERIOD_LIMIT:
            return period_limit()
        if self is CallState.RESTRICTED_NUMBER:
            return restricted_number()
