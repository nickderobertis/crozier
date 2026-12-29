

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventActorRegisteredPropertiesMode(enum.StrEnum):
    PEER = "peer"
    SUBAGENT = "subagent"
    MAIN = "main"

    def visit(
        self,
        peer: typing.Callable[[], T_Result],
        subagent: typing.Callable[[], T_Result],
        main: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventActorRegisteredPropertiesMode.PEER:
            return peer()
        if self is EventActorRegisteredPropertiesMode.SUBAGENT:
            return subagent()
        if self is EventActorRegisteredPropertiesMode.MAIN:
            return main()
