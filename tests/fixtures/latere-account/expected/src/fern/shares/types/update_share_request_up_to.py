

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateShareRequestUpTo(enum.StrEnum):
    LATEST = "latest"

    def visit(self, latest: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateShareRequestUpTo.LATEST:
            return latest()
