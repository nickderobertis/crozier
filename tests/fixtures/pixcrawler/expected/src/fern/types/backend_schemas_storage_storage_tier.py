

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackendSchemasStorageStorageTier(enum.StrEnum):
    """
    Storage tiers.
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
        if self is BackendSchemasStorageStorageTier.HOT:
            return hot()
        if self is BackendSchemasStorageStorageTier.WARM:
            return warm()
        if self is BackendSchemasStorageStorageTier.COLD:
            return cold()
