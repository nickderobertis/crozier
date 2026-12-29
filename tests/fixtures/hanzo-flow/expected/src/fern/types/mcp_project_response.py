

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auth_settings import AuthSettings
from .mcp_settings import McpSettings


class McpProjectResponse(UniversalBaseModel):
    """
    Response model for MCP project tools with auth settings.
    """

    tools: typing.List[McpSettings]
    auth_settings: typing.Optional[AuthSettings] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
