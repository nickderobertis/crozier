

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_attributes import ProductAttributes
from .product_relationships import ProductRelationships


class Product(UniversalBaseModel):
    """
    Product resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: ProductAttributes
    relationships: typing.Optional[ProductRelationships] = pydantic.Field(default=None)
    """
    Related resources to this product resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
