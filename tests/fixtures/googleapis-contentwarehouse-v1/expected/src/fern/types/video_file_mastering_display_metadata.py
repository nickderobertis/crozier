

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_file_mastering_display_metadata_cie1931coordinate import VideoFileMasteringDisplayMetadataCie1931Coordinate


class VideoFileMasteringDisplayMetadata(UniversalBaseModel):
    """
    A message holding information about the mastering display color volume. This metadata can be used when tone mapping an HDR signal to a display with a different gamut or brightness characteristics than the mastering display. This message is capable of containing SMPTE 2086 metadata.
    """

    blue: typing.Optional[VideoFileMasteringDisplayMetadataCie1931Coordinate] = pydantic.Field(default=None)
    """
    Coordinates of the blue primary of the mastering display.
    """

    green: typing.Optional[VideoFileMasteringDisplayMetadataCie1931Coordinate] = pydantic.Field(default=None)
    """
    Coordinates of the green primary of the mastering display.
    """

    max_luminance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxLuminance"),
        pydantic.Field(alias="maxLuminance", description="Maximum luminance of the display (in cd/m^2)."),
    ] = None
    """
    Maximum luminance of the display (in cd/m^2).
    """

    min_luminance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minLuminance"),
        pydantic.Field(alias="minLuminance", description="Minimum luminance of the display (in cd/m^2)."),
    ] = None
    """
    Minimum luminance of the display (in cd/m^2).
    """

    red: typing.Optional[VideoFileMasteringDisplayMetadataCie1931Coordinate] = pydantic.Field(default=None)
    """
    Coordinates of the red primary of the mastering display.
    """

    white_point: typing_extensions.Annotated[
        typing.Optional[VideoFileMasteringDisplayMetadataCie1931Coordinate],
        FieldMetadata(alias="whitePoint"),
        pydantic.Field(alias="whitePoint", description="Coordinates of the white point of the mastering display."),
    ] = None
    """
    Coordinates of the white point of the mastering display.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
