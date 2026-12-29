

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorStatusType(enum.StrEnum):
    ACTOR_STATUS = "actor.status"

    def visit(self, actor_status: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventActorStatusType.ACTOR_STATUS:
            return actor_status()
