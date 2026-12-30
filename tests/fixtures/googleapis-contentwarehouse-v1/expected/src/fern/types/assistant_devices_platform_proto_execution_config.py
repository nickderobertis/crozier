

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_execution_config_local_execution_type import (
    AssistantDevicesPlatformProtoExecutionConfigLocalExecutionType,
)
from .assistant_devices_platform_proto_execution_config_remote_execution_type import (
    AssistantDevicesPlatformProtoExecutionConfigRemoteExecutionType,
)


class AssistantDevicesPlatformProtoExecutionConfig(UniversalBaseModel):
    """
    Specifies the routing capabilities of the Intent. It will apply only when the Intent is triggered. Next ID: 8
    """

    cloud_endpoint_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cloudEndpointName"),
        pydantic.Field(
            alias="cloudEndpointName",
            description="Instructions for performing a cloud execution request for the Intent when the execution_type is set to CLOUD. If non-empty, then the device execution would be routed to the CloudEndpoint specified by this name. The Account Linking exchange may be performed to fetch the OAuth access token, and the access token will be included in the HTTP header.",
        ),
    ] = None
    """
    Instructions for performing a cloud execution request for the Intent when the execution_type is set to CLOUD. If non-empty, then the device execution would be routed to the CloudEndpoint specified by this name. The Account Linking exchange may be performed to fetch the OAuth access token, and the access token will be included in the HTTP header.
    """

    cloud_intent_translation_disabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="cloudIntentTranslationDisabled"),
        pydantic.Field(
            alias="cloudIntentTranslationDisabled",
            description="If this field is set, then the Syndication cloud call will be disabled for this intent. Note this only applies if any Syndication cloud endpoint is associated with the Device Model, otherwise setting this field does nothing. By default, all Intents that are enabled and supported by the Syndication API will be routed through the Syndication cloud endpoint if it's provided.",
        ),
    ] = None
    """
    If this field is set, then the Syndication cloud call will be disabled for this intent. Note this only applies if any Syndication cloud endpoint is associated with the Device Model, otherwise setting this field does nothing. By default, all Intents that are enabled and supported by the Syndication API will be routed through the Syndication cloud endpoint if it's provided.
    """

    intent_command_format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intentCommandFormat"),
        pydantic.Field(
            alias="intentCommandFormat",
            description='Specifies the intent command format for this Action. For example, in order to launch an Android intent instead of receiving the device action payload on the client, then this field can be set with "intent:/#Intent;...;my_extra={$.params.channels[0].channelCode};end" The parameter "{$.params.channels[0].channelCode}" is in JSON path format, and will be replaced with the content from the original device action payload. Thus, with # JSON "execution": [ { "command": "action.devices.commands.SelectChannel", "params": { "channels": [{ "channelName": "exampleChannel", "channelCode": "1-1" }] } } ] as the original action result, then the final result would look like "intent:/#Intent;...;my_extra=\\"1-1\\";end" ',
        ),
    ] = None
    """
    Specifies the intent command format for this Action. For example, in order to launch an Android intent instead of receiving the device action payload on the client, then this field can be set with "intent:/#Intent;...;my_extra={$.params.channels[0].channelCode};end" The parameter "{$.params.channels[0].channelCode}" is in JSON path format, and will be replaced with the content from the original device action payload. Thus, with # JSON "execution": [ { "command": "action.devices.commands.SelectChannel", "params": { "channels": [{ "channelName": "exampleChannel", "channelCode": "1-1" }] } } ] as the original action result, then the final result would look like "intent:/#Intent;...;my_extra=\\"1-1\\";end" 
    """

    local_disabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="localDisabled"),
        pydantic.Field(
            alias="localDisabled",
            description="If this field is set, then local execution capability is disabled for all matching intents.",
        ),
    ] = None
    """
    If this field is set, then local execution capability is disabled for all matching intents.
    """

    local_execution_type: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoExecutionConfigLocalExecutionType],
        FieldMetadata(alias="localExecutionType"),
        pydantic.Field(
            alias="localExecutionType",
            description="Specifies how to execute this Action when it is invoked locally (from the same device.)",
        ),
    ] = None
    """
    Specifies how to execute this Action when it is invoked locally (from the same device.)
    """

    remote_disabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="remoteDisabled"),
        pydantic.Field(
            alias="remoteDisabled",
            description="If this field is set, then remote execution capability is disabled for all matching intents.",
        ),
    ] = None
    """
    If this field is set, then remote execution capability is disabled for all matching intents.
    """

    remote_execution_type: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoExecutionConfigRemoteExecutionType],
        FieldMetadata(alias="remoteExecutionType"),
        pydantic.Field(
            alias="remoteExecutionType",
            description="Specifies how to execute this Action when it is invoked remotely (from a different device.)",
        ),
    ] = None
    """
    Specifies how to execute this Action when it is invoked remotely (from a different device.)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
