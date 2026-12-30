

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_lens_perception_capabilities_lens_capabilities import (
    AssistantApiLensPerceptionCapabilitiesLensCapabilities,
)


class AssistantApiLensPerceptionCapabilities(UniversalBaseModel):
    """
    Capabilities related to Lens Perception, i.e. image understanding. See go/loa-lens-device-capabilities. Next ID: 6
    """

    has_lens_perception: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasLensPerception"),
        pydantic.Field(alias="hasLensPerception", description="Whether the device supports Lens Perception."),
    ] = None
    """
    Whether the device supports Lens Perception.
    """

    is_lens_direct_intent_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLensDirectIntentAvailable"),
        pydantic.Field(
            alias="isLensDirectIntentAvailable",
            description="Indicates whether Lens supports Lens Direct Intent (go/lensdirectintent).",
        ),
    ] = None
    """
    Indicates whether Lens supports Lens Direct Intent (go/lensdirectintent).
    """

    is_lens_live_viewfinder_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLensLiveViewfinderAvailable"),
        pydantic.Field(
            alias="isLensLiveViewfinderAvailable",
            description="Indicates whether Lens supports Live view-finder experience.",
        ),
    ] = None
    """
    Indicates whether Lens supports Live view-finder experience.
    """

    is_lens_post_capture_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLensPostCaptureAvailable"),
        pydantic.Field(
            alias="isLensPostCaptureAvailable",
            description="Indicates whether Lens supports Post-capture experience with an image payload.",
        ),
    ] = None
    """
    Indicates whether Lens supports Post-capture experience with an image payload.
    """

    lens_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiLensPerceptionCapabilitiesLensCapabilities],
        FieldMetadata(alias="lensCapabilities"),
        pydantic.Field(alias="lensCapabilities", description="Contains the capabilities that Lens can support."),
    ] = None
    """
    Contains the capabilities that Lens can support.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
