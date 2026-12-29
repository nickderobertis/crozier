

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .plugin_method_response_dto import PluginMethodResponseDto


class PluginResponseDto(UniversalBaseModel):
    author: str = pydantic.Field()
    """
    Plugin author
    """

    created_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    description: str = pydantic.Field()
    """
    Plugin description
    """

    id: str = pydantic.Field()
    """
    Plugin ID
    """

    methods: typing.List[PluginMethodResponseDto] = pydantic.Field()
    """
    Plugin methods
    """

    name: str = pydantic.Field()
    """
    Plugin name
    """

    title: str = pydantic.Field()
    """
    Plugin title
    """

    updated_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    version: str = pydantic.Field()
    """
    Plugin version
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
