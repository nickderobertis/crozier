

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .assistant_api_core_types_surface_identity_legacy_surface_type import (
    AssistantApiCoreTypesSurfaceIdentityLegacySurfaceType,
)
from .assistant_api_core_types_surface_identity_surface_type import AssistantApiCoreTypesSurfaceIdentitySurfaceType
from .assistant_api_core_types_surface_version import AssistantApiCoreTypesSurfaceVersion


class AssistantApiCoreTypesSurfaceIdentity(UniversalBaseModel):
    """
    The set of information that helps the server identify the surface. This replaces the User-Agent string within the Assistant Server. Note: The SurfaceIdentity proto should only be used to derive the capabilities of a surface. It should not be accessed outside of the CapabilityBuilder or CapabilityChecker. NEXT ID: 6 LINT.IfChange
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="The identifier of the device."),
    ] = None
    """
    The identifier of the device.
    """

    legacy_surface_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesSurfaceIdentityLegacySurfaceType],
        FieldMetadata(alias="legacySurfaceType"),
        pydantic.Field(
            alias="legacySurfaceType",
            description="DEPRECATED: The legacy device's surface type enum. NOTE: Prefer using the ontological `surface_type` field above. If you need to access the legacy surface type, please file a bug and add it in your code to migrate to ontological surface type.",
        ),
    ] = None
    """
    DEPRECATED: The legacy device's surface type enum. NOTE: Prefer using the ontological `surface_type` field above. If you need to access the legacy surface type, please file a bug and add it in your code to migrate to ontological surface type.
    """

    surface_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesSurfaceIdentitySurfaceType],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(
            alias="surfaceType",
            description="The device's surface type. The types are defined at google3/assistant/api/core_types/surfaces.gcl. For more details, refer to go/ontologicalize-surface-type.",
        ),
    ] = None
    """
    The device's surface type. The types are defined at google3/assistant/api/core_types/surfaces.gcl. For more details, refer to go/ontologicalize-surface-type.
    """

    surface_type_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="surfaceTypeString"),
        pydantic.Field(
            alias="surfaceTypeString",
            description="DEPRECATED. The legacy device's surface type string. NOTE: Prefer using the ontological `surface_type` field. The device's surface type. This is the string version of the assistant.api.core_types.SurfaceType enum. The server should not use this field, rather it should use the SurfaceType value derived from this string.",
        ),
    ] = None
    """
    DEPRECATED. The legacy device's surface type string. NOTE: Prefer using the ontological `surface_type` field. The device's surface type. This is the string version of the assistant.api.core_types.SurfaceType enum. The server should not use this field, rather it should use the SurfaceType value derived from this string.
    """

    surface_version: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesSurfaceVersion],
        FieldMetadata(alias="surfaceVersion"),
        pydantic.Field(
            alias="surfaceVersion",
            description="The version of the surface/client. This is different from the Conversation protocol version.",
        ),
    ] = None
    """
    The version of the surface/client. This is different from the Conversation protocol version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
