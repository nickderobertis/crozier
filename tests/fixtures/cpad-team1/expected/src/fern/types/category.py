

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category_attributes import CategoryAttributes
from .category_relationships import CategoryRelationships


class Category(UniversalBaseModel):
    """
    Cateogry resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: CategoryAttributes
    relationships: typing.Optional[CategoryRelationships] = pydantic.Field(default=None)
    """
    Related resources to this category resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
