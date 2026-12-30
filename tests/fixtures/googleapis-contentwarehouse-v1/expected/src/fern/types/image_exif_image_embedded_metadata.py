

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_exif_image_embedded_metadata_focus_mode import ImageExifImageEmbeddedMetadataFocusMode
from .image_exif_image_embedded_metadata_gps_measure_mode import ImageExifImageEmbeddedMetadataGpsMeasureMode
from .image_exif_image_embedded_metadata_gps_status import ImageExifImageEmbeddedMetadataGpsStatus
from .image_exif_image_embedded_metadata_img_direction_ref import ImageExifImageEmbeddedMetadataImgDirectionRef
from .image_exif_image_embedded_metadata_orientation import ImageExifImageEmbeddedMetadataOrientation
from .image_exif_iptc_metadata import ImageExifIptcMetadata


class ImageExifImageEmbeddedMetadata(UniversalBaseModel):
    """
    This class holds the EXIf/IPTC meta data Next Id: 104
    """

    altitude: typing.Optional[float] = None
    aperture: typing.Optional[float] = None
    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text fields EXIF_TAG_ARTIST
    """

    author2: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_XP_AUTHOR
    """

    brightness: typing.Optional[float] = None
    camera_maker: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cameraMaker"),
        pydantic.Field(alias="cameraMaker", description="Device - Camera raw text without normalization"),
    ] = None
    """
    Device - Camera raw text without normalization
    """

    camera_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cameraModel"),
        pydantic.Field(alias="cameraModel", description="raw text without normalization"),
    ] = None
    """
    raw text without normalization
    """

    camera_serial_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cameraSerialNumber"),
        pydantic.Field(
            alias="cameraSerialNumber",
            description="This is the extracted serial number from EXIF (the source depends on camera, most of the cameras store it in makers note tag).",
        ),
    ] = None
    """
    This is the extracted serial number from EXIF (the source depends on camera, most of the cameras store it in makers note tag).
    """

    capture_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="captureTime"),
        pydantic.Field(alias="captureTime", description="Capturing settings in time_t"),
    ] = None
    """
    Capturing settings in time_t
    """

    color_space: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="colorSpace"), pydantic.Field(alias="colorSpace")
    ] = None
    comments: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_USER_COMMENT
    """

    comments2: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_XP_COMMENT
    """

    continous_drive_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="continousDriveMode"), pydantic.Field(alias="continousDriveMode")
    ] = None
    copyright: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_COPYRIGHT
    """

    deprecated_city: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deprecatedCity"),
        pydantic.Field(
            alias="deprecatedCity", description="Location from IPTC @deprecated: Use iptc.location instead."
        ),
    ] = None
    """
    Location from IPTC @deprecated: Use iptc.location instead.
    """

    deprecated_country: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deprecatedCountry"), pydantic.Field(alias="deprecatedCountry")
    ] = None
    deprecated_state: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deprecatedState"), pydantic.Field(alias="deprecatedState")
    ] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_IMAGE_DESCRIPTION
    """

    dest_bearing: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="destBearing"), pydantic.Field(alias="destBearing")
    ] = None
    dest_bearing_ref: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="destBearingRef"),
        pydantic.Field(alias="destBearingRef", description="Bearing and distance to destination point."),
    ] = None
    """
    Bearing and distance to destination point.
    """

    dest_distance: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="destDistance"), pydantic.Field(alias="destDistance")
    ] = None
    dest_latitude: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="destLatitude"),
        pydantic.Field(alias="destLatitude", description="GPS location of destination point."),
    ] = None
    """
    GPS location of destination point.
    """

    dest_longitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="destLongitude"), pydantic.Field(alias="destLongitude")
    ] = None
    digital_zoom_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="digitalZoomRatio"), pydantic.Field(alias="digitalZoomRatio")
    ] = None
    exposure_bias: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="exposureBias"), pydantic.Field(alias="exposureBias")
    ] = None
    exposure_program: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="exposureProgram"),
        pydantic.Field(alias="exposureProgram", description="1-8, see EXIF definition"),
    ] = None
    """
    1-8, see EXIF definition
    """

    exposure_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="exposureTime"), pydantic.Field(alias="exposureTime")
    ] = None
    flash_used: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="flashUsed"), pydantic.Field(alias="flashUsed")
    ] = None
    focal_length: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="focalLength"), pydantic.Field(alias="focalLength")
    ] = None
    focal_length35mm: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="focalLength35mm"),
        pydantic.Field(alias="focalLength35mm", description="convert to match 35mm film camera"),
    ] = None
    """
    convert to match 35mm film camera
    """

    focal_plane_res_unit: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="focalPlaneResUnit"), pydantic.Field(alias="focalPlaneResUnit")
    ] = None
    focal_plane_xres: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="focalPlaneXres"), pydantic.Field(alias="focalPlaneXres")
    ] = None
    focus_mode: typing_extensions.Annotated[
        typing.Optional[ImageExifImageEmbeddedMetadataFocusMode],
        FieldMetadata(alias="focusMode"),
        pydantic.Field(alias="focusMode"),
    ] = None
    gps_dop: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="gpsDop"),
        pydantic.Field(
            alias="gpsDop",
            description="Dilution of precision. HDOP/PDOP depends on measure mode. Find out more at http://en.wikipedia.org/wiki/Dilution_of_precision_(GPS)",
        ),
    ] = None
    """
    Dilution of precision. HDOP/PDOP depends on measure mode. Find out more at http://en.wikipedia.org/wiki/Dilution_of_precision_(GPS)
    """

    gps_measure_mode: typing_extensions.Annotated[
        typing.Optional[ImageExifImageEmbeddedMetadataGpsMeasureMode],
        FieldMetadata(alias="gpsMeasureMode"),
        pydantic.Field(alias="gpsMeasureMode"),
    ] = None
    gps_status: typing_extensions.Annotated[
        typing.Optional[ImageExifImageEmbeddedMetadataGpsStatus],
        FieldMetadata(alias="gpsStatus"),
        pydantic.Field(alias="gpsStatus"),
    ] = None
    h_positioning_error: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hPositioningError"),
        pydantic.Field(alias="hPositioningError", description="in meters"),
    ] = None
    """
    in meters
    """

    image_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="imageHeight"), pydantic.Field(alias="imageHeight")
    ] = None
    image_width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="imageWidth"), pydantic.Field(alias="imageWidth")
    ] = None
    img_direction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="imgDirection"),
        pydantic.Field(alias="imgDirection", description="GPS Heading 0.00 to 359.99 degrees"),
    ] = None
    """
    GPS Heading 0.00 to 359.99 degrees
    """

    img_direction_ref: typing_extensions.Annotated[
        typing.Optional[ImageExifImageEmbeddedMetadataImgDirectionRef],
        FieldMetadata(alias="imgDirectionRef"),
        pydantic.Field(alias="imgDirectionRef"),
    ] = None
    iptc: typing.Optional[ImageExifIptcMetadata] = None
    iso: typing.Optional[int] = None
    keywords: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_XP_KEYWORDS
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    GPS location +/- 90 inclusive
    """

    lens_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lensId"),
        pydantic.Field(
            alias="lensId",
            description='Device - Lens We use this extended id to identify a lens uniquely. Canon: "%d %d %d"=.. Nikon: "%.2X %.2X %.2X %.2X %.2X %.2X %.2X %.2X" Don\'t change the format of the internal lens id because we use them to look up the lens names.',
        ),
    ] = None
    """
    Device - Lens We use this extended id to identify a lens uniquely. Canon: "%d %d %d"=.. Nikon: "%.2X %.2X %.2X %.2X %.2X %.2X %.2X %.2X" Don't change the format of the internal lens id because we use them to look up the lens names.
    """

    lens_maker: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lensMaker"), pydantic.Field(alias="lensMaker")
    ] = None
    light_source: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lightSource"), pydantic.Field(alias="lightSource")
    ] = None
    long_focal: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="longFocal"), pydantic.Field(alias="longFocal")
    ] = None
    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    +/- 180 inclusive
    """

    max_aperture_at_long_focal: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxApertureAtLongFocal"),
        pydantic.Field(alias="maxApertureAtLongFocal"),
    ] = None
    max_aperture_at_short_focal: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxApertureAtShortFocal"),
        pydantic.Field(alias="maxApertureAtShortFocal"),
    ] = None
    metering_mode: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="meteringMode"),
        pydantic.Field(alias="meteringMode", description="1-6, see EXIF definition"),
    ] = None
    """
    1-6, see EXIF definition
    """

    modification_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modificationTime"),
        pydantic.Field(alias="modificationTime", description="in time_t"),
    ] = None
    """
    in time_t
    """

    orientation: typing.Optional[ImageExifImageEmbeddedMetadataOrientation] = None
    short_focal: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="shortFocal"), pydantic.Field(alias="shortFocal")
    ] = None
    software: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_SOFTWARE
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_XP_SUBJECT
    """

    subject_distance: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="subjectDistance"), pydantic.Field(alias="subjectDistance")
    ] = None
    subject_location_x: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="subjectLocationX"), pydantic.Field(alias="subjectLocationX")
    ] = None
    subject_location_y: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="subjectLocationY"), pydantic.Field(alias="subjectLocationY")
    ] = None
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    EXIF_TAG_XP_TITLE
    """

    x_resolution: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="xResolution"),
        pydantic.Field(alias="xResolution", description="pixels per inch"),
    ] = None
    """
    pixels per inch
    """

    y_resolution: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="yResolution"),
        pydantic.Field(alias="yResolution", description="pixels per inch"),
    ] = None
    """
    pixels per inch
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
