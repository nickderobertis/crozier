

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleTransactionType(enum.StrEnum):
    """
    Defines the type of transaction to which the rule applies.
      * TRANSFER - Default. Transfers funds from one account to another
      * CONTRACT_CALL - Calls a smart contract, mainly for DeFi operations.
      * APPROVE - Allows a smart contract to withdraw from a designated wallet.
      * MINT - Perform a mint operation (increase supply) on a supported token
      * BURN - Perform a burn operation (reduce supply) on a supported token
      * SUPPLY - Use for DeFi to lend assets
      * REDEEM - Use for DeFi to get lending back
      * STAKE - Allows you to allocate and lock certain assets for earning staking rewards.
      * RAW - An off-chain message with no predefined format, use it to sign any message with your private key.
      * TYPED_MESSAGE - An off-chain message type that follows a predefined format, used to sign specific messages that are not actual transactions.
    """

    TRANSFER = "TRANSFER"
    CONTRACT_CALL = "CONTRACT_CALL"
    APPROVE = "APPROVE"
    MINT = "MINT"
    BURN = "BURN"
    SUPPLY = "SUPPLY"
    REDEEM = "REDEEM"
    STAKE = "STAKE"
    RAW = "RAW"
    TYPED_MESSAGE = "TYPED_MESSAGE"

    def visit(
        self,
        transfer: typing.Callable[[], T_Result],
        contract_call: typing.Callable[[], T_Result],
        approve: typing.Callable[[], T_Result],
        mint: typing.Callable[[], T_Result],
        burn: typing.Callable[[], T_Result],
        supply: typing.Callable[[], T_Result],
        redeem: typing.Callable[[], T_Result],
        stake: typing.Callable[[], T_Result],
        raw: typing.Callable[[], T_Result],
        typed_message: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyRuleTransactionType.TRANSFER:
            return transfer()
        if self is PolicyRuleTransactionType.CONTRACT_CALL:
            return contract_call()
        if self is PolicyRuleTransactionType.APPROVE:
            return approve()
        if self is PolicyRuleTransactionType.MINT:
            return mint()
        if self is PolicyRuleTransactionType.BURN:
            return burn()
        if self is PolicyRuleTransactionType.SUPPLY:
            return supply()
        if self is PolicyRuleTransactionType.REDEEM:
            return redeem()
        if self is PolicyRuleTransactionType.STAKE:
            return stake()
        if self is PolicyRuleTransactionType.RAW:
            return raw()
        if self is PolicyRuleTransactionType.TYPED_MESSAGE:
            return typed_message()
