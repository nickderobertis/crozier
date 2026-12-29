

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .schemas_image_info_color_mode import SchemasImageInfoColorMode
from .schemas_image_info_geo_location import SchemasImageInfoGeoLocation


class SchemasImageInfo(UniversalBaseModel):
    """
    Image metadata.
    """

    color_mode: SchemasImageInfoColorMode = pydantic.Field()
    """
    Image color mode.
    """

    orientation: typing.Optional[int] = pydantic.Field(default=None)
    """
    Image orientation from EXIF.
    """

    format: str = pydantic.Field()
    """
    Image format.
    """

    sequence: bool = pydantic.Field()
    """
    Set to true if a file contains a sequence of images (GIF for example).
    """

    height: int = pydantic.Field()
    """
    Image height in pixels.
    """

    width: int = pydantic.Field()
    """
    Image width in pixels.
    """

    geo_location: typing.Optional[SchemasImageInfoGeoLocation] = pydantic.Field(default=None)
    """
    Geo-location of image from EXIF.
    """

    datetime_original: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Image date and time from EXIF. Please be aware that this data is not always formatted and displayed exactly as it appears in the EXIF.
    """

    dpi: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Image DPI for two dimensions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
