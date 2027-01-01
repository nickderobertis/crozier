

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicySrcOrDestSubType(enum.StrEnum):
    """
    * EXTERNAL - A whitelisted wallet assigned as external is typically used for addresses managed by your clients and counterparties
    * INTERNAL - A whitelisted wallet assigned as internal, is typically used for addresses that you control outside of your Fireblocks workspace
    * CONTRACT - A whitelisted wallet assigned as contract is for identifying and managing external smart contracts
    * EXCHANGETEST - Exchanges which operate only on testnet assets
    * "*" - All subtypes
    """

    EXTERNAL = "EXTERNAL"
    INTERNAL = "INTERNAL"
    CONTRACT = "CONTRACT"
    EXCHANGETEST = "EXCHANGETEST"
    ALL = "*"

    def visit(
        self,
        external: typing.Callable[[], T_Result],
        internal: typing.Callable[[], T_Result],
        contract: typing.Callable[[], T_Result],
        exchangetest: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicySrcOrDestSubType.EXTERNAL:
            return external()
        if self is PolicySrcOrDestSubType.INTERNAL:
            return internal()
        if self is PolicySrcOrDestSubType.CONTRACT:
            return contract()
        if self is PolicySrcOrDestSubType.EXCHANGETEST:
            return exchangetest()
        if self is PolicySrcOrDestSubType.ALL:
            return all_()
