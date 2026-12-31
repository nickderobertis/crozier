

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SellerProtectionStatus(enum.StrEnum):
    """
    Indicates whether the transaction is eligible for seller protection. For information, see [PayPal Seller Protection for Merchants](https://www.paypal.com/us/webapps/mpp/security/seller-protection).
    """

    ELIGIBLE = "ELIGIBLE"
    PARTIALLY_ELIGIBLE = "PARTIALLY_ELIGIBLE"
    NOT_ELIGIBLE = "NOT_ELIGIBLE"

    def visit(
        self,
        eligible: typing.Callable[[], T_Result],
        partially_eligible: typing.Callable[[], T_Result],
        not_eligible: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SellerProtectionStatus.ELIGIBLE:
            return eligible()
        if self is SellerProtectionStatus.PARTIALLY_ELIGIBLE:
            return partially_eligible()
        if self is SellerProtectionStatus.NOT_ELIGIBLE:
            return not_eligible()
