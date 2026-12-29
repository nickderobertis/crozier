

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorRegisteredType(enum.StrEnum):
    ACTOR_REGISTERED = "actor.registered"

    def visit(self, actor_registered: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventActorRegisteredType.ACTOR_REGISTERED:
            return actor_registered()
