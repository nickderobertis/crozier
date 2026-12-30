

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSupportedFeaturesTransactionsVersion(enum.StrEnum):
    """
    The version of transactions which the client supports.
    """

    NO_TRANSACTIONS = "NO_TRANSACTIONS"
    TRANSACTIONS_INITIAL_LAUNCH = "TRANSACTIONS_INITIAL_LAUNCH"
    TRANSACTIONS_V2 = "TRANSACTIONS_V2"
    TRANSACTIONS_V3 = "TRANSACTIONS_V3"

    def visit(
        self,
        no_transactions: typing.Callable[[], T_Result],
        transactions_initial_launch: typing.Callable[[], T_Result],
        transactions_v2: typing.Callable[[], T_Result],
        transactions_v3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSupportedFeaturesTransactionsVersion.NO_TRANSACTIONS:
            return no_transactions()
        if self is AssistantApiSupportedFeaturesTransactionsVersion.TRANSACTIONS_INITIAL_LAUNCH:
            return transactions_initial_launch()
        if self is AssistantApiSupportedFeaturesTransactionsVersion.TRANSACTIONS_V2:
            return transactions_v2()
        if self is AssistantApiSupportedFeaturesTransactionsVersion.TRANSACTIONS_V3:
            return transactions_v3()
