

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SkuTier(enum.StrEnum):
    """
    The SKU tier. This is based on the SKU name.
    """

    STANDARD = "Standard"

    def visit(self, standard: typing.Callable[[], T_Result]) -> T_Result:
        if self is SkuTier.STANDARD:
            return standard()
