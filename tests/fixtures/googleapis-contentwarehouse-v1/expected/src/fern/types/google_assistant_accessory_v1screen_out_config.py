

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_accessory_v1screen_out_config_dimensions import (
    GoogleAssistantAccessoryV1ScreenOutConfigDimensions,
)


class GoogleAssistantAccessoryV1ScreenOutConfig(UniversalBaseModel):
    """
    Specifies the desired format for the server to use when it returns `screen_out` response.
    """

    dimensions: typing.Optional[GoogleAssistantAccessoryV1ScreenOutConfigDimensions] = pydantic.Field(default=None)
    """
    Device dimensions.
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
