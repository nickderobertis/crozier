

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleAction(enum.StrEnum):
    """
    Defines what occurs when a transaction meets the rule's criteria
    * ALLOW - The transaction goes through and can be signed without requiring additional approvals
    * BLOCK - The transaction is automatically blocked
    * 2-TIER - Only these users or user groups can approve
               If any of them reject the transaction before the required approval threshold is met, the transaction doesn't go through
               The list of entities are set is "authorizationGroups" field
    """

    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
    TWO_TIER = "2-TIER"

    def visit(
        self,
        allow: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
        two_tier: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyRuleAction.ALLOW:
            return allow()
        if self is PolicyRuleAction.BLOCK:
            return block()
        if self is PolicyRuleAction.TWO_TIER:
            return two_tier()
