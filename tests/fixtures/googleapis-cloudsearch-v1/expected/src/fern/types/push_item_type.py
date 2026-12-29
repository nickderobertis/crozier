

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PushItemType(enum.StrEnum):
    """
    The type of the push operation that defines the push behavior.
    """

    UNSPECIFIED = "UNSPECIFIED"
    MODIFIED = "MODIFIED"
    NOT_MODIFIED = "NOT_MODIFIED"
    REPOSITORY_ERROR = "REPOSITORY_ERROR"
    REQUEUE = "REQUEUE"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        modified: typing.Callable[[], T_Result],
        not_modified: typing.Callable[[], T_Result],
        repository_error: typing.Callable[[], T_Result],
        requeue: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PushItemType.UNSPECIFIED:
            return unspecified()
        if self is PushItemType.MODIFIED:
            return modified()
        if self is PushItemType.NOT_MODIFIED:
            return not_modified()
        if self is PushItemType.REPOSITORY_ERROR:
            return repository_error()
        if self is PushItemType.REQUEUE:
            return requeue()
