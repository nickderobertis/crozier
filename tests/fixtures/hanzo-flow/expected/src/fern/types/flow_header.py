

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .access_type_enum import AccessTypeEnum


class FlowHeader(UniversalBaseModel):
    """
    Model representing a header for a flow - Without the data.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the flow
    """

    name: str = pydantic.Field()
    """
    The name of the flow
    """

    folder_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the folder containing the flow. None if not associated with a folder
    """

    is_component: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag indicating whether the flow is a component
    """

    endpoint_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the endpoint associated with this flow
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of the flow
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The data of the component, if is_component is True
    """

    access_type: typing.Optional[AccessTypeEnum] = pydantic.Field(default=None)
    """
    The access type of the flow
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The tags of the flow
    """

    mcp_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag indicating whether the flow is exposed in the MCP server
    """

    action_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the action associated with the flow
    """

    action_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the action associated with the flow
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
