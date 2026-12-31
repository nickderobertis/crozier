

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleErrorErrorField(enum.StrEnum):
    """
    The field which the error relates to
    * operator - transaction initiator
    * operators - transaction initiators
    * authorizationGroups - transaction authorizer groups
    * designatedSigner - transaction signer
    * designatedSigners - transaction signers
    * contractMethods - contract methods
    * amountAggregation - transaction amount aggregation configuration
    * src - transaction source asset configuration
    * dst - transaction destination asset configuration
    """

    OPERATOR = "operator"
    OPERATORS = "operators"
    AUTHORIZATION_GROUPS = "authorizationGroups"
    DESIGNATED_SIGNER = "designatedSigner"
    DESIGNATED_SIGNERS = "designatedSigners"
    CONTRACT_METHODS = "contractMethods"
    AMOUNT_AGGREGATION = "amountAggregation"
    SRC = "src"
    DST = "dst"

    def visit(
        self,
        operator: typing.Callable[[], T_Result],
        operators: typing.Callable[[], T_Result],
        authorization_groups: typing.Callable[[], T_Result],
        designated_signer: typing.Callable[[], T_Result],
        designated_signers: typing.Callable[[], T_Result],
        contract_methods: typing.Callable[[], T_Result],
        amount_aggregation: typing.Callable[[], T_Result],
        src: typing.Callable[[], T_Result],
        dst: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyRuleErrorErrorField.OPERATOR:
            return operator()
        if self is PolicyRuleErrorErrorField.OPERATORS:
            return operators()
        if self is PolicyRuleErrorErrorField.AUTHORIZATION_GROUPS:
            return authorization_groups()
        if self is PolicyRuleErrorErrorField.DESIGNATED_SIGNER:
            return designated_signer()
        if self is PolicyRuleErrorErrorField.DESIGNATED_SIGNERS:
            return designated_signers()
        if self is PolicyRuleErrorErrorField.CONTRACT_METHODS:
            return contract_methods()
        if self is PolicyRuleErrorErrorField.AMOUNT_AGGREGATION:
            return amount_aggregation()
        if self is PolicyRuleErrorErrorField.SRC:
            return src()
        if self is PolicyRuleErrorErrorField.DST:
            return dst()
