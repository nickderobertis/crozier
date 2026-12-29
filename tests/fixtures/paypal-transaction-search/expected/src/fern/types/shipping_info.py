

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address


class ShippingInfo(UniversalBaseModel):
    """
    The shipping information.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The recipient's name.
    """

    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    The shipping method that is associated with this order.
    """

    address: typing.Optional[Address] = pydantic.Field(default=None)
    """
    The shipping address that is associated with this order.
    """

    secondary_shipping_address: typing.Optional[Address] = pydantic.Field(default=None)
    """
    The secondary shipping address that is associated with this order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
