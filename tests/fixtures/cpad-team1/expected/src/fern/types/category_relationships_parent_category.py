

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category_relationships_parent_category_data import CategoryRelationshipsParentCategoryData
from .category_relationships_parent_category_links import CategoryRelationshipsParentCategoryLinks


class CategoryRelationshipsParentCategory(UniversalBaseModel):
    """
    The parent category of this category if it exist
    """

    links: typing.Optional[CategoryRelationshipsParentCategoryLinks] = None
    data: typing.Optional[CategoryRelationshipsParentCategoryData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
