

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClientServerData(UniversalBaseModel):
    client_server_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="clientServerId"),
        pydantic.Field(alias="clientServerId", description="Unique identifier for the client-server relationship"),
    ]
    """
    Unique identifier for the client-server relationship
    """

    client_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId", description="ID of the client")
    ]
    """
    ID of the client
    """

    server_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="serverId"), pydantic.Field(alias="serverId", description="ID of the server")
    ]
    """
    ID of the server
    """

    client_server_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="clientServerName"),
        pydantic.Field(alias="clientServerName", description="Name by which the client refers to this server"),
    ]
    """
    Name by which the client refers to this server
    """

    tool_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="toolNames"),
        pydantic.Field(alias="toolNames", description="Optional subset of tools to expose to this client"),
    ] = None
    """
    Optional subset of tools to expose to this client
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="When the relationship was created"),
    ]
    """
    When the relationship was created
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="When the relationship was last updated"),
    ]
    """
    When the relationship was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
