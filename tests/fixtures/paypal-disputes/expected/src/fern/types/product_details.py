

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .product_details_product_received import ProductDetailsProductReceived
from .return_details import ReturnDetails
from .sub_reasons_list import SubReasonsList


class ProductDetails(UniversalBaseModel):
    """
    The product information.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The product description.
    """

    product_received: typing.Optional[ProductDetailsProductReceived] = pydantic.Field(default=None)
    """
    Indicates whether the product was, or was not, received or returned.
    """

    product_received_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when product was delivered.
    """

    expected_delivery_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The expected delivery date and time of the product.
    """

    sub_reasons: typing.Optional[SubReasonsList] = None
    purchase_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL where the customer purchased the product.
    """

    return_details: typing.Optional[ReturnDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
