

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MutationAcceptedResourceType(enum.StrEnum):
    BOND = "bond"
    AUCTION = "auction"

    def visit(self, bond: typing.Callable[[], T_Result], auction: typing.Callable[[], T_Result]) -> T_Result:
        if self is MutationAcceptedResourceType.BOND:
            return bond()
        if self is MutationAcceptedResourceType.AUCTION:
            return auction()
