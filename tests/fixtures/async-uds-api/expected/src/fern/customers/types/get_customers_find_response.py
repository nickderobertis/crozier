

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.customer_detail import CustomerDetail
from ...types.purchase_calc import PurchaseCalc
from ...types.purchase_token_action import PurchaseTokenAction


class GetCustomersFindResponse(UniversalBaseModel):
    user: typing.Optional[CustomerDetail] = None
    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    New long-term payment promo code, if exchangeCode queried.
    """

    type: typing.Optional[PurchaseTokenAction] = None
    purchase: typing.Optional[PurchaseCalc] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
