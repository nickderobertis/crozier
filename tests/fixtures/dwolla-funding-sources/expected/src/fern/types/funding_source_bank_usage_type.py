

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FundingSourceBankUsageType(enum.StrEnum):
    """
    The usage type of the bank account. Indicates if this is a settlement account for card network processors.
    """

    CARD_NETWORK = "card-network"

    def visit(self, card_network: typing.Callable[[], T_Result]) -> T_Result:
        if self is FundingSourceBankUsageType.CARD_NETWORK:
            return card_network()
