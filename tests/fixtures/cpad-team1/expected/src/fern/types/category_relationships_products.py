

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category_relationships_products_links import CategoryRelationshipsProductsLinks


class CategoryRelationshipsProducts(UniversalBaseModel):
    """
    Products in this category
    """

    links: typing.Optional[CategoryRelationshipsProductsLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
