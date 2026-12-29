

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorStalledType(enum.StrEnum):
    ACTOR_STALLED = "actor.stalled"

    def visit(self, actor_stalled: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventActorStalledType.ACTOR_STALLED:
            return actor_stalled()
