

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EventRequestEventType(enum.StrEnum):
    """
    Event type
    """

    CREATED = "CREATED"
    UPDATED = "UPDATED"
    DELETED = "DELETED"
    TERMINATED = "TERMINATED"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        updated: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        terminated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventRequestEventType.CREATED:
            return created()
        if self is EventRequestEventType.UPDATED:
            return updated()
        if self is EventRequestEventType.DELETED:
            return deleted()
        if self is EventRequestEventType.TERMINATED:
            return terminated()
