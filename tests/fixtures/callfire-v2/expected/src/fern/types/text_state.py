

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TextState(enum.StrEnum):
    """
    Current state of an action (READY, SELECTED, CALLBACK, DISABLED, FINISHED, DNC, DUP, INVALID, TIMEOUT, PERIOD_LIMIT). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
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
        if self is TextState.READY:
            return ready()
        if self is TextState.SELECTED:
            return selected()
        if self is TextState.CALLBACK:
            return callback()
        if self is TextState.FINISHED:
            return finished()
        if self is TextState.DISABLED:
            return disabled()
        if self is TextState.SKIPPED:
            return skipped()
        if self is TextState.DNC:
            return dnc()
        if self is TextState.DUP:
            return dup()
        if self is TextState.INVALID:
            return invalid()
        if self is TextState.TIMEOUT:
            return timeout()
        if self is TextState.PERIOD_LIMIT:
            return period_limit()
        if self is TextState.RESTRICTED_NUMBER:
            return restricted_number()
