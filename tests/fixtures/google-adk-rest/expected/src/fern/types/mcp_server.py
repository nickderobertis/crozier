

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .streamable_http_transport import StreamableHttpTransport


class McpServer(UniversalBaseModel):
    """
    A MCPServer is a server that can be called by the model to perform actions.

    It is a server that implements the MCP protocol. Next ID: 6. This data type is
    not supported in Vertex AI.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the MCPServer.
    """

    streamable_http_transport: typing_extensions.Annotated[
        typing.Optional[StreamableHttpTransport],
        FieldMetadata(alias="streamableHttpTransport"),
        pydantic.Field(
            alias="streamableHttpTransport", description="A transport that can stream HTTP requests and responses."
        ),
    ] = None
    """
    A transport that can stream HTTP requests and responses.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
