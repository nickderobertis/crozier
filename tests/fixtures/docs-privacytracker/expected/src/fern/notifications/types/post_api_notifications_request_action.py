

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiNotificationsRequestAction(enum.StrEnum):
    MARK_READ = "mark_read"
    MARK_UNREAD = "mark_unread"

    def visit(self, mark_read: typing.Callable[[], T_Result], mark_unread: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostApiNotificationsRequestAction.MARK_READ:
            return mark_read()
        if self is PostApiNotificationsRequestAction.MARK_UNREAD:
            return mark_unread()
