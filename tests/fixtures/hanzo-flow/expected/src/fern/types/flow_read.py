

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .access_type_enum import AccessTypeEnum


class FlowRead(UniversalBaseModel):
    name: str
    description: typing.Optional[str] = None
    icon: typing.Optional[str] = None
    icon_bg_color: typing.Optional[str] = None
    gradient: typing.Optional[str] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = None
    is_component: typing.Optional[bool] = None
    updated_at: typing.Optional[dt.datetime] = None
    webhook: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Can be used on the webhook endpoint
    """

    endpoint_name: typing.Optional[str] = None
    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The tags of the flow
    """

    locked: typing.Optional[bool] = None
    mcp_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Can be exposed in the MCP server
    """

    action_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the action associated with the flow
    """

    action_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the action associated with the flow
    """

    access_type: typing.Optional[AccessTypeEnum] = None
    id: str
    user_id: typing.Optional[str] = None
    folder_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
