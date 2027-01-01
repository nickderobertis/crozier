

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppActionsItem(enum.StrEnum):
    OPEN = "open"
    COPY_LINK = "copy_link"
    SHARE = "share"
    UNPUBLISH = "unpublish"
    PUBLISH = "publish"
    CHANGE_VISIBILITY = "change_visibility"
    DELETE = "delete"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        copy_link: typing.Callable[[], T_Result],
        share: typing.Callable[[], T_Result],
        unpublish: typing.Callable[[], T_Result],
        publish: typing.Callable[[], T_Result],
        change_visibility: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppActionsItem.OPEN:
            return open()
        if self is AppActionsItem.COPY_LINK:
            return copy_link()
        if self is AppActionsItem.SHARE:
            return share()
        if self is AppActionsItem.UNPUBLISH:
            return unpublish()
        if self is AppActionsItem.PUBLISH:
            return publish()
        if self is AppActionsItem.CHANGE_VISIBILITY:
            return change_visibility()
        if self is AppActionsItem.DELETE:
            return delete()
