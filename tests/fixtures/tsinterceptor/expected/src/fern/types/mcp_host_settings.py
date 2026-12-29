

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mcp_host_settings_server_info import McpHostSettingsServerInfo


class McpHostSettings(UniversalBaseModel):
    server_info: typing_extensions.Annotated[
        typing.Optional[McpHostSettingsServerInfo],
        FieldMetadata(alias="serverInfo"),
        pydantic.Field(alias="serverInfo"),
    ] = None
    instructions: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
