

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_governed_device_config import AssistantApiCoreTypesGovernedDeviceConfig


class AssistantApiCoreTypesGovernedDeviceId(UniversalBaseModel):
    """
    LINT.IfChange Specifies identifier of a device AKA surface. Note there may be multiple device ids for the same physical device E.g. Allo app and Assistant app on Nexus. Note: DeviceId usage is complicated. Please do not depend on it for surface specific logic. Please use google3/assistant/api/capabilities.proto instead. IMPORTANT: When checking for equality between two `DeviceId`s, you should always use an `isSameDevice{As}` function to check for equality, as deep equality between `DeviceId`'s is not guaranteed. * C++: http://google3/assistant/assistant_server/util/device_id_util.cc;l=23;rcl=421295740 * Dart: http://google3/assistant/context/util/lib/device_id.dart;l=26;rcl=442126145 * Java: http://google3/java/com/google/assistant/assistantserver/utils/DeviceIdHelper.java;l=9;rcl=390378522 See http://go/deviceid-equality for more details. IMPORTANT: The definition of DeviceId proto is being moved to //assistant/api/core_types/device_type.proto. All existing references will be updated to point to the new location. If you are adding a reference, use the new one instead. Next ID: 14
    """

    agsa_client_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agsaClientInstanceId"),
        pydantic.Field(
            alias="agsaClientInstanceId",
            description="The client_instance_id on devices with GSA. See 'client_instance_field' in go/androidids.",
        ),
    ] = None
    """
    The client_instance_id on devices with GSA. See 'client_instance_field' in go/androidids.
    """

    allo_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="alloDeviceId"),
        pydantic.Field(
            alias="alloDeviceId",
            description="Allo Id. Corresponds to the GBotRequest.Sender.sender. NOTE(dychen): This may change to standard android/ios physical device ids in order to enable shared data (e.g. installed app on physical device shared between Allo and Opa apps on Nexus).",
        ),
    ] = None
    """
    Allo Id. Corresponds to the GBotRequest.Sender.sender. NOTE(dychen): This may change to standard android/ios physical device ids in order to enable shared data (e.g. installed app on physical device shared between Allo and Opa apps on Nexus).
    """

    canonical_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalDeviceId"),
        pydantic.Field(
            alias="canonicalDeviceId",
            description="A unique device ID for Assistant devices as proposed by go/ocelot-team to solve the device id fragmentation problem. The value of this id is the HomeGraph id of the device. See go/ocelot-track-0-registry-design. New surfaces should use the canonical_device_id instead of using other ids, and the registration should utilize the DeviceDataLayer (go/ddl-v0). Please contact the assistant-state-management@ team for guidance. Note: We didn't reuse |home_graph_device_id| because in Assistant code base |home_graph_device_id| is common to associate it with 3P devices. See go/project-yellowstone for more context.",
        ),
    ] = None
    """
    A unique device ID for Assistant devices as proposed by go/ocelot-team to solve the device id fragmentation problem. The value of this id is the HomeGraph id of the device. See go/ocelot-track-0-registry-design. New surfaces should use the canonical_device_id instead of using other ids, and the registration should utilize the DeviceDataLayer (go/ddl-v0). Please contact the assistant-state-management@ team for guidance. Note: We didn't reuse |home_graph_device_id| because in Assistant code base |home_graph_device_id| is common to associate it with 3P devices. See go/project-yellowstone for more context.
    """

    cast_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="castDeviceId"),
        pydantic.Field(
            alias="castDeviceId",
            description="If set, indicates that the device is a cast device, and contains the UUID of the cast device. Corresponds to the device_id field of the CastDevice proto.",
        ),
    ] = None
    """
    If set, indicates that the device is a cast device, and contains the UUID of the cast device. Corresponds to the device_id field of the CastDevice proto.
    """

    client_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientInstanceId"),
        pydantic.Field(
            alias="clientInstanceId",
            description="DUSI (go/dusi) is used as the identifier here. This identifier is unique to the user and device. This will help identify which device or application the user's request originated from. This is not to be confused with the client_instance_id that android devices provide. This is currently used by surfaces that use the assistant-legacy-nexus and assistant-legacy-clockwork pipelines. DUSI is created and set in S3. This field is only filled for GAIA requests.",
        ),
    ] = None
    """
    DUSI (go/dusi) is used as the identifier here. This identifier is unique to the user and device. This will help identify which device or application the user's request originated from. This is not to be confused with the client_instance_id that android devices provide. This is currently used by surfaces that use the assistant-legacy-nexus and assistant-legacy-clockwork pipelines. DUSI is created and set in S3. This field is only filled for GAIA requests.
    """

    connected_dock_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="connectedDockId"),
        pydantic.Field(
            alias="connectedDockId",
            description="A device ID produced by a connected dock, which is registered in HomeGraph.",
        ),
    ] = None
    """
    A device ID produced by a connected dock, which is registered in HomeGraph.
    """

    device_config: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedDeviceConfig],
        FieldMetadata(alias="deviceConfig"),
        pydantic.Field(
            alias="deviceConfig",
            description="The unique DeviceConfig to the specific third party device. It is also used by Android Auto Embedded first party device. See go/opa-ids.",
        ),
    ] = None
    """
    The unique DeviceConfig to the specific third party device. It is also used by Android Auto Embedded first party device. See go/opa-ids.
    """

    device_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceType"),
        pydantic.Field(
            alias="deviceType",
            description="DEPRECATED. assistant.api.core_types.governed.SurfaceIdentity.surface_type field should be used instead. The device's surface type. This is the string version of surface_type. The server should use the SurfaceType value derived from this string. If the device_type isn't supported within the SurfaceType enum, it will be set as UNKNOWN. Developers should use the enum in ServerParams instead of this string. WARNING: Clients are not actually setting this field. This field will be removed once references to it within the code base have been removed.",
        ),
    ] = None
    """
    DEPRECATED. assistant.api.core_types.governed.SurfaceIdentity.surface_type field should be used instead. The device's surface type. This is the string version of surface_type. The server should use the SurfaceType value derived from this string. If the device_type isn't supported within the SurfaceType enum, it will be set as UNKNOWN. Developers should use the enum in ServerParams instead of this string. WARNING: Clients are not actually setting this field. This field will be removed once references to it within the code base have been removed.
    """

    home_graph_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeGraphDeviceId"),
        pydantic.Field(
            alias="homeGraphDeviceId",
            description="The unique device ID for HomeGraph devices. This is the HomeGraph ID, created when the device is registered into HomeGraph. It is immutable for the same device unless it is completely deleted and recreated. See go/home-graph for details.",
        ),
    ] = None
    """
    The unique device ID for HomeGraph devices. This is the HomeGraph ID, created when the device is registered into HomeGraph. It is immutable for the same device unless it is completely deleted and recreated. See go/home-graph for details.
    """

    libassistant_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="libassistantDeviceId"),
        pydantic.Field(
            alias="libassistantDeviceId",
            description="The unique ID for libassistant based devices. See go/libassistant-id for details.",
        ),
    ] = None
    """
    The unique ID for libassistant based devices. See go/libassistant-id for details.
    """

    multi_hotword_arbitration_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="multiHotwordArbitrationDeviceId"),
        pydantic.Field(
            alias="multiHotwordArbitrationDeviceId",
            description="If set, indicates that the device is participating the multi-hotword arbitration and the id is an UUID to distinguish it from other devices. It should also be consistent between requests from a single device within a session (or short duration).",
        ),
    ] = None
    """
    If set, indicates that the device is participating the multi-hotword arbitration and the id is an UUID to distinguish it from other devices. It should also be consistent between requests from a single device within a session (or short duration).
    """

    opa_ios_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="opaIosDeviceId"),
        pydantic.Field(
            alias="opaIosDeviceId",
            description="The unique device ID for the Assistant App on iOS. See go/opa-ios-design for details.",
        ),
    ] = None
    """
    The unique device ID for the Assistant App on iOS. See go/opa-ios-design for details.
    """

    quartz_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="quartzDeviceId"),
        pydantic.Field(
            alias="quartzDeviceId",
            description="The unique ID of a Quartz device. See go/quartz-design-doc for more details. Quartz ID is a hash of (android_id + gaia).",
        ),
    ] = None
    """
    The unique ID of a Quartz device. See go/quartz-design-doc for more details. Quartz ID is a hash of (android_id + gaia).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
