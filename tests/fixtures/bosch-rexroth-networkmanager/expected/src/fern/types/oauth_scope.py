

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    DUMMY = "dummy"
    """
    Dummy scope (scopes not used)
    """

    def visit(self, dummy: typing.Callable[[], T_Result]) -> T_Result:
        if self is OauthScope.DUMMY:
            return dummy()
