

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_agent_information_auth_type import (
    AssistantVerticalsHomeautomationProtoAgentInformationAuthType,
)
from .assistant_verticals_homeautomation_proto_agent_information_device_source import (
    AssistantVerticalsHomeautomationProtoAgentInformationDeviceSource,
)
from .assistant_verticals_homeautomation_proto_agent_information_execution_path import (
    AssistantVerticalsHomeautomationProtoAgentInformationExecutionPath,
)


class AssistantVerticalsHomeautomationProtoAgentInformation(UniversalBaseModel):
    """
    AgentInformation represents the details needed to support both 1P and 3P partnerships for Home Automation. Next ID: 7
    """

    auth_type: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoAgentInformationAuthType],
        FieldMetadata(alias="authType"),
        pydantic.Field(alias="authType"),
    ] = None
    device_source: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoAgentInformationDeviceSource],
        FieldMetadata(alias="deviceSource"),
        pydantic.Field(alias="deviceSource"),
    ] = None
    execution_path: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoAgentInformationExecutionPath],
        FieldMetadata(alias="executionPath"),
        pydantic.Field(alias="executionPath"),
    ] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique Agent ID which maps to a specific Agent. Not using Agent Name here as it may change over time.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Agent's foreign key that uniquely identifies a user's device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
