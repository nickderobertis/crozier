

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_accessory_v1screen_out_config_dimensions_screen_shape import (
    GoogleAssistantAccessoryV1ScreenOutConfigDimensionsScreenShape,
)


class GoogleAssistantAccessoryV1ScreenOutConfigDimensions(UniversalBaseModel):
    """
    This contains physical and logical characteristics about the device (e.g. screen size and DPI, etc).
    """

    screen_dpi: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="screenDpi"),
        pydantic.Field(alias="screenDpi", description="Dots (pixels) per inch of the screen."),
    ] = None
    """
    Dots (pixels) per inch of the screen.
    """

    screen_height_px: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="screenHeightPx"),
        pydantic.Field(
            alias="screenHeightPx",
            description="Height of the device's screen in pixels. If 0 or not specified, it's assumed to be the same as screen_width_px. For a square or round screen, it's recommended to leave this field empty as a bandwidth optimization.",
        ),
    ] = None
    """
    Height of the device's screen in pixels. If 0 or not specified, it's assumed to be the same as screen_width_px. For a square or round screen, it's recommended to leave this field empty as a bandwidth optimization.
    """

    screen_shape: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1ScreenOutConfigDimensionsScreenShape],
        FieldMetadata(alias="screenShape"),
        pydantic.Field(alias="screenShape", description="The shape of the device's screen"),
    ] = None
    """
    The shape of the device's screen
    """

    screen_width_px: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="screenWidthPx"),
        pydantic.Field(alias="screenWidthPx", description="Width of the device's screen in pixels."),
    ] = None
    """
    Width of the device's screen in pixels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
