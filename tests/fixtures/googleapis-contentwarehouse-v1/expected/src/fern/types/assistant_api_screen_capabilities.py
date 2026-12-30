

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_screen_capabilities_input_type_item import AssistantApiScreenCapabilitiesInputTypeItem
from .assistant_api_screen_capabilities_mask import AssistantApiScreenCapabilitiesMask
from .assistant_api_screen_capabilities_proto_layout_version import AssistantApiScreenCapabilitiesProtoLayoutVersion
from .assistant_api_screen_capabilities_resolution import AssistantApiScreenCapabilitiesResolution
from .assistant_api_screen_capabilities_screen_state_detection import AssistantApiScreenCapabilitiesScreenStateDetection
from .assistant_api_screen_capabilities_supported_rendering_format import (
    AssistantApiScreenCapabilitiesSupportedRenderingFormat,
)
from .assistant_api_screen_capabilities_supported_screen_states_item import (
    AssistantApiScreenCapabilitiesSupportedScreenStatesItem,
)


class AssistantApiScreenCapabilities(UniversalBaseModel):
    """
    These capabilities represent the tactile features associated with the device. This includes, for example, whether the device has a screen, how big the screen is, and privacy of the screen. Next ID: 11
    """

    font_scale_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fontScaleFactor"),
        pydantic.Field(
            alias="fontScaleFactor",
            description="The scale factor used to convert Scalable Pixel (SP) units to Density-independent Pixel (DP) units (DP = SP * scale factor). Fonts are measured in units of SP, and on some platforms such as Android the SP to DP scale factor can be affected by the font size a user selects in accessibility settings.",
        ),
    ] = None
    """
    The scale factor used to convert Scalable Pixel (SP) units to Density-independent Pixel (DP) units (DP = SP * scale factor). Fonts are measured in units of SP, and on some platforms such as Android the SP to DP scale factor can be affected by the font size a user selects in accessibility settings.
    """

    input_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiScreenCapabilitiesInputTypeItem]],
        FieldMetadata(alias="inputType"),
        pydantic.Field(
            alias="inputType",
            description="The types of input that this screen supports. Note that this can be empty in which case the screen's input type is unknown.",
        ),
    ] = None
    """
    The types of input that this screen supports. Note that this can be empty in which case the screen's input type is unknown.
    """

    mask: typing.Optional[AssistantApiScreenCapabilitiesMask] = pydantic.Field(default=None)
    """
    Mask defined for this device, if any.
    """

    proto_layout_targeted_schema: typing_extensions.Annotated[
        typing.Optional[AssistantApiScreenCapabilitiesProtoLayoutVersion],
        FieldMetadata(alias="protoLayoutTargetedSchema"),
        pydantic.Field(
            alias="protoLayoutTargetedSchema", description="The targeted schema version for ProtoLayout requests."
        ),
    ] = None
    """
    The targeted schema version for ProtoLayout requests.
    """

    resolution: typing.Optional[AssistantApiScreenCapabilitiesResolution] = pydantic.Field(default=None)
    """
    If this field is absent, the resolution of the screen is unknown.
    """

    screen_off: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="screenOff"),
        pydantic.Field(alias="screenOff", description="If screen is turned off."),
    ] = None
    """
    If screen is turned off.
    """

    screen_state_detection: typing_extensions.Annotated[
        typing.Optional[AssistantApiScreenCapabilitiesScreenStateDetection],
        FieldMetadata(alias="screenStateDetection"),
        pydantic.Field(
            alias="screenStateDetection", description="The ability of the client to correctly report screen state."
        ),
    ] = None
    """
    The ability of the client to correctly report screen state.
    """

    supported_rendering_format: typing_extensions.Annotated[
        typing.Optional[AssistantApiScreenCapabilitiesSupportedRenderingFormat],
        FieldMetadata(alias="supportedRenderingFormat"),
        pydantic.Field(
            alias="supportedRenderingFormat",
            description="The primary supported rendering format for display on the device's screen. This may be used to determine what format of card to be returned when rendering cards.",
        ),
    ] = None
    """
    The primary supported rendering format for display on the device's screen. This may be used to determine what format of card to be returned when rendering cards.
    """

    supported_screen_states: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiScreenCapabilitiesSupportedScreenStatesItem]],
        FieldMetadata(alias="supportedScreenStates"),
        pydantic.Field(
            alias="supportedScreenStates",
            description="The screen states that the client supports. The current screen state is specified in DeviceProperties.screen.",
        ),
    ] = None
    """
    The screen states that the client supports. The current screen state is specified in DeviceProperties.screen.
    """

    vision_help_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="visionHelpEnabled"),
        pydantic.Field(
            alias="visionHelpEnabled",
            description="Whether the device enabled vision help features in accessibility settings. The settings is config in Assistant App and on-device settings, and stored in footprints. When enabled, font, color and TTS will be adjusted.",
        ),
    ] = None
    """
    Whether the device enabled vision help features in accessibility settings. The settings is config in Assistant App and on-device settings, and stored in footprints. When enabled, font, color and TTS will be adjusted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
