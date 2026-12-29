

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookEventsItem(enum.StrEnum):
    COMPLETE = "complete"
    ERROR = "error"

    def visit(self, complete: typing.Callable[[], T_Result], error: typing.Callable[[], T_Result]) -> T_Result:
        if self is WebhookEventsItem.COMPLETE:
            return complete()
        if self is WebhookEventsItem.ERROR:
            return error()
