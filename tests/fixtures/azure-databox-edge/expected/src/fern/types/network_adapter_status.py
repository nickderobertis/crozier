

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NetworkAdapterStatus(enum.StrEnum):
    """
    Value indicating whether this adapter is valid.
    """

    INACTIVE = "Inactive"
    ACTIVE = "Active"

    def visit(self, inactive: typing.Callable[[], T_Result], active: typing.Callable[[], T_Result]) -> T_Result:
        if self is NetworkAdapterStatus.INACTIVE:
            return inactive()
        if self is NetworkAdapterStatus.ACTIVE:
            return active()
