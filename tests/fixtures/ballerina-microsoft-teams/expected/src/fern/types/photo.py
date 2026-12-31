

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photo_exposure_denominator import PhotoExposureDenominator
from .photo_exposure_numerator import PhotoExposureNumerator
from .photo_f_number import PhotoFNumber
from .photo_focal_length import PhotoFocalLength


class Photo(UniversalBaseModel):
    exposure_numerator: typing_extensions.Annotated[
        typing.Optional[PhotoExposureNumerator],
        FieldMetadata(alias="exposureNumerator"),
        pydantic.Field(
            alias="exposureNumerator",
            description="The numerator for the exposure time fraction from the camera. Read-only",
        ),
    ] = None
    """
    The numerator for the exposure time fraction from the camera. Read-only
    """

    orientation: typing.Optional[float] = pydantic.Field(default=None)
    """
    The orientation value from the camera. Writable on OneDrive Personal
    """

    exposure_denominator: typing_extensions.Annotated[
        typing.Optional[PhotoExposureDenominator],
        FieldMetadata(alias="exposureDenominator"),
        pydantic.Field(
            alias="exposureDenominator",
            description="The denominator for the exposure time fraction from the camera. Read-only",
        ),
    ] = None
    """
    The denominator for the exposure time fraction from the camera. Read-only
    """

    iso: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ISO value from the camera. Read-only
    """

    f_number: typing_extensions.Annotated[
        typing.Optional[PhotoFNumber],
        FieldMetadata(alias="fNumber"),
        pydantic.Field(alias="fNumber", description="The F-stop value from the camera. Read-only"),
    ] = None
    """
    The F-stop value from the camera. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    camera_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cameraModel"),
        pydantic.Field(alias="cameraModel", description="Camera model. Read-only"),
    ] = None
    """
    Camera model. Read-only
    """

    camera_make: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cameraMake"),
        pydantic.Field(alias="cameraMake", description="Camera manufacturer. Read-only"),
    ] = None
    """
    Camera manufacturer. Read-only
    """

    taken_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="takenDateTime"),
        pydantic.Field(
            alias="takenDateTime", description="Represents the date and time the photo was taken. Read-only"
        ),
    ] = None
    """
    Represents the date and time the photo was taken. Read-only
    """

    focal_length: typing_extensions.Annotated[
        typing.Optional[PhotoFocalLength],
        FieldMetadata(alias="focalLength"),
        pydantic.Field(alias="focalLength", description="The focal length from the camera. Read-only"),
    ] = None
    """
    The focal length from the camera. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
