

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarketplaceBlueprintSourceType(enum.StrEnum):
    MARKETPLACE = "marketplace"

    def visit(self, marketplace: typing.Callable[[], T_Result]) -> T_Result:
        if self is MarketplaceBlueprintSourceType.MARKETPLACE:
            return marketplace()
