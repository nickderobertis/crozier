

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime


class AgreedRefundDetails(UniversalBaseModel):
    """
    Details of Agreed Refund between customer and merchant.
    """

    merchant_agreed_refund: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether merchant has agreed to refund the buyer or not.
    """

    merchant_agreed_refund_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time proposed by merchant to provide the refund, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
