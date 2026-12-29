

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PartnerDirection(enum.StrEnum):
    """
    Partner direction
    """

    SHARED_BY = "shared-by"
    SHARED_WITH = "shared-with"

    def visit(self, shared_by: typing.Callable[[], T_Result], shared_with: typing.Callable[[], T_Result]) -> T_Result:
        if self is PartnerDirection.SHARED_BY:
            return shared_by()
        if self is PartnerDirection.SHARED_WITH:
            return shared_with()
