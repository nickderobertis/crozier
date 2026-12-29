

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClipWebhookEventsItem(enum.StrEnum):
    NEW_CLIPS = "new_clips"
    COMPLETE = "complete"
    ERROR = "error"

    def visit(
        self,
        new_clips: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClipWebhookEventsItem.NEW_CLIPS:
            return new_clips()
        if self is ClipWebhookEventsItem.COMPLETE:
            return complete()
        if self is ClipWebhookEventsItem.ERROR:
            return error()
