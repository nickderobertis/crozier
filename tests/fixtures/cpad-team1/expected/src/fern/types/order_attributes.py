

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_attributes_order_products_item import OrderAttributesOrderProductsItem
from .order_attributes_status import OrderAttributesStatus


class OrderAttributes(UniversalBaseModel):
    order_products: typing.Optional[typing.List[OrderAttributesOrderProductsItem]] = None
    status: typing.Optional[OrderAttributesStatus] = pydantic.Field(default=None)
    """
    Status of the order.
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
