

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_cast_assistant_setting_linking_result import AssistantApiCastAssistantSettingLinkingResult
from .assistant_api_logging_only_data_assistant_settings_source import (
    AssistantApiLoggingOnlyDataAssistantSettingsSource,
)


class AssistantApiLoggingOnlyData(UniversalBaseModel):
    """
    Data which is produced for logging and debugging. Servers MUST NOT use this for any other purposes, such as branching on it. Next ID: 16
    """

    acp_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="acpVersion"),
        pydantic.Field(
            alias="acpVersion",
            description="A user-readable string describing the ACP version (go/acp-version) of the client app used by the user to originate the conversation.",
        ),
    ] = None
    """
    A user-readable string describing the ACP version (go/acp-version) of the client app used by the user to originate the conversation.
    """

    android_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="androidId"),
        pydantic.Field(
            alias="androidId",
            description="Random identifier assigned to Android mobile devices. Older logs may have previously stored other kinds of android IDs in this field, but all current logs should use the GServices Id. See go/androidids.",
        ),
    ] = None
    """
    Random identifier assigned to Android mobile devices. Older logs may have previously stored other kinds of android IDs in this field, but all current logs should use the GServices Id. See go/androidids.
    """

    app_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appVersion"),
        pydantic.Field(
            alias="appVersion",
            description="A user-readable string describing the version of the client app used by the user to originate the conversation.",
        ),
    ] = None
    """
    A user-readable string describing the version of the client app used by the user to originate the conversation.
    """

    assistant_settings_source: typing_extensions.Annotated[
        typing.Optional[AssistantApiLoggingOnlyDataAssistantSettingsSource],
        FieldMetadata(alias="assistantSettingsSource"),
        pydantic.Field(
            alias="assistantSettingsSource",
            description="An enum specifying when was this ATV AssistantSettings entry initially created.",
        ),
    ] = None
    """
    An enum specifying when was this ATV AssistantSettings entry initially created.
    """

    board_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="boardName"),
        pydantic.Field(alias="boardName", description="The type of board used by manufacturer for this device"),
    ] = None
    """
    The type of board used by manufacturer for this device
    """

    board_revision: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="boardRevision"),
        pydantic.Field(alias="boardRevision", description="The revision of board used"),
    ] = None
    """
    The revision of board used
    """

    cast_assistant_setting_linking_result: typing_extensions.Annotated[
        typing.Optional[AssistantApiCastAssistantSettingLinkingResult],
        FieldMetadata(alias="castAssistantSettingLinkingResult"),
        pydantic.Field(
            alias="castAssistantSettingLinkingResult",
            description="This field records the linking status between Assistant setting entry and Cast setting entry. Currently only ATV surface populates this field for profiling purpose.",
        ),
    ] = None
    """
    This field records the linking status between Assistant setting entry and Cast setting entry. Currently only ATV surface populates this field for profiling purpose.
    """

    device_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModel"),
        pydantic.Field(
            alias="deviceModel", description="A user-readable string describing the device's hardware platform."
        ),
    ] = None
    """
    A user-readable string describing the device's hardware platform.
    """

    embedder_build_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="embedderBuildInfo"),
        pydantic.Field(
            alias="embedderBuildInfo",
            description="Any relevant info concerning the build options of the embedder (that is the software which runs as the 'driver' of an Assistant library, such as libassistant. the embedder is typically built by a third party)",
        ),
    ] = None
    """
    Any relevant info concerning the build options of the embedder (that is the software which runs as the 'driver' of an Assistant library, such as libassistant. the embedder is typically built by a third party)
    """

    initial_app_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="initialAppVersion"),
        pydantic.Field(
            alias="initialAppVersion",
            description="A string recording the app version that is initially used to created this settings entry.",
        ),
    ] = None
    """
    A string recording the app version that is initially used to created this settings entry.
    """

    is_primary_user: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPrimaryUser"),
        pydantic.Field(
            alias="isPrimaryUser",
            description="Boolean field to indicate whether a certain user is the primary user of a device or not. This is useful for distinguishing the user0 from other users given user0 might have certain privileges (Eg: Hubmode on Tangor)",
        ),
    ] = None
    """
    Boolean field to indicate whether a certain user is the primary user of a device or not. This is useful for distinguishing the user0 from other users given user0 might have certain privileges (Eg: Hubmode on Tangor)
    """

    mdns_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mdnsDisplayName"),
        pydantic.Field(
            alias="mdnsDisplayName",
            description="default display name of device over mdns. This is specified at the factory, not specified by the user.",
        ),
    ] = None
    """
    default display name of device over mdns. This is specified at the factory, not specified by the user.
    """

    platform_build: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="platformBuild"),
        pydantic.Field(
            alias="platformBuild", description="A user-readable string describing the device's software platform."
        ),
    ] = None
    """
    A user-readable string describing the device's software platform.
    """

    virtual_release_channel: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="virtualReleaseChannel"),
        pydantic.Field(
            alias="virtualReleaseChannel",
            description='A string describing device\'s release channel. For cast devices, the string will look like "qa-beta-channel", "eng-no-update", etc.',
        ),
    ] = None
    """
    A string describing device's release channel. For cast devices, the string will look like "qa-beta-channel", "eng-no-update", etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
