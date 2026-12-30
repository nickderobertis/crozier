

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_search_image_license_info_copyright_notice_source_type import (
    ImageSearchImageLicenseInfoCopyrightNoticeSourceType,
)
from .image_search_image_license_info_creator_source_type import ImageSearchImageLicenseInfoCreatorSourceType
from .image_search_image_license_info_credit_text_source_type import ImageSearchImageLicenseInfoCreditTextSourceType
from .image_search_image_license_info_license_type import ImageSearchImageLicenseInfoLicenseType
from .image_search_image_license_info_source_type import ImageSearchImageLicenseInfoSourceType


class ImageSearchImageLicenseInfo(UniversalBaseModel):
    """
    The image license info for licensable images(go/Licensable-Images-PRD) This proto in design doc: go/licensable-images-edd
    """

    acquire_license_page: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="acquireLicensePage"),
        pydantic.Field(
            alias="acquireLicensePage", description="Records web page url about how to use the licensed image."
        ),
    ] = None
    """
    Records web page url about how to use the licensed image.
    """

    copyright_notice: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="copyrightNotice"),
        pydantic.Field(alias="copyrightNotice", description="Provides copyright info."),
    ] = None
    """
    Provides copyright info.
    """

    copyright_notice_source_type: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageLicenseInfoCopyrightNoticeSourceType],
        FieldMetadata(alias="copyrightNoticeSourceType"),
        pydantic.Field(alias="copyrightNoticeSourceType", description="Source type for copyright_notice field."),
    ] = None
    """
    Source type for copyright_notice field.
    """

    creator: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    creator, authors.
    """

    creator_source_type: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageLicenseInfoCreatorSourceType],
        FieldMetadata(alias="creatorSourceType"),
        pydantic.Field(alias="creatorSourceType", description="Source type for creator field."),
    ] = None
    """
    Source type for creator field.
    """

    credit_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creditText"),
        pydantic.Field(alias="creditText", description="Text for crediting persons or organizations."),
    ] = None
    """
    Text for crediting persons or organizations.
    """

    credit_text_source_type: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageLicenseInfoCreditTextSourceType],
        FieldMetadata(alias="creditTextSourceType"),
        pydantic.Field(alias="creditTextSourceType", description="Source type for credit_text field."),
    ] = None
    """
    Source type for credit_text field.
    """

    is_retired_cc_url: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRetiredCcUrl"),
        pydantic.Field(
            alias="isRetiredCcUrl",
            description="Whether this license url is in retired license list, which is from: https://creativecommons.org/retiredlicenses/",
        ),
    ] = None
    """
    Whether this license url is in retired license list, which is from: https://creativecommons.org/retiredlicenses/
    """

    license_type: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageLicenseInfoLicenseType],
        FieldMetadata(alias="licenseType"),
        pydantic.Field(alias="licenseType"),
    ] = None
    license_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="licenseUrl"),
        pydantic.Field(alias="licenseUrl", description="Records license URL."),
    ] = None
    """
    Records license URL.
    """

    safesearch_flags: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="safesearchFlags"),
        pydantic.Field(
            alias="safesearchFlags",
            description="A bitwise-OR of SafeSearch filtering flags. If present, the flags will be a bitwise-AND between this value and all the classifier_porn::query::Vertical enums. If the value is -1, it indicates there is some error with SafeSearch classifier. The default value 0 means no filtering flags are set.",
        ),
    ] = None
    """
    A bitwise-OR of SafeSearch filtering flags. If present, the flags will be a bitwise-AND between this value and all the classifier_porn::query::Vertical enums. If the value is -1, it indicates there is some error with SafeSearch classifier. The default value 0 means no filtering flags are set.
    """

    source_type: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageLicenseInfoSourceType],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(alias="sourceType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
