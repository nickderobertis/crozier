

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BulkRequestAction(enum.StrEnum):
    """
    The bulk operation to perform
    """

    GET = "get"
    SET = "set"
    REMOVE = "remove"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        set_: typing.Callable[[], T_Result],
        remove: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BulkRequestAction.GET:
            return get()
        if self is BulkRequestAction.SET:
            return set_()
        if self is BulkRequestAction.REMOVE:
            return remove()
