

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class McpHostSettingsServerInfo(UniversalBaseModel):
    name: typing.Optional[str] = None
    version: typing.Optional[str] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    website_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="websiteUrl"), pydantic.Field(alias="websiteUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
