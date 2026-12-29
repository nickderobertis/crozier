

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActorTokenObject(enum.StrEnum):
    ACTOR_TOKEN = "actor_token"

    def visit(self, actor_token: typing.Callable[[], T_Result]) -> T_Result:
        if self is ActorTokenObject.ACTOR_TOKEN:
            return actor_token()
