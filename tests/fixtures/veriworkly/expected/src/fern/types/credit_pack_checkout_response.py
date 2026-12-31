

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .credit_pack_checkout_response_data import CreditPackCheckoutResponseData


class CreditPackCheckoutResponse(UniversalBaseModel):
    success: bool
    message: str
    data: CreditPackCheckoutResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
