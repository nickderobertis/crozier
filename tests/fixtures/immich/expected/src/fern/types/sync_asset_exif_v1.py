

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncAssetExifV1(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId", description="Asset ID")
    ]
    """
    Asset ID
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country
    """

    date_time_original: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateTimeOriginal"),
        pydantic.Field(alias="dateTimeOriginal", description="Date time original"),
    ] = None
    """
    Date time original
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description
    """

    exif_image_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="exifImageHeight"),
        pydantic.Field(alias="exifImageHeight", description="Exif image height"),
    ] = None
    """
    Exif image height
    """

    exif_image_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="exifImageWidth"),
        pydantic.Field(alias="exifImageWidth", description="Exif image width"),
    ] = None
    """
    Exif image width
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
        typing.Optional[float], FieldMetadata(alias="fNumber"), pydantic.Field(alias="fNumber", description="F number")
    ] = None
    """
    F number
    """

    file_size_in_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fileSizeInByte"),
        pydantic.Field(alias="fileSizeInByte", description="File size in byte"),
    ] = None
    """
    File size in byte
    """

    focal_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="focalLength"),
        pydantic.Field(alias="focalLength", description="Focal length"),
    ] = None
    """
    Focal length
    """

    fps: typing.Optional[float] = pydantic.Field(default=None)
    """
    FPS
    """

    iso: typing.Optional[int] = pydantic.Field(default=None)
    """
    ISO
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latitude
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
    Longitude
    """

    make: typing.Optional[str] = pydantic.Field(default=None)
    """
    Make
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Model
    """

    modify_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="modifyDate"),
        pydantic.Field(alias="modifyDate", description="Modify date"),
    ] = None
    """
    Modify date
    """

    orientation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Orientation
    """

    profile_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profileDescription"),
        pydantic.Field(alias="profileDescription", description="Profile description"),
    ] = None
    """
    Profile description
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
    State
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
