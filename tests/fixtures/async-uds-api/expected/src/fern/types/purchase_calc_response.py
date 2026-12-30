

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .customer_detail import CustomerDetail
from .purchase_calc import PurchaseCalc


class PurchaseCalcResponse(UniversalBaseModel):
    user: CustomerDetail
    purchase: PurchaseCalc

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
