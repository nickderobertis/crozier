

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WhoamiResultMode(enum.StrEnum):
    PER_USER = "per_user"
    SYSTEM = "system"

    def visit(self, per_user: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is WhoamiResultMode.PER_USER:
            return per_user()
        if self is WhoamiResultMode.SYSTEM:
            return system()
