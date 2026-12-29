

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionDaemonRequestType(enum.StrEnum):
    DAEMON = "daemon"

    def visit(self, daemon: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionDaemonRequestType.DAEMON:
            return daemon()
