

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsHomeGraphData(UniversalBaseModel):
    """
    Next ID: 8
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(
            alias="agentId",
            description="Agent ID, aka project ID. Used as the AgentDeviceId.agent_id of device when calling Home Graph Service.",
        ),
    ] = None
    """
    Agent ID, aka project ID. Used as the AgentDeviceId.agent_id of device when calling Home Graph Service.
    """

    attributes: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    See go/ha-dev-guide and HomeGraphItem.attribute in //assistant/verticals/homeautomation/proto/home_graph.proto
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="Device ID, used as AgentDeviceId.device_id of device when calling Home Graph Service.",
        ),
    ] = None
    """
    Device ID, used as AgentDeviceId.device_id of device when calling Home Graph Service.
    """

    device_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceType"),
        pydantic.Field(
            alias="deviceType",
            description="HGS device type. See java/com/google/home/graph/service/config/protoconf.pi for the exhaustive list of type strings.",
        ),
    ] = None
    """
    HGS device type. See java/com/google/home/graph/service/config/protoconf.pi for the exhaustive list of type strings.
    """

    should_write_to_home_graph: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shouldWriteToHomeGraph"),
        pydantic.Field(
            alias="shouldWriteToHomeGraph",
            description="Whether device data should be written to Home Graph via Assistant device_settings. Assistant SDK and Google Home write their devices into Home Graph through AssistantSettingsService, while Home Automation Partner devices (e.g. SmartThings, Philips Hue, Nest, TP-Link, etc.) don't need to be written to Home Graph through AssistantSettingsService. This field decides whether AssistantSettingsService writes devices to Home Graph or not.",
        ),
    ] = None
    """
    Whether device data should be written to Home Graph via Assistant device_settings. Assistant SDK and Google Home write their devices into Home Graph through AssistantSettingsService, while Home Automation Partner devices (e.g. SmartThings, Philips Hue, Nest, TP-Link, etc.) don't need to be written to Home Graph through AssistantSettingsService. This field decides whether AssistantSettingsService writes devices to Home Graph or not.
    """

    supported_traits: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportedTraits"),
        pydantic.Field(
            alias="supportedTraits",
            description="Supported traits of the device. See java/com/google/home/graph/service/config/protoconf.pi for the exhaustive list of trait-strings.",
        ),
    ] = None
    """
    Supported traits of the device. See java/com/google/home/graph/service/config/protoconf.pi for the exhaustive list of trait-strings.
    """

    supports_direct_response: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsDirectResponse"),
        pydantic.Field(
            alias="supportsDirectResponse",
            description="Whether the device supports direct response. See HomeGraphItem.supports_direct_response in //assistant/verticals/homeautomation/proto/home_graph.proto",
        ),
    ] = None
    """
    Whether the device supports direct response. See HomeGraphItem.supports_direct_response in //assistant/verticals/homeautomation/proto/home_graph.proto
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
