

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .photos_animation_metadata import PhotosAnimationMetadata
from .photos_dynamic_depth_metadata import PhotosDynamicDepthMetadata
from .photos_four_c_metadata import PhotosFourCMetadata
from .photos_g_depth_metadata import PhotosGDepthMetadata
from .photos_hdr_metadata import PhotosHdrMetadata
from .photos_image_metadata_chromasubsampling import PhotosImageMetadataChromasubsampling
from .photos_image_metadata_exif_time_utc_source import PhotosImageMetadataExifTimeUtcSource
from .photos_panorama_metadata import PhotosPanoramaMetadata


class PhotosImageMetadata(UniversalBaseModel):
    """
    Next tag value: 382.
    """

    deprecated_blendingtype: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDBlendingtype"),
        pydantic.Field(alias="DEPRECATEDBlendingtype"),
    ] = None
    deprecated_gpstimestamp: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="DEPRECATEDGpstimestamp"),
        pydantic.Field(
            alias="DEPRECATEDGpstimestamp",
            description="This field was originally marked incorrectly as optional (rather than repeated). In order to fix it, the first field has been marked as deprecated and replaced with a field with a new name and tag number.",
        ),
    ] = None
    """
    This field was originally marked incorrectly as optional (rather than repeated). In order to fix it, the first field has been marked as deprecated and replaced with a field with a new name and tag number.
    """

    deprecated_iscolor: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DEPRECATEDIscolor"), pydantic.Field(alias="DEPRECATEDIscolor")
    ] = None
    deprecated_largestvalidinteriorrectheight: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDLargestvalidinteriorrectheight"),
        pydantic.Field(alias="DEPRECATEDLargestvalidinteriorrectheight"),
    ] = None
    deprecated_largestvalidinteriorrectleft: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDLargestvalidinteriorrectleft"),
        pydantic.Field(alias="DEPRECATEDLargestvalidinteriorrectleft"),
    ] = None
    deprecated_largestvalidinteriorrecttop: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDLargestvalidinteriorrecttop"),
        pydantic.Field(alias="DEPRECATEDLargestvalidinteriorrecttop"),
    ] = None
    deprecated_largestvalidinteriorrectwidth: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDLargestvalidinteriorrectwidth"),
        pydantic.Field(alias="DEPRECATEDLargestvalidinteriorrectwidth"),
    ] = None
    deprecated_process: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DEPRECATEDProcess"), pydantic.Field(alias="DEPRECATEDProcess")
    ] = None
    actionadvised: typing.Optional[str] = None
    addlmodelinfo: typing.Optional[str] = None
    advisory: typing.Optional[typing.List[str]] = None
    altitude: typing.Optional[float] = None
    animation_metadata: typing_extensions.Annotated[
        typing.Optional[PhotosAnimationMetadata],
        FieldMetadata(alias="animationMetadata"),
        pydantic.Field(alias="animationMetadata"),
    ] = None
    aperturefnumber: typing.Optional[float] = None
    aperturevalue: typing.Optional[float] = None
    artworkorobject: typing.Optional[typing.List[str]] = None
    audioduration: typing.Optional[str] = None
    audiooutcue: typing.Optional[str] = None
    audiosamplingrate: typing.Optional[str] = None
    audiosamplingresolution: typing.Optional[str] = None
    audiotype: typing.Optional[str] = None
    author: typing.Optional[str] = None
    authorposition: typing.Optional[str] = None
    autoenhance: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether auto-enhance has been applied to the image.
    """

    baseurl: typing.Optional[str] = None
    bit_depth: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="bitDepth"),
        pydantic.Field(
            alias="bitDepth",
            description="The number of bits per pixel used to express a color. Most images have 8-bit depth and Photos/thumbnailer currently do not support more than 8 bits (except RAW).",
        ),
    ] = None
    """
    The number of bits per pixel used to express a color. Most images have 8-bit depth and Photos/thumbnailer currently do not support more than 8 bits (except RAW).
    """

    bitspersample: typing.Optional[int] = pydantic.Field(default=None)
    """
    Start of reflected fields. These do not duplicate the above fields.
    """

    brightnessvalue: typing.Optional[float] = None
    burstuuid: typing.Optional[str] = None
    cameraid: typing.Optional[str] = None
    cameramake: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exif camera make
    """

    cameramodel: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exif camera model
    """

    caption: typing.Optional[str] = pydantic.Field(default=None)
    """
    Caption embedded in IPTC
    """

    captionwriter: typing.Optional[str] = None
    capturesoftware: typing.Optional[str] = None
    category: typing.Optional[str] = None
    ccdwidth: typing.Optional[float] = None
    celllength: typing.Optional[int] = None
    cellwidth: typing.Optional[int] = None
    certificate: typing.Optional[str] = None
    chromasubsampling: typing.Optional[PhotosImageMetadataChromasubsampling] = pydantic.Field(default=None)
    """
    A typed representation that translates the values from ycbcrsubsampling.
    """

    ciadrcity: typing.Optional[str] = None
    ciadrctry: typing.Optional[str] = None
    ciadrextadr: typing.Optional[typing.List[str]] = None
    ciadrpcode: typing.Optional[str] = None
    ciadrregion: typing.Optional[str] = None
    ciemailwork: typing.Optional[str] = None
    citelwork: typing.Optional[str] = None
    city: typing.Optional[str] = None
    ciurlwork: typing.Optional[str] = None
    colormap: typing.Optional[int] = None
    colorprofile: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether or not the source image had an embedded color profile.
    """

    colorspace: typing.Optional[int] = None
    compressedbitsperpixel: typing.Optional[float] = None
    compressionlevel: typing.Optional[int] = None
    contact: typing.Optional[str] = None
    contentlocationcode: typing.Optional[typing.List[str]] = None
    contentlocationname: typing.Optional[typing.List[str]] = None
    contrast: typing.Optional[int] = None
    contributor: typing.Optional[typing.List[str]] = None
    copyrightnotice: typing.Optional[str] = None
    country: typing.Optional[str] = None
    countrycode: typing.Optional[str] = None
    coverage: typing.Optional[str] = None
    createdate: typing.Optional[str] = None
    credits: typing.Optional[str] = None
    croppedareaimageheightpixels: typing.Optional[int] = None
    croppedareaimagewidthpixels: typing.Optional[int] = None
    croppedarealeftpixels: typing.Optional[int] = None
    croppedareatoppixels: typing.Optional[int] = None
    customrendered: typing.Optional[int] = None
    cvterm: typing.Optional[typing.List[str]] = None
    date: typing.Optional[str] = None
    datecreated: typing.Optional[str] = None
    datesent: typing.Optional[str] = None
    datetime: typing.Optional[str] = None
    datetimedigitized: typing.Optional[str] = None
    daylightsavings: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    0 = no daylight savings, 1 = daylight savings enabled. Note that this field only represents whether the setting in the camera was turned on or off. It must not be used to modify the timestamp of the photo. That is, the capture time is already completely determined by exif_time, timezoneoffset and timezoneminutes.
    """

    destination: typing.Optional[typing.List[str]] = None
    destination_latitude: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="destinationLatitude"),
        pydantic.Field(alias="destinationLatitude", description="+/- 90 inclusive"),
    ] = None
    """
    +/- 90 inclusive
    """

    destination_longitude: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="destinationLongitude"),
        pydantic.Field(alias="destinationLongitude", description="+/- 180 inclusive"),
    ] = None
    """
    +/- 180 inclusive
    """

    digimageguid: typing.Optional[str] = None
    digitalsourcefiletype: typing.Optional[str] = None
    digitalsourcetype: typing.Optional[str] = None
    digitalzoomratio: typing.Optional[float] = None
    distance: typing.Optional[float] = None
    dynamic_depth_metadata: typing_extensions.Annotated[
        typing.Optional[PhotosDynamicDepthMetadata],
        FieldMetadata(alias="dynamicDepthMetadata"),
        pydantic.Field(
            alias="dynamicDepthMetadata",
            description="DynamicDepth (go/dynamic-depth) metadata is described in the metadata of sub-images in the container. The presence of this field can be used to determine that an image is in the dynamic depth format.",
        ),
    ] = None
    """
    DynamicDepth (go/dynamic-depth) metadata is described in the metadata of sub-images in the container. The presence of this field can be used to determine that an image is in the dynamic depth format.
    """

    editorialupdate: typing.Optional[str] = None
    editstatus: typing.Optional[str] = None
    envelopenumber: typing.Optional[str] = None
    envelopepriority: typing.Optional[str] = None
    event: typing.Optional[str] = None
    exif4c: typing.Optional[PhotosFourCMetadata] = pydantic.Field(default=None)
    """
    4C metadata (caption, copyright, creator, credit) specific to each of the three metadata segments (EXIF, XMP, IPTC). These are used to keep separate the 4C data from each segment so that we can properly preserve the per-segment 4C data on write (when PreserveLevel is set appropriately).
    """

    exif_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="exifTime"),
        pydantic.Field(
            alias="exifTime",
            description="Timestamp embedded in the image. The value comes from the first valid date-time field extracted from the metadata in the order: 1) datecreated (ie. DateTimeOriginal) 2) datetimedigitized (ie. DateTimeDigitized) 3) datetime (ie. DateTime or last modified date) The type of this field is equivalent to a time_t (ie. number of seconds since the epoch - 00:00 hours, Jan 1, 1970) except that it is an int64 rather than an int.",
        ),
    ] = None
    """
    Timestamp embedded in the image. The value comes from the first valid date-time field extracted from the metadata in the order: 1) datecreated (ie. DateTimeOriginal) 2) datetimedigitized (ie. DateTimeDigitized) 3) datetime (ie. DateTime or last modified date) The type of this field is equivalent to a time_t (ie. number of seconds since the epoch - 00:00 hours, Jan 1, 1970) except that it is an int64 rather than an int.
    """

    exif_time_utc: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="exifTimeUtc"),
        pydantic.Field(
            alias="exifTimeUtc",
            description="The exif_time_utc field is a UTC-based alternative to the exif_time field, which is in local time, rather than UTC. If they were not separate, clients would be unable to distinguish if the source were UTC- or local-based.",
        ),
    ] = None
    """
    The exif_time_utc field is a UTC-based alternative to the exif_time field, which is in local time, rather than UTC. If they were not separate, clients would be unable to distinguish if the source were UTC- or local-based.
    """

    exif_time_utc_source: typing_extensions.Annotated[
        typing.Optional[PhotosImageMetadataExifTimeUtcSource],
        FieldMetadata(alias="exifTimeUtcSource"),
        pydantic.Field(
            alias="exifTimeUtcSource",
            description="The exif_time_utc_source indicates the source from which the exif_time_utc field is calculated.",
        ),
    ] = None
    """
    The exif_time_utc_source indicates the source from which the exif_time_utc field is calculated.
    """

    expirationdate: typing.Optional[str] = None
    expirationtime: typing.Optional[str] = None
    exposurebias: typing.Optional[float] = None
    exposureindex: typing.Optional[float] = None
    exposurelockused: typing.Optional[bool] = None
    exposuremode: typing.Optional[int] = None
    exposureprogram: typing.Optional[int] = None
    exposuretime: typing.Optional[float] = None
    extrasamples: typing.Optional[int] = None
    fillorder: typing.Optional[int] = None
    firmware: typing.Optional[str] = None
    firstphotodate: typing.Optional[str] = None
    fixtureidentifier: typing.Optional[str] = None
    flashcompensation: typing.Optional[float] = None
    flashenergy: typing.Optional[float] = None
    flashreturn: typing.Optional[int] = None
    flashused: typing.Optional[int] = None
    focallength: typing.Optional[float] = None
    focallengthin35mmfilm: typing.Optional[int] = None
    focalplaneunits: typing.Optional[float] = None
    focalplanexres: typing.Optional[float] = None
    format: typing.Optional[str] = None
    freebytecounts: typing.Optional[str] = None
    freeoffsets: typing.Optional[int] = None
    fullpanoheightpixels: typing.Optional[int] = None
    fullpanowidthpixels: typing.Optional[int] = None
    function: typing.Optional[bool] = None
    gaincontrol: typing.Optional[int] = None
    gaudiomime: typing.Optional[str] = None
    gcameraburstid: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique String. The property should be present and identical for all images that make up a burst. It should be unique across devices (UUID recommended). Unlike GCreations:CameraBurstId, we should use images with this property to create auto collages and animations.
    """

    gcameraburstprimary: typing.Optional[int] = pydantic.Field(default=None)
    """
    A value of 1 indicates that this was the primary (“best shot”) at capture time. Within Photos we should only treat this image as the best shot if the user hasn’t made an explicit choice. Defining the initial primary allows consistency between OEMs, Photos clients, and the Photos backend. This value is optional, cameras are not required to set it on any photo in a burst. Clients will default to the 0th frame, but may run an algorithm to pick a better default.
    """

    gcameradisableautocreation: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The possible values are: “Animation”, “Collage”, “Pano”, “Movies”. Photos will avoid creating the listed types using the containing image or video. The property is optional. The property can be included multiple times to disable creation of multiple different types.
    """

    gcameramicrovideo: typing.Optional[int] = pydantic.Field(default=None)
    """
    The following XMP metadata are used specifically for MicroVideo. More information about MicroVideo format can be found at go/photos-microvideo-format A value of 1 indicates that this file was a MicroVideo at capture time. Otherwise, this is not a MicroVideo (not set or 0).
    """

    gcameramicrovideooffset: typing.Optional[int] = pydantic.Field(default=None)
    """
    The offset in bytes from the end of the file to the point where the appended mp4 begins (equivalent to the length of the compressed mp4). This field might be provided in the original MicroVideo from client, but it might become invalid when the image component is edited, so it is expected that the thumbnailer will validate it and find the correct value (by scanning through the JPEG) if it is invalid. In other words, only a valid offset should be returned by thumbnailer.
    """

    gcameramicrovideopresentationtimestampus: typing.Optional[int] = pydantic.Field(default=None)
    """
    The presentation timestamp in microseconds of the video frame corresponding to the image still. Value may be -1 to denote unset/unspecified.
    """

    gcameramicrovideoversion: typing.Optional[int] = pydantic.Field(default=None)
    """
    Indicates the file format version of the MicroVideo (initially 1).
    """

    gcameramotionphoto: typing.Optional[int] = pydantic.Field(default=None)
    """
    An indication that this item should be treated as a Motion Photo. 0 -> Not Motion Photo, 1 -> Motion Photo, everything else is undefined per the spec. If it's a motion photo, the previous gcamera fields should be ignored.
    """

    gcameramotionphotopresentationtimestampus: typing.Optional[int] = pydantic.Field(default=None)
    """
    The presentation timestamp in microseconds of the video frame corresponding to the image still. Value may be -1 to denote unset/unspecified.
    """

    gcameramotionphotoversion: typing.Optional[int] = pydantic.Field(default=None)
    """
    Indicates the Motion Photo version of the spec (initially 1).
    """

    gcameraspecialtypeid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Camera creations metadata. The opaque id string created by the OEM. For bursts, this field should not be present. Instead, the two properties below will allow Photos to identify and provide special treatment for bursts.
    """

    gcreationscameraburstid: typing.Optional[str] = None
    gcreationstype: typing.Optional[str] = pydantic.Field(default=None)
    """
    String representation of creation type. Should be one of {"GCameraCollage", "GCameraAnimation", "GCameraGroupSmiles", "GPhotosCollage", "GPhotosAnimation"}.
    """

    gdepth_metadata: typing_extensions.Annotated[
        typing.Optional[PhotosGDepthMetadata],
        FieldMetadata(alias="gdepthMetadata"),
        pydantic.Field(alias="gdepthMetadata"),
    ] = None
    gimagemime: typing.Optional[str] = None
    gpsdatestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    This is in UTC time. Format is YYYY:mm:dd.
    """

    gpsdestbearing: typing.Optional[float] = None
    gpsdestbearingref: typing.Optional[str] = None
    gpsdestdistance: typing.Optional[float] = None
    gpsdestdistanceref: typing.Optional[str] = None
    gpsdestlatitude: typing.Optional[float] = None
    gpsdestlatituderef: typing.Optional[str] = None
    gpsdestlongitude: typing.Optional[float] = None
    gpsdestlongituderef: typing.Optional[str] = None
    gpsdifferential: typing.Optional[int] = None
    gpsdop: typing.Optional[float] = None
    gpsimgdirection: typing.Optional[float] = None
    gpsimgdirectionref: typing.Optional[str] = None
    gpsmapdatum: typing.Optional[str] = None
    gpsmeasuremode: typing.Optional[str] = None
    gpssatellites: typing.Optional[str] = None
    gpsspeed: typing.Optional[float] = None
    gpsspeedref: typing.Optional[str] = None
    gpsstatus: typing.Optional[str] = None
    gpstime: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    This is in UTC Time. Contains three floats: hour, minute and second. Supports subsecond resolution.
    """

    gpstrack: typing.Optional[float] = None
    gpstrackref: typing.Optional[str] = None
    grayresponsecurve: typing.Optional[int] = None
    grayresponseunit: typing.Optional[int] = None
    has_alpha: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAlpha"),
        pydantic.Field(
            alias="hasAlpha",
            description="The image has an alpha channel (potential transparency). If the image is decoded, this will be updated to indicate whether there is any active transparency. Formats supporting alpha: png, webp, gif, heif.",
        ),
    ] = None
    """
    The image has an alpha channel (potential transparency). If the image is decoded, this will be updated to indicate whether there is any active transparency. Formats supporting alpha: png, webp, gif, heif.
    """

    hdr_metadata: typing_extensions.Annotated[
        typing.Optional[PhotosHdrMetadata],
        FieldMetadata(alias="hdrMetadata"),
        pydantic.Field(
            alias="hdrMetadata", description="Indicates that the image has some form of HDR present or available to it."
        ),
    ] = None
    """
    Indicates that the image has some form of HDR present or available to it.
    """

    headline: typing.Optional[str] = None
    height: typing.Optional[int] = None
    hostcomputer: typing.Optional[str] = None
    identifier: typing.Optional[typing.List[str]] = None
    imagenumber: typing.Optional[str] = None
    imageorientation: typing.Optional[str] = None
    imagetype: typing.Optional[str] = None
    initialhorizontalfovdegrees: typing.Optional[float] = None
    initialverticalfovdegrees: typing.Optional[float] = None
    initialviewheadingdegrees: typing.Optional[int] = None
    initialviewpitchdegrees: typing.Optional[int] = None
    initialviewrolldegrees: typing.Optional[int] = None
    instructions: typing.Optional[str] = None
    intellectualgenre: typing.Optional[str] = None
    interoperabilityindex: typing.Optional[str] = None
    iptc4c: typing.Optional[PhotosFourCMetadata] = None
    iptclastedited: typing.Optional[str] = None
    ismpformat: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The image is a Multi-Picture Object.
    """

    isoequivalent: typing.Optional[int] = None
    keyword: typing.Optional[typing.List[str]] = None
    label: typing.Optional[str] = None
    language: typing.Optional[typing.List[str]] = None
    languageidentifier: typing.Optional[str] = None
    lastphotodate: typing.Optional[str] = None
    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    GPS Info: +/- 90 inclusive
    """

    lens: typing.Optional[str] = None
    lensid: typing.Optional[str] = None
    lensinfo: typing.Optional[str] = None
    lightsource: typing.Optional[int] = None
    location: typing.Optional[str] = None
    locationshown: typing.Optional[typing.List[str]] = None
    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    +/- 180 inclusive
    """

    marked: typing.Optional[bool] = None
    maxaperturevalue: typing.Optional[float] = None
    maxavailheight: typing.Optional[int] = None
    maxavailwidth: typing.Optional[int] = None
    maxsamplevalue: typing.Optional[int] = None
    metadatadate: typing.Optional[str] = None
    meteringmode: typing.Optional[int] = None
    microvideooriginaloffset: typing.Optional[int] = pydantic.Field(default=None)
    """
    This is similar to gcameramicrovideooffset, except it stores the unverified value that was provided in the motion photo file. This field is not part of the XMP or spec. It is used to ensure we preserve data from the original file when offset is modified.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="Mime type of image"),
    ] = None
    """
    Mime type of image
    """

    minormodelagedisclosure: typing.Optional[str] = None
    minsamplevalue: typing.Optional[int] = None
    mode: typing.Optional[int] = None
    modelage: typing.Optional[typing.List[int]] = None
    modelreleaseid: typing.Optional[typing.List[str]] = None
    modelreleasestatus: typing.Optional[str] = None
    modifydate: typing.Optional[str] = None
    motionphotovideodataboxheader: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Motion Photo Video Data (MPVD) box header of a HEIF motion photo. It is used for reconstructing the original moton photo bytes. See go/photos-be-heic-motion-photos for more details.
    """

    nickname: typing.Optional[str] = None
    objectattributereference: typing.Optional[typing.List[str]] = None
    objectcycle: typing.Optional[str] = None
    objecttypereference: typing.Optional[str] = None
    offsettime: typing.Optional[str] = None
    offsettimedigitized: typing.Optional[str] = None
    offsettimeoriginal: typing.Optional[str] = None
    organisationinimagecode: typing.Optional[typing.List[str]] = None
    organisationinimagename: typing.Optional[typing.List[str]] = None
    orientation: typing.Optional[int] = pydantic.Field(default=None)
    """
    Exif camera orientation. "1" means "no rotation".
    """

    originatingprogram: typing.Optional[str] = None
    owner: typing.Optional[typing.List[str]] = None
    ownername: typing.Optional[str] = None
    panorama_metadata: typing_extensions.Annotated[
        typing.Optional[PhotosPanoramaMetadata],
        FieldMetadata(alias="panoramaMetadata"),
        pydantic.Field(alias="panoramaMetadata"),
    ] = None
    personinimage: typing.Optional[typing.List[str]] = None
    photometricinterpretation: typing.Optional[int] = None
    planarconfiguration: typing.Optional[int] = None
    poseheadingdegrees: typing.Optional[float] = None
    posepitchdegrees: typing.Optional[float] = None
    poserolldegrees: typing.Optional[float] = None
    primarychromaticities: typing.Optional[float] = None
    productid: typing.Optional[typing.List[str]] = None
    programversion: typing.Optional[str] = None
    projectiontype: typing.Optional[str] = None
    propertyreleaseid: typing.Optional[typing.List[str]] = None
    propertyreleasestatus: typing.Optional[str] = None
    publisher: typing.Optional[typing.List[str]] = None
    rating: typing.Optional[float] = None
    redeyemode: typing.Optional[bool] = None
    referenceblackwhite: typing.Optional[float] = None
    referencedate: typing.Optional[typing.List[str]] = None
    referencenumber: typing.Optional[typing.List[str]] = None
    referenceservice: typing.Optional[typing.List[str]] = None
    relatedimagefileformat: typing.Optional[str] = None
    relatedimageheight: typing.Optional[str] = None
    relatedimagewidth: typing.Optional[str] = None
    relatedsoundfile: typing.Optional[str] = None
    relation: typing.Optional[typing.List[str]] = None
    releasedate: typing.Optional[str] = None
    releasetime: typing.Optional[str] = None
    resolutionunit: typing.Optional[int] = None
    rotate: typing.Optional[int] = pydantic.Field(default=None)
    """
    This field is deprecated. Rotation is now accomplished via ImageInfo.exif_orientation and ImageInfo.edit_list. WARNING: the presence of rotate is used by FIFE to identify older images. Setting this (even to the correct number of degrees) on newer images can cause incorrectly rotated thumbnails. This was the cause of omg/58543 Number of degrees (0, 90, 180, 270)
    """

    rowsperstrip: typing.Optional[str] = None
    samplesperpixel: typing.Optional[int] = None
    saturation: typing.Optional[int] = None
    scene: typing.Optional[typing.List[str]] = None
    scenecapturetype: typing.Optional[int] = None
    sensingmethod: typing.Optional[int] = None
    sensorheight: typing.Optional[float] = None
    sensorwidth: typing.Optional[float] = None
    serialnumber: typing.Optional[str] = None
    serviceidentifier: typing.Optional[str] = None
    sharpness: typing.Optional[int] = None
    shutterspeedvalue: typing.Optional[float] = None
    software: typing.Optional[str] = None
    source: typing.Optional[str] = None
    sourcephotoscount: typing.Optional[int] = None
    spectralsensitivity: typing.Optional[str] = None
    state: typing.Optional[str] = None
    stitchingsoftware: typing.Optional[str] = None
    stripbytecounts: typing.Optional[str] = None
    stripoffsets: typing.Optional[str] = None
    subjectarea: typing.Optional[int] = None
    subjectcode: typing.Optional[typing.List[str]] = None
    subjectdistancerange: typing.Optional[int] = None
    subjectlocation: typing.Optional[int] = None
    subjectreference: typing.Optional[typing.List[str]] = None
    sublocation: typing.Optional[str] = None
    subsectime: typing.Optional[str] = None
    subsectimedigitized: typing.Optional[str] = None
    subsectimeoriginal: typing.Optional[str] = None
    supplementalcategory: typing.Optional[typing.List[str]] = None
    thresholding: typing.Optional[int] = None
    thumbnailer_build_cl: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="thumbnailerBuildCl"),
        pydantic.Field(
            alias="thumbnailerBuildCl", description="The build CL for the version of thumbnailer that built this image."
        ),
    ] = None
    """
    The build CL for the version of thumbnailer that built this image.
    """

    timesent: typing.Optional[str] = None
    timezoneminutes: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Remaining minutes of offset.
    """

    timezoneoffset: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The elements in the timezone and daylight savings field arrays correspond to the following date/time fields: 0) datecreated (ie. DateTimeOriginal) 1) datetime (ie. DateTime or last modified date) 2) datetimedigitized (ie. DateTimeDigitized) If the field does not exist, then there is no valid time zone information for that date/time field. Offset in hours.
    """

    title: typing.Optional[str] = None
    transmissionreference: typing.Optional[str] = None
    type: typing.Optional[typing.List[str]] = None
    uniqueid: typing.Optional[str] = pydantic.Field(default=None)
    """
    For unique hash:
    """

    uno: typing.Optional[str] = None
    urgency: typing.Optional[str] = None
    url: typing.Optional[str] = None
    usageterms: typing.Optional[str] = None
    usepanoramaviewer: typing.Optional[bool] = pydantic.Field(default=None)
    """
    GPano-related fields. A handful of these have been deprecated due to a change in the spec since its initial design.
    """

    version: typing.Optional[str] = None
    webstatement: typing.Optional[str] = None
    whitebalance: typing.Optional[int] = None
    whitepoint: typing.Optional[float] = None
    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    width and height are before any rotation (including EXIF orientation).
    """

    xmp4c: typing.Optional[PhotosFourCMetadata] = None
    xresolution: typing.Optional[float] = None
    ycbcrcoefficients: typing.Optional[float] = None
    ycbcrpositioning: typing.Optional[int] = None
    ycbcrsubsampling: typing.Optional[int] = None
    yresolution: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
