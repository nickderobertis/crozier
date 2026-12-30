

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    ALL = "all"
    """
    Full access to your account
    """

    def visit(self, all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is OauthScope.ALL:
            return all_()
