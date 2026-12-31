

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GachaRarity(enum.StrEnum):
    """
    Rarity level of the gacha.
    """

    COMMON = "common"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"

    def visit(
        self,
        common: typing.Callable[[], T_Result],
        rare: typing.Callable[[], T_Result],
        epic: typing.Callable[[], T_Result],
        legendary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GachaRarity.COMMON:
            return common()
        if self is GachaRarity.RARE:
            return rare()
        if self is GachaRarity.EPIC:
            return epic()
        if self is GachaRarity.LEGENDARY:
            return legendary()
