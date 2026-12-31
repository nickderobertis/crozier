

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PaymentAttributes(UniversalBaseModel):
    vendor_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Vendor payment id
    """

    payment_method: typing.Optional[str] = None
    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    Payment amount
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Payment status
    """

    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    payment currency
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Order's creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Order's last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
