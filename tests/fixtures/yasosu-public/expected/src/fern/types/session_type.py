

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionType(enum.StrEnum):
    WEB = "web"
    PUBLIC_API = "publicApi"

    def visit(self, web: typing.Callable[[], T_Result], public_api: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionType.WEB:
            return web()
        if self is SessionType.PUBLIC_API:
            return public_api()
