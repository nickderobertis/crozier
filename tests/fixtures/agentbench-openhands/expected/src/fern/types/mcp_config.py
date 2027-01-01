

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mcp_stdio_server_config import McpStdioServerConfig
from .mcpshttp_server_config import McpshttpServerConfig
from .mcpsse_server_config import McpsseServerConfig


class McpConfig(UniversalBaseModel):
    """
    Configuration for MCP (Message Control Protocol) settings.

    Attributes:
        sse_servers: List of MCP SSE server configs
        stdio_servers: List of MCP stdio server configs. These servers will be added to the MCP Router running inside runtime container.
        shttp_servers: List of MCP HTTP server configs.
    """

    sse_servers: typing.Optional[typing.List[McpsseServerConfig]] = None
    stdio_servers: typing.Optional[typing.List[McpStdioServerConfig]] = None
    shttp_servers: typing.Optional[typing.List[McpshttpServerConfig]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
