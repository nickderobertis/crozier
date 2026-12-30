

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserConnectionType(enum.StrEnum):
    WEB = "WEB"
    CORE = "CORE"
    WEBRMI = "WEBRMI"
    FEDERATE = "FEDERATE"

    def visit(
        self,
        web: typing.Callable[[], T_Result],
        core: typing.Callable[[], T_Result],
        webrmi: typing.Callable[[], T_Result],
        federate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserConnectionType.WEB:
            return web()
        if self is UserConnectionType.CORE:
            return core()
        if self is UserConnectionType.WEBRMI:
            return webrmi()
        if self is UserConnectionType.FEDERATE:
            return federate()
