

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_attributes import OrderAttributes
from .order_relationships import OrderRelationships


class Order(UniversalBaseModel):
    """
    Order resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: OrderAttributes
    relationships: typing.Optional[OrderRelationships] = pydantic.Field(default=None)
    """
    Related resources to this order resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
