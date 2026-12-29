

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .server_response_meta_io_modelcontextprotocol_registry_official_status import (
    ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus,
)


class ServerResponseMetaIoModelcontextprotocolRegistryOfficial(UniversalBaseModel):
    """
    Official MCP registry metadata
    """

    status: typing.Optional[ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus] = pydantic.Field(
        default=None
    )
    """
    Server lifecycle status
    """

    published_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="publishedAt"),
        pydantic.Field(
            alias="publishedAt", description="Timestamp when the server was first published to the registry"
        ),
    ] = None
    """
    Timestamp when the server was first published to the registry
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="Timestamp when the server entry was last updated"),
    ] = None
    """
    Timestamp when the server entry was last updated
    """

    is_latest: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLatest"),
        pydantic.Field(alias="isLatest", description="Whether this is the latest version of the server"),
    ] = None
    """
    Whether this is the latest version of the server
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
