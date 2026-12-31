

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseVia(enum.StrEnum):
    """
    How the release was asked for.
    """

    PUSH = "push"
    API = "api"

    def visit(self, push: typing.Callable[[], T_Result], api: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReleaseVia.PUSH:
            return push()
        if self is ReleaseVia.API:
            return api()
