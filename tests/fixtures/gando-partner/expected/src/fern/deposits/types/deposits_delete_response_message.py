

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsDeleteResponseMessage(enum.StrEnum):
    """
    `Deleted` when removed; `Archived` when soft-deleted instead
    """

    DELETED = "Deleted"
    ARCHIVED = "Archived"

    def visit(self, deleted: typing.Callable[[], T_Result], archived: typing.Callable[[], T_Result]) -> T_Result:
        if self is DepositsDeleteResponseMessage.DELETED:
            return deleted()
        if self is DepositsDeleteResponseMessage.ARCHIVED:
            return archived()
