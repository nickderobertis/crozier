

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_relationships_owner import OrderRelationshipsOwner
from .order_relationships_products import OrderRelationshipsProducts


class OrderRelationships(UniversalBaseModel):
    """
    Related resources to this order resource
    """

    products: typing.Optional[OrderRelationshipsProducts] = pydantic.Field(default=None)
    """
    Products in this order
    """

    owner: typing.Optional[OrderRelationshipsOwner] = pydantic.Field(default=None)
    """
    Order owner
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
