

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_relationships_products_data_item import OrderRelationshipsProductsDataItem
from .order_relationships_products_links import OrderRelationshipsProductsLinks


class OrderRelationshipsProducts(UniversalBaseModel):
    """
    Products in this order
    """

    links: typing.Optional[OrderRelationshipsProductsLinks] = None
    data: typing.Optional[typing.List[OrderRelationshipsProductsDataItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
