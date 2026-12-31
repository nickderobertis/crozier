

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IoFogNodeInfoResponseRouterMode(enum.StrEnum):
    NONE = "none"
    EDGE = "edge"
    INTERIOR = "interior"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        edge: typing.Callable[[], T_Result],
        interior: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IoFogNodeInfoResponseRouterMode.NONE:
            return none()
        if self is IoFogNodeInfoResponseRouterMode.EDGE:
            return edge()
        if self is IoFogNodeInfoResponseRouterMode.INTERIOR:
            return interior()
