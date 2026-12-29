

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PartnershipType(enum.StrEnum):
    """
    The data type.
    """

    PARTNERSHIP = "partnership"

    def visit(self, partnership: typing.Callable[[], T_Result]) -> T_Result:
        if self is PartnershipType.PARTNERSHIP:
            return partnership()
