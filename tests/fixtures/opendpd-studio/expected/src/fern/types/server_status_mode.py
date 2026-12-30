

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServerStatusMode(enum.StrEnum):
    WEB = "web"
    LOCAL = "local"

    def visit(self, web: typing.Callable[[], T_Result], local: typing.Callable[[], T_Result]) -> T_Result:
        if self is ServerStatusMode.WEB:
            return web()
        if self is ServerStatusMode.LOCAL:
            return local()
