

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class McpSettings(UniversalBaseModel):
    """
    Model representing MCP settings for a flow.
    """

    id: str
    mcp_enabled: typing.Optional[bool] = None
    action_name: typing.Optional[str] = None
    action_description: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
