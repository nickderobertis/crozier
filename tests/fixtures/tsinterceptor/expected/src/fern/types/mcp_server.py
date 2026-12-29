

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mcp_server_config import McpServerConfig
from .mcp_server_security import McpServerSecurity
from .mcp_server_status import McpServerStatus


class McpServer(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    config: typing.Optional[McpServerConfig] = None
    enabled: typing.Optional[bool] = None
    security: typing.Optional[McpServerSecurity] = pydantic.Field(default=None)
    """
    Security type for the server
    """

    status: typing.Optional[McpServerStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
