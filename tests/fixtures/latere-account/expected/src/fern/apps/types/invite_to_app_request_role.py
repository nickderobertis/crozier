

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class InviteToAppRequestRole(enum.StrEnum):
    VIEWER = "viewer"

    def visit(self, viewer: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteToAppRequestRole.VIEWER:
            return viewer()
