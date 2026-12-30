

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsSettingsDeviceIdLog(UniversalBaseModel):
    """
    The logging-version of DeviceId proto, which identifies a device. This mirrors cs/google3/assistant/api/core_types/device_type.proto?q=symbol:DeviceId Next ID: 6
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

    canonical_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalDeviceId"),
        pydantic.Field(
            alias="canonicalDeviceId",
            description="A unique device ID for Assistant devices as proposed by go/ocelot-team.",
        ),
    ] = None
    """
    A unique device ID for Assistant devices as proposed by go/ocelot-team.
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

    home_graph_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeGraphDeviceId"),
        pydantic.Field(
            alias="homeGraphDeviceId",
            description="The unique device ID for HomeGraph devices. This is the HomeGraph ID, created when the device is registered into HomeGraph. It is immutable for the same device unless it is completely deleted and recreated. See go/home-graph for details. }",
        ),
    ] = None
    """
    The unique device ID for HomeGraph devices. This is the HomeGraph ID, created when the device is registered into HomeGraph. It is immutable for the same device unless it is completely deleted and recreated. See go/home-graph for details. }
    """

    libassistant_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="libassistantDeviceId"),
        pydantic.Field(alias="libassistantDeviceId", description="The unique ID for libassistant based devices."),
    ] = None
    """
    The unique ID for libassistant based devices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
