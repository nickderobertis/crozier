

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MessageFilterContext(UniversalBaseModel):
    user: str = pydantic.Field()
    """
    End-user identifier for policy and logging
    """

    source_ip: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="sourceIp"),
        pydantic.Field(alias="sourceIp", description="Originating IP or placeholder"),
    ]
    """
    Originating IP or placeholder
    """

    server_token: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="serverToken"),
        pydantic.Field(alias="serverToken", description="Must match the MCP server's stored token for serverId"),
    ]
    """
    Must match the MCP server's stored token for serverId
    """

    server_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="serverName"),
        pydantic.Field(alias="serverName", description="Must match the registered server name for serverId"),
    ]
    """
    Must match the registered server name for serverId
    """

    server_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="serverId"), pydantic.Field(alias="serverId", description="Managed server id")
    ]
    """
    Managed server id
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="Client id when applicable, or null"),
    ] = None
    """
    Client id when applicable, or null
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
