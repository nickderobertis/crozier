

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StreamableHttpTransport(UniversalBaseModel):
    """
    A transport that can stream HTTP requests and responses.

    Next ID: 6. This data type is not supported in Vertex AI.
    """

    headers: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Optional: Fields for authentication headers, timeouts, etc., if needed.
    """

    sse_read_timeout: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sseReadTimeout"),
        pydantic.Field(alias="sseReadTimeout", description="Timeout for SSE read operations."),
    ] = None
    """
    Timeout for SSE read operations.
    """

    terminate_on_close: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="terminateOnClose"),
        pydantic.Field(
            alias="terminateOnClose", description="Whether to close the client session when the transport closes."
        ),
    ] = None
    """
    Whether to close the client session when the transport closes.
    """

    timeout: typing.Optional[str] = pydantic.Field(default=None)
    """
    HTTP timeout for regular operations.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
