

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .seller_protection_dispute_categories_item import SellerProtectionDisputeCategoriesItem
from .seller_protection_status import SellerProtectionStatus


class SellerProtection(UniversalBaseModel):
    """
    The level of protection offered as defined by [PayPal Seller Protection for Merchants](https://www.paypal.com/us/webapps/mpp/security/seller-protection).
    """

    status: typing.Optional[SellerProtectionStatus] = pydantic.Field(default=None)
    """
    Indicates whether the transaction is eligible for seller protection. For information, see [PayPal Seller Protection for Merchants](https://www.paypal.com/us/webapps/mpp/security/seller-protection).
    """

    dispute_categories: typing.Optional[typing.List[SellerProtectionDisputeCategoriesItem]] = pydantic.Field(
        default=None
    )
    """
    An array of conditions that are covered for the transaction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
