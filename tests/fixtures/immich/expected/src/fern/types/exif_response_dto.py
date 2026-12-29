

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExifResponseDto(UniversalBaseModel):
    """
    EXIF response
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City name
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country name
    """

    date_time_original: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateTimeOriginal"),
        pydantic.Field(alias="dateTimeOriginal", description="Original date/time"),
    ] = None
    """
    Original date/time
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image description
    """

    exif_image_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="exifImageHeight"),
        pydantic.Field(alias="exifImageHeight", description="Image height in pixels"),
    ] = None
    """
    Image height in pixels
    """

    exif_image_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="exifImageWidth"),
        pydantic.Field(alias="exifImageWidth", description="Image width in pixels"),
    ] = None
    """
    Image width in pixels
    """

    exposure_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="exposureTime"),
        pydantic.Field(alias="exposureTime", description="Exposure time"),
    ] = None
    """
    Exposure time
    """

    f_number: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fNumber"),
        pydantic.Field(alias="fNumber", description="F-number (aperture)"),
    ] = None
    """
    F-number (aperture)
    """

    file_size_in_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fileSizeInByte"),
        pydantic.Field(alias="fileSizeInByte", description="File size in bytes"),
    ] = None
    """
    File size in bytes
    """

    focal_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="focalLength"),
        pydantic.Field(alias="focalLength", description="Focal length in mm"),
    ] = None
    """
    Focal length in mm
    """

    iso: typing.Optional[int] = pydantic.Field(default=None)
    """
    ISO sensitivity
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    GPS latitude
    """

    lens_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lensModel"),
        pydantic.Field(alias="lensModel", description="Lens model"),
    ] = None
    """
    Lens model
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    GPS longitude
    """

    make: typing.Optional[str] = pydantic.Field(default=None)
    """
    Camera make
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Camera model
    """

    modify_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="modifyDate"),
        pydantic.Field(alias="modifyDate", description="Modification date/time"),
    ] = None
    """
    Modification date/time
    """

    orientation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Image orientation
    """

    projection_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="projectionType"),
        pydantic.Field(alias="projectionType", description="Projection type"),
    ] = None
    """
    Projection type
    """

    rating: typing.Optional[int] = pydantic.Field(default=None)
    """
    Rating
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    State/province name
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timeZone"), pydantic.Field(alias="timeZone", description="Time zone")
    ] = None
    """
    Time zone
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
