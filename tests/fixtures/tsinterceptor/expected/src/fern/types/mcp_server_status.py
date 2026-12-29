

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mcp_server_status_server_info import McpServerStatusServerInfo


class McpServerStatus(UniversalBaseModel):
    server_info: typing_extensions.Annotated[
        typing.Optional[McpServerStatusServerInfo],
        FieldMetadata(alias="serverInfo"),
        pydantic.Field(alias="serverInfo"),
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
