

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_locale_viewability_dates import OceanLocaleViewabilityDates
from .ocean_locale_viewability_source_details import OceanLocaleViewabilitySourceDetails
from .ocean_locale_viewability_view_reason import OceanLocaleViewabilityViewReason
from .ocean_locale_viewability_view_type import OceanLocaleViewabilityViewType
from .ocean_volume_access_rights import OceanVolumeAccessRights
from .ocean_volume_computed_access_rights import OceanVolumeComputedAccessRights
from .ocean_volume_display_details import OceanVolumeDisplayDetails


class OceanLocaleViewability(UniversalBaseModel):
    """
    How a volume may be viewed in a particular locale. Next available ID: 25 (ikkwong)
    """

    access_rights: typing_extensions.Annotated[
        typing.Optional[OceanVolumeAccessRights],
        FieldMetadata(alias="accessRights"),
        pydantic.Field(
            alias="accessRights",
            description='These capture "commercial" contract related access rights provided by partners for a volume.',
        ),
    ] = None
    """
    These capture "commercial" contract related access rights provided by partners for a volume.
    """

    allow_adding_frontmatter_to_preview: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAddingFrontmatterToPreview"),
        pydantic.Field(
            alias="allowAddingFrontmatterToPreview",
            description="Are we allowed to add all the front matter to the preview in addition to the preview amount that is from percent_book_shown? This means the front matter becomes freely previewable and does not count towards the previewable amount based on the percentage.",
        ),
    ] = None
    """
    Are we allowed to add all the front matter to the preview in addition to the preview amount that is from percent_book_shown? This means the front matter becomes freely previewable and does not count towards the previewable amount based on the percentage.
    """

    allow_continuous_browse: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowContinuousBrowse"),
        pydantic.Field(
            alias="allowContinuousBrowse",
            description="By default, we allow continuous browse. PFE provides a means for partners to opt out entirely or just specific books.",
        ),
    ] = None
    """
    By default, we allow continuous browse. PFE provides a means for partners to opt out entirely or just specific books.
    """

    allow_retail_syndication: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowRetailSyndication"),
        pydantic.Field(
            alias="allowRetailSyndication",
            description="whether OFE should display this volume in syndicated search results",
        ),
    ] = None
    """
    whether OFE should display this volume in syndicated search results
    """

    bibkey: typing.Optional[str] = pydantic.Field(default=None)
    """
    The bibkey upon which this viewability information is based.
    """

    can_display_ads: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canDisplayAds"),
        pydantic.Field(alias="canDisplayAds", description="Whether we can show ads with this book in this locale."),
    ] = None
    """
    Whether we can show ads with this book in this locale.
    """

    can_download_epub: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canDownloadEpub"),
        pydantic.Field(
            alias="canDownloadEpub",
            description="In future, we will generate epub iff can_download_epub = true irrespective of viewability or download pdf state.",
        ),
    ] = None
    """
    In future, we will generate epub iff can_download_epub = true irrespective of viewability or download pdf state.
    """

    can_download_pdf: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canDownloadPdf"),
        pydantic.Field(
            alias="canDownloadPdf",
            description="In future, we will generate PDF iff can_download_pdf = true irrespective of viewability.",
        ),
    ] = None
    """
    In future, we will generate PDF iff can_download_pdf = true irrespective of viewability.
    """

    can_show_library_links: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canShowLibraryLinks"),
        pydantic.Field(
            alias="canShowLibraryLinks", description="Whether to show library links for the books in this imprint."
        ),
    ] = None
    """
    Whether to show library links for the books in this imprint.
    """

    can_show_photos: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canShowPhotos"),
        pydantic.Field(alias="canShowPhotos", description="Whether we can show photos for this book in this locale."),
    ] = None
    """
    Whether we can show photos for this book in this locale.
    """

    can_use_metadata_cover: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canUseMetadataCover"),
        pydantic.Field(
            alias="canUseMetadataCover",
            description="It should be OK to use metadata covers normally, but we allow publishers to explicitly disallow them.",
        ),
    ] = None
    """
    It should be OK to use metadata covers normally, but we allow publishers to explicitly disallow them.
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientId"),
        pydantic.Field(
            alias="clientId",
            description="The client who provided the rights for this bibkey, and who should receive revenue derived from this book in this locale. This will only be present when we receive explicit rights from a publisher.",
        ),
    ] = None
    """
    The client who provided the rights for this bibkey, and who should receive revenue derived from this book in this locale. This will only be present when we receive explicit rights from a publisher.
    """

    computed_access_rights: typing_extensions.Annotated[
        typing.Optional[OceanVolumeComputedAccessRights],
        FieldMetadata(alias="computedAccessRights"),
        pydantic.Field(
            alias="computedAccessRights",
            description='Volume related access rights that are computed by Goovols Syncher from partner and book metadata. This complements VolumeAccessRights. This message is used to capture "commerical" contracts that are computed from other sources. Any future computed rights that are not related to volume access should go into a new message.',
        ),
    ] = None
    """
    Volume related access rights that are computed by Goovols Syncher from partner and book metadata. This complements VolumeAccessRights. This message is used to capture "commerical" contracts that are computed from other sources. Any future computed rights that are not related to volume access should go into a new message.
    """

    dates: typing.Optional[OceanLocaleViewabilityDates] = None
    display_details: typing_extensions.Annotated[
        typing.Optional[OceanVolumeDisplayDetails],
        FieldMetadata(alias="displayDetails"),
        pydantic.Field(
            alias="displayDetails", description="Volume display specific attributes are kept in display_details"
        ),
    ] = None
    """
    Volume display specific attributes are kept in display_details
    """

    metadata_view_may_include_info_from_scans: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="metadataViewMayIncludeInfoFromScans"),
        pydantic.Field(
            alias="metadataViewMayIncludeInfoFromScans",
            description="This only applies when view_type == VIEW_METADATA and controls whether we're allowed to include scanned info (keywords, toc, etc). in the metadata-view. For books in metadata view because they have been opted out, this would be false.",
        ),
    ] = None
    """
    This only applies when view_type == VIEW_METADATA and controls whether we're allowed to include scanned info (keywords, toc, etc). in the metadata-view. For books in metadata view because they have been opted out, this would be false.
    """

    metadata_view_sample_allowed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="metadataViewSampleAllowed"),
        pydantic.Field(
            alias="metadataViewSampleAllowed",
            description="This only applies when view_type == VIEW_METADATA and controls whether we're allowed to include a text sample even for a metadata view book.",
        ),
    ] = None
    """
    This only applies when view_type == VIEW_METADATA and controls whether we're allowed to include a text sample even for a metadata view book.
    """

    percent_book_shown: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="percentBookShown"),
        pydantic.Field(
            alias="percentBookShown",
            description="How much of the book can be viewed in this locale. Will be 100 for VIEW_FULL; 0 for VIEW_SNIPPET_, VIEW_NONE and VIEW_METADATA; and some value between 0 and 100 (exclusive) for VIEW_PARTIAL.",
        ),
    ] = None
    """
    How much of the book can be viewed in this locale. Will be 100 for VIEW_FULL; 0 for VIEW_SNIPPET_, VIEW_NONE and VIEW_METADATA; and some value between 0 and 100 (exclusive) for VIEW_PARTIAL.
    """

    public_domain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="publicDomain"),
        pydantic.Field(
            alias="publicDomain",
            description="If present, this is the rights policy's determination of the public domain status. (Of course, this determination is generally conservative (i.e. false negatives are likely), though exactly how conservative may depend on parameters to the rights policy.) If absent, public domain status can be inferred from view_type and view_reason, but that isn't quite perfectly reliable: view_type should always be VIEW_FULL for public domain, but view_reason might be REASON_PUBLIC_DOMAIN (definitely public domain, obviously), some other value, or absent. In the future, new viewabilities should always have this field whenever possible.",
        ),
    ] = None
    """
    If present, this is the rights policy's determination of the public domain status. (Of course, this determination is generally conservative (i.e. false negatives are likely), though exactly how conservative may depend on parameters to the rights policy.) If absent, public domain status can be inferred from view_type and view_reason, but that isn't quite perfectly reliable: view_type should always be VIEW_FULL for public domain, but view_reason might be REASON_PUBLIC_DOMAIN (definitely public domain, obviously), some other value, or absent. In the future, new viewabilities should always have this field whenever possible.
    """

    sourcedetails: typing.Optional[OceanLocaleViewabilitySourceDetails] = None
    view_reason: typing_extensions.Annotated[
        typing.Optional[OceanLocaleViewabilityViewReason],
        FieldMetadata(alias="viewReason"),
        pydantic.Field(alias="viewReason", description="The reason for the view_type."),
    ] = None
    """
    The reason for the view_type.
    """

    view_type: typing_extensions.Annotated[
        typing.Optional[OceanLocaleViewabilityViewType],
        FieldMetadata(alias="viewType"),
        pydantic.Field(alias="viewType", description="The viewability specified for this locale."),
    ] = None
    """
    The viewability specified for this locale.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
