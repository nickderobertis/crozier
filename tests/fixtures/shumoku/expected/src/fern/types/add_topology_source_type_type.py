

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddTopologySourceTypeType(enum.StrEnum):
    MANUAL = "manual"

    def visit(self, manual: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddTopologySourceTypeType.MANUAL:
            return manual()
