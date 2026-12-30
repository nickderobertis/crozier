

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantVerticalsHomeautomationProtoAgentDeviceId(UniversalBaseModel):
    """
    An agent + device pair that uniquely identifies a device.
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(
            alias="agentId", description="The agent's ID. Generally it is the agent's Google pantheon project id."
        ),
    ] = None
    """
    The agent's ID. Generally it is the agent's Google pantheon project id.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="Device ID defined by the agent."),
    ] = None
    """
    Device ID defined by the agent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
