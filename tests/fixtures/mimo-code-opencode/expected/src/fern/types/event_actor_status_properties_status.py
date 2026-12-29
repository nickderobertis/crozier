

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorStatusPropertiesStatus(enum.StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    IDLE = "idle"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        idle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventActorStatusPropertiesStatus.PENDING:
            return pending()
        if self is EventActorStatusPropertiesStatus.RUNNING:
            return running()
        if self is EventActorStatusPropertiesStatus.IDLE:
            return idle()
