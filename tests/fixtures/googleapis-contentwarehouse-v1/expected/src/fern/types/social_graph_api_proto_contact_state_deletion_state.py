

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoContactStateDeletionState(enum.StrEnum):
    DEFAULT = "DEFAULT"
    TRASHED = "TRASHED"

    def visit(self, default: typing.Callable[[], T_Result], trashed: typing.Callable[[], T_Result]) -> T_Result:
        if self is SocialGraphApiProtoContactStateDeletionState.DEFAULT:
            return default()
        if self is SocialGraphApiProtoContactStateDeletionState.TRASHED:
            return trashed()
