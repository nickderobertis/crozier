

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category_relationships_parent_category import CategoryRelationshipsParentCategory
from .category_relationships_products import CategoryRelationshipsProducts


class CategoryRelationships(UniversalBaseModel):
    """
    Related resources to this category resource
    """

    products: typing.Optional[CategoryRelationshipsProducts] = pydantic.Field(default=None)
    """
    Products in this category
    """

    parent_category: typing.Optional[CategoryRelationshipsParentCategory] = pydantic.Field(default=None)
    """
    The parent category of this category if it exist
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
