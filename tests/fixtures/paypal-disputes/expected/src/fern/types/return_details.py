

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .return_details_mode import ReturnDetailsMode


class ReturnDetails(UniversalBaseModel):
    """
    The return details for the product.
    """

    return_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the product was returned, [Internet date and time format](http://tools.ietf.org/html/rfc3339#section-5.6).
    """

    mode: typing.Optional[ReturnDetailsMode] = pydantic.Field(default=None)
    """
    The method that the customer used to return the product.
    """

    receipt: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether customer has the return receipt.
    """

    return_confirmation_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The confirmation number for the item return.
    """

    returned: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, indicates that the item was returned but the seller refused to accept the return and if `false`, indicates the item was not attempted to return.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
