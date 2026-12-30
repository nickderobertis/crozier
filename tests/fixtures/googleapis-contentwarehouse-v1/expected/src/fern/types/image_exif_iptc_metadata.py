

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_exif_iptc_metadata_artwork import ImageExifIptcMetadataArtwork
from .image_exif_iptc_metadata_contact_info import ImageExifIptcMetadataContactInfo
from .image_exif_iptc_metadata_digital_source_type import ImageExifIptcMetadataDigitalSourceType
from .image_exif_iptc_metadata_location import ImageExifIptcMetadataLocation
from .image_exif_iptc_metadata_location_info import ImageExifIptcMetadataLocationInfo
from .image_exif_iptc_metadata_model_release_status import ImageExifIptcMetadataModelReleaseStatus
from .image_exif_iptc_metadata_property_release_status import ImageExifIptcMetadataPropertyReleaseStatus


class ImageExifIptcMetadata(UniversalBaseModel):
    """
    This proto holds IPTC metadata. http://www.iptc.org/cms/site/index.html?channel=CH0099 Proto field name is same with IPTC property name except which is clearly stated. Next Id: 64
    """

    acquire_license_page: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="acquireLicensePage"),
        pydantic.Field(alias="acquireLicensePage", description="Page URL about how to acquire this licensable image."),
    ] = None
    """
    Page URL about how to acquire this licensable image.
    """

    artwork: typing.Optional[typing.List[ImageExifIptcMetadataArtwork]] = None
    contactinfo: typing.Optional[ImageExifIptcMetadataContactInfo] = None
    copyright_notice: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="copyrightNotice"), pydantic.Field(alias="copyrightNotice")
    ] = None
    creator: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    IPTC authorship & copyright related fields.
    """

    credit_line: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creditLine"), pydantic.Field(alias="creditLine")
    ] = None
    date_created: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dateCreated"),
        pydantic.Field(alias="dateCreated", description="Time (in seconds)"),
    ] = None
    """
    Time (in seconds)
    """

    date_expired: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dateExpired"), pydantic.Field(alias="dateExpired")
    ] = None
    date_released: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dateReleased"), pydantic.Field(alias="dateReleased")
    ] = None
    description: typing.Optional[str] = None
    digital_source_type: typing_extensions.Annotated[
        typing.Optional[ImageExifIptcMetadataDigitalSourceType],
        FieldMetadata(alias="digitalSourceType"),
        pydantic.Field(alias="digitalSourceType", description="See go/gi-annotations-indexing for more information."),
    ] = None
    """
    See go/gi-annotations-indexing for more information.
    """

    event: typing.Optional[str] = None
    headline: typing.Optional[str] = None
    image_supplier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageSupplier"),
        pydantic.Field(alias="imageSupplier", description="PLUS field, not used."),
    ] = None
    """
    PLUS field, not used.
    """

    instructions: typing.Optional[str] = None
    keywords: typing.Optional[typing.List[str]] = None
    license_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="licenseUrl"),
        pydantic.Field(alias="licenseUrl", description="License URL about how to distribute the image."),
    ] = None
    """
    License URL about how to distribute the image.
    """

    location: typing.Optional[ImageExifIptcMetadataLocation] = None
    location_created: typing_extensions.Annotated[
        typing.Optional[ImageExifIptcMetadataLocationInfo],
        FieldMetadata(alias="locationCreated"),
        pydantic.Field(alias="locationCreated", description="Location of the camera"),
    ] = None
    """
    Location of the camera
    """

    location_shown: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageExifIptcMetadataLocationInfo]],
        FieldMetadata(alias="locationShown"),
        pydantic.Field(alias="locationShown", description="Location shown on the image"),
    ] = None
    """
    Location shown on the image
    """

    model_release_status: typing_extensions.Annotated[
        typing.Optional[ImageExifIptcMetadataModelReleaseStatus],
        FieldMetadata(alias="modelReleaseStatus"),
        pydantic.Field(alias="modelReleaseStatus"),
    ] = None
    property_release_status: typing_extensions.Annotated[
        typing.Optional[ImageExifIptcMetadataPropertyReleaseStatus],
        FieldMetadata(alias="propertyReleaseStatus"),
        pydantic.Field(alias="propertyReleaseStatus"),
    ] = None
    rights_usage_terms: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rightsUsageTerms"), pydantic.Field(alias="rightsUsageTerms")
    ] = None
    source: typing.Optional[str] = None
    supplemental_categories: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supplementalCategories"),
        pydantic.Field(alias="supplementalCategories"),
    ] = None
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    IPTC description related fields.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
