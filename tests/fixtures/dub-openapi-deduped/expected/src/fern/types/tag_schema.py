

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_schema_color import TagSchemaColor


class TagSchema(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique ID of the tag.
    """

    name: str = pydantic.Field()
    """
    The name of the tag.
    """

    color: TagSchemaColor = pydantic.Field()
    """
    The color of the tag.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
