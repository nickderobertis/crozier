

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BoxAuthMechanism(enum.StrEnum):
    DEVELOPER_TOKEN = "developer_token"
    CCG = "ccg"

    def visit(self, developer_token: typing.Callable[[], T_Result], ccg: typing.Callable[[], T_Result]) -> T_Result:
        if self is BoxAuthMechanism.DEVELOPER_TOKEN:
            return developer_token()
        if self is BoxAuthMechanism.CCG:
            return ccg()
