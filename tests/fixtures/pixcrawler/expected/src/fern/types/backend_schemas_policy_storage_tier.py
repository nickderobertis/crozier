

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackendSchemasPolicyStorageTier(enum.StrEnum):
    """
    Storage tier enumeration.
    """

    HOT = "hot"
    WARM = "warm"
    COLD = "cold"

    def visit(
        self,
        hot: typing.Callable[[], T_Result],
        warm: typing.Callable[[], T_Result],
        cold: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackendSchemasPolicyStorageTier.HOT:
            return hot()
        if self is BackendSchemasPolicyStorageTier.WARM:
            return warm()
        if self is BackendSchemasPolicyStorageTier.COLD:
            return cold()
