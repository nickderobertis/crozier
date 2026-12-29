

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventHookExecutedPropertiesEvent(enum.StrEnum):
    ACTOR_PRE_STOP = "actor.preStop"
    ACTOR_POST_STOP = "actor.postStop"

    def visit(
        self, actor_pre_stop: typing.Callable[[], T_Result], actor_post_stop: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is EventHookExecutedPropertiesEvent.ACTOR_PRE_STOP:
            return actor_pre_stop()
        if self is EventHookExecutedPropertiesEvent.ACTOR_POST_STOP:
            return actor_post_stop()
