

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IoFogNodeInfoResponseNatsMode(enum.StrEnum):
    NONE = "none"
    LEAF = "leaf"
    SERVER = "server"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        leaf: typing.Callable[[], T_Result],
        server: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IoFogNodeInfoResponseNatsMode.NONE:
            return none()
        if self is IoFogNodeInfoResponseNatsMode.LEAF:
            return leaf()
        if self is IoFogNodeInfoResponseNatsMode.SERVER:
            return server()
