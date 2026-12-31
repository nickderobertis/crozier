

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_relationships_category_links import ProductRelationshipsCategoryLinks


class ProductRelationshipsCategory(UniversalBaseModel):
    """
    Product's Category
    """

    links: typing.Optional[ProductRelationshipsCategoryLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
