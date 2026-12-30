

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1device_model_capabilities_override import (
    GoogleAssistantEmbeddedV1DeviceModelCapabilitiesOverride,
)
from .google_assistant_embedded_v1surface_identity import GoogleAssistantEmbeddedV1SurfaceIdentity


class GoogleAssistantAccessoryV1DeviceConfig(UniversalBaseModel):
    """
    *Required* Fields that identify the device to the Assistant. See also: * [Register a Device - REST API](https: //developers.google.com/assistant/sdk/re // ference/device-registration/register-device-manual) * [Device Model and Instance Schemas](https: //developers.google.com/assistant/sdk/re // ference/device-registration/model-and-instance-schemas) * [Device Proto](https: //developers.google.com/assistant/sdk/re // ference/rpc/google.assistant.devices.v1#device)
    """

    device_model_capabilities_override: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1DeviceModelCapabilitiesOverride],
        FieldMetadata(alias="deviceModelCapabilitiesOverride"),
        pydantic.Field(
            alias="deviceModelCapabilitiesOverride",
            description="Device model capabilities from client to override capabilities in the primary device model.",
        ),
    ] = None
    """
    Device model capabilities from client to override capabilities in the primary device model.
    """

    heterodyne_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="heterodyneToken"),
        pydantic.Field(
            alias="heterodyneToken",
            description="*Optional* An encrypted heterodyne_experiment_token containing the list of experiment_ids (go/ph-server-tokens).",
        ),
    ] = None
    """
    *Optional* An encrypted heterodyne_experiment_token containing the list of experiment_ids (go/ph-server-tokens).
    """

    surface_identity: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1SurfaceIdentity],
        FieldMetadata(alias="surfaceIdentity"),
        pydantic.Field(
            alias="surfaceIdentity", description="*Required* Identifier for the device which sent the request."
        ),
    ] = None
    """
    *Required* Identifier for the device which sent the request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
