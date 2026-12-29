

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorStuckType(enum.StrEnum):
    ACTOR_STUCK = "actor.stuck"

    def visit(self, actor_stuck: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventActorStuckType.ACTOR_STUCK:
            return actor_stuck()
