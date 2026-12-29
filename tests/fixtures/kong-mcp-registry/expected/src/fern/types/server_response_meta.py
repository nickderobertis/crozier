

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .server_response_meta_io_modelcontextprotocol_registry_official import (
    ServerResponseMetaIoModelcontextprotocolRegistryOfficial,
)


class ServerResponseMeta(UniversalBaseModel):
    """
    Registry-managed metadata
    """

    io_modelcontextprotocol_registry_official: typing_extensions.Annotated[
        typing.Optional[ServerResponseMetaIoModelcontextprotocolRegistryOfficial],
        FieldMetadata(alias="io.modelcontextprotocol.registry/official"),
        pydantic.Field(alias="io.modelcontextprotocol.registry/official", description="Official MCP registry metadata"),
    ] = None
    """
    Official MCP registry metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
