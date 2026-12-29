

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsMerchantRiskAddressMatchLevel(enum.StrEnum):
    """
    Level of match between delivery and billing addresses
    """

    FULL_MATCH = "FullMatch"
    PARTIAL_MATCH = "PartialMatch"
    NO_MATCH = "NoMatch"
    NOT_APPLICABLE = "NotApplicable"

    def visit(
        self,
        full_match: typing.Callable[[], T_Result],
        partial_match: typing.Callable[[], T_Result],
        no_match: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeTransactionIndicatorsMerchantRiskAddressMatchLevel.FULL_MATCH:
            return full_match()
        if self is AeTransactionIndicatorsMerchantRiskAddressMatchLevel.PARTIAL_MATCH:
            return partial_match()
        if self is AeTransactionIndicatorsMerchantRiskAddressMatchLevel.NO_MATCH:
            return no_match()
        if self is AeTransactionIndicatorsMerchantRiskAddressMatchLevel.NOT_APPLICABLE:
            return not_applicable()
