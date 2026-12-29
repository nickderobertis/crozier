

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PollItemsRequestStatusCodesItem(enum.StrEnum):
    CODE_UNSPECIFIED = "CODE_UNSPECIFIED"
    ERROR = "ERROR"
    MODIFIED = "MODIFIED"
    NEW_ITEM = "NEW_ITEM"
    ACCEPTED = "ACCEPTED"

    def visit(
        self,
        code_unspecified: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        modified: typing.Callable[[], T_Result],
        new_item: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PollItemsRequestStatusCodesItem.CODE_UNSPECIFIED:
            return code_unspecified()
        if self is PollItemsRequestStatusCodesItem.ERROR:
            return error()
        if self is PollItemsRequestStatusCodesItem.MODIFIED:
            return modified()
        if self is PollItemsRequestStatusCodesItem.NEW_ITEM:
            return new_item()
        if self is PollItemsRequestStatusCodesItem.ACCEPTED:
            return accepted()
