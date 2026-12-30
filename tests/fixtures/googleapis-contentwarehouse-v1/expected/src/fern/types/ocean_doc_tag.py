

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_doc_tag_book_specific import OceanDocTagBookSpecific
from .ocean_doc_tag_catalog_specific import OceanDocTagCatalogSpecific
from .ocean_doc_tag_contributor import OceanDocTagContributor
from .ocean_doc_tag_magazine_specific import OceanDocTagMagazineSpecific
from .ocean_doc_tag_newspaper_specific import OceanDocTagNewspaperSpecific
from .ocean_doc_tag_patent_specific import OceanDocTagPatentSpecific
from .ocean_doc_tag_work_cluster import OceanDocTagWorkCluster
from .ocean_ge_price import OceanGePrice
from .ocean_image_size import OceanImageSize
from .ocean_volume_viewability import OceanVolumeViewability


class OceanDocTag(UniversalBaseModel):
    """
    ============> Next available number: 102 (ksridhara) <================
    """

    deprecated_application_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDApplicationDate"),
        pydantic.Field(alias="DEPRECATEDApplicationDate", description="this is in ONIX format."),
    ] = None
    """
    this is in ONIX format.
    """

    deprecated_issue_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDIssueDate"),
        pydantic.Field(alias="DEPRECATEDIssueDate", description="this is in ONIX format."),
    ] = None
    """
    this is in ONIX format.
    """

    deprecated_patent_assignee: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDPatentAssignee"),
        pydantic.Field(alias="DEPRECATEDPatentAssignee"),
    ] = None
    deprecated_patent_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDPatentNumber"),
        pydantic.Field(
            alias="DEPRECATEDPatentNumber",
            description="patent-specific fields. ALL DEPRECATED, moved into PatentSpecific group, above.",
        ),
    ] = None
    """
    patent-specific fields. ALL DEPRECATED, moved into PatentSpecific group, above.
    """

    deprecated_publisher_percent_visible: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDPublisherPercentVisible"),
        pydantic.Field(
            alias="DEPRECATEDPublisherPercentVisible",
            description="Percent rights granted by publisher. This should only be set, and definitely should only be considered, if source_type == BoundVolumeSource::PUBLISHER. '0' may mean we have no info on publisher rights so we have to just assume 0%. Deprecated as this is taken into account by viewability",
        ),
    ] = None
    """
    Percent rights granted by publisher. This should only be set, and definitely should only be considered, if source_type == BoundVolumeSource::PUBLISHER. '0' may mean we have no info on publisher rights so we have to just assume 0%. Deprecated as this is taken into account by viewability
    """

    authors: typing.Optional[str] = pydantic.Field(default=None)
    """
    TODO(leonid) Deprecate these Authors string for front end.
    """

    available_downloads: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="availableDownloads"),
        pydantic.Field(
            alias="availableDownloads",
            description="A bitmap containing all available download formats (values defined in AvaialableDownloadFormats enum) NOTE: Only populated for Volume level docs",
        ),
    ] = None
    """
    A bitmap containing all available download formats (values defined in AvaialableDownloadFormats enum) NOTE: Only populated for Volume level docs
    """

    block_snippet: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="blockSnippet"), pydantic.Field(alias="blockSnippet")
    ] = None
    bookspecific: typing.Optional[OceanDocTagBookSpecific] = None
    catalogspecific: typing.Optional[OceanDocTagCatalogSpecific] = None
    content_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description="The content type of the document. See BoundVolumeSource::ContentType in ocean/data/volume_types.protodevel for possible values.",
        ),
    ] = None
    """
    The content type of the document. See BoundVolumeSource::ContentType in ocean/data/volume_types.protodevel for possible values.
    """

    contributor: typing.Optional[typing.List[OceanDocTagContributor]] = None
    cover_page: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coverPage"),
        pydantic.Field(
            alias="coverPage",
            description="cover page (PrintedAsSeen string), to generate results snippet thumbnail image urls",
        ),
    ] = None
    """
    cover page (PrintedAsSeen string), to generate results snippet thumbnail image urls
    """

    cover_page_size: typing_extensions.Annotated[
        typing.Optional[OceanImageSize],
        FieldMetadata(alias="coverPageSize"),
        pydantic.Field(
            alias="coverPageSize",
            description="The size (in pixels) of the full-resolution clean images used for the cover page. The width and height will be zero if no image for that page.",
        ),
    ] = None
    """
    The size (in pixels) of the full-resolution clean images used for the cover page. The width and height will be zero if no image for that page.
    """

    editors: typing.Optional[str] = pydantic.Field(default=None)
    """
    Editors string for front end.
    """

    encrypted_expression_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptedExpressionId"),
        pydantic.Field(alias="encryptedExpressionId"),
    ] = None
    encrypted_volume_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="encryptedVolumeId"), pydantic.Field(alias="encryptedVolumeId")
    ] = None
    geo_restrict: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="geoRestrict"),
        pydantic.Field(
            alias="geoRestrict",
            description="DEPRECATED! Being replaced in favor of viewability, below. geo restrict info (from OceanRights::geo_restrict) In CAv2: geo restrict info (from ocean::VolumeImprintRights::geo_restrict)",
        ),
    ] = None
    """
    DEPRECATED! Being replaced in favor of viewability, below. geo restrict info (from OceanRights::geo_restrict) In CAv2: geo restrict info (from ocean::VolumeImprintRights::geo_restrict)
    """

    good_text_detail: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="goodTextDetail"),
        pydantic.Field(
            alias="goodTextDetail",
            description="Text quality as defined in CA_VolumeScoreResult::OACapabilities::TextQualityAssessment Note - This is only populated if good_text() and is_ge_quality() are true",
        ),
    ] = None
    """
    Text quality as defined in CA_VolumeScoreResult::OACapabilities::TextQualityAssessment Note - This is only populated if good_text() and is_ge_quality() are true
    """

    grantable_locale: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="grantableLocale"),
        pydantic.Field(
            alias="grantableLocale",
            description='List of locales for which this book can be bought from a publisher, and read as a Google eBook. Each locale is a lowercase, two-letter country-code (eg "ca"), and is copied from PublisherGrantability.Locale.locale, defined in ocean/data/docinfo/volume_viewability.proto.',
        ),
    ] = None
    """
    List of locales for which this book can be bought from a publisher, and read as a Google eBook. Each locale is a lowercase, two-letter country-code (eg "ca"), and is copied from PublisherGrantability.Locale.locale, defined in ocean/data/docinfo/volume_viewability.proto.
    """

    is_ge_quality: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGeQuality"),
        pydantic.Field(alias="isGeQuality", description="Set to true if volume has ge quality"),
    ] = None
    """
    Set to true if volume has ge quality
    """

    is_landing_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLandingPage"),
        pydantic.Field(alias="isLandingPage", description="whether this a landing page chosen at indexing time."),
    ] = None
    """
    whether this a landing page chosen at indexing time.
    """

    magazinespecific: typing.Optional[OceanDocTagMagazineSpecific] = None
    metadata_cover_exists: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="metadataCoverExists"),
        pydantic.Field(
            alias="metadataCoverExists",
            description="metadata_cover_exists will be set if there's a metadata-provided cover thumbnail. the thumbnail will be used for scanless books or when a scanned book is in metadata-only view.",
        ),
    ] = None
    """
    metadata_cover_exists will be set if there's a metadata-provided cover thumbnail. the thumbnail will be used for scanless books or when a scanned book is in metadata-only view.
    """

    metadata_cover_size: typing_extensions.Annotated[
        typing.Optional[OceanImageSize],
        FieldMetadata(alias="metadataCoverSize"),
        pydantic.Field(alias="metadataCoverSize", description="The size (in pixels) of the metadata cover image."),
    ] = None
    """
    The size (in pixels) of the metadata cover image.
    """

    newspaperspecific: typing.Optional[OceanDocTagNewspaperSpecific] = None
    num_pages: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numPages"),
        pydantic.Field(
            alias="numPages", description="Number of pages in this volume (usually as specified in metadata)"
        ),
    ] = None
    """
    Number of pages in this volume (usually as specified in metadata)
    """

    objectionable_content_bitmap: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="objectionableContentBitmap"),
        pydantic.Field(
            alias="objectionableContentBitmap",
            description="A bitmap indicating whether content may be objectionable NOTE: Only populated for volume level docs",
        ),
    ] = None
    """
    A bitmap indicating whether content may be objectionable NOTE: Only populated for volume level docs
    """

    page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageNumber"),
        pydantic.Field(
            alias="pageNumber",
            description="page_number of the page (OceanTypes::PageNumberType) In CAv2: page_number of the page ocean::PageNumber::T",
        ),
    ] = None
    """
    page_number of the page (OceanTypes::PageNumberType) In CAv2: page_number of the page ocean::PageNumber::T
    """

    pageid: typing.Optional[int] = pydantic.Field(default=None)
    """
    pageid of the page (OceanTypes::PageIdType)
    """

    pagerank: typing.Optional[float] = pydantic.Field(default=None)
    """
    the page rank value of the book page
    """

    patentspecific: typing.Optional[OceanDocTagPatentSpecific] = None
    price: typing.Optional[OceanGePrice] = pydantic.Field(default=None)
    """
    Price information for a volume (per locale). Note existence of a price for a locale implies that the book is sellable for that locale.
    """

    printed_page_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="printedPageNumber"),
        pydantic.Field(
            alias="printedPageNumber",
            description="printed page number (OceanPrintedPageNumber; from OceanPageInfoMap::Page::printed_page_number)",
        ),
    ] = None
    """
    printed page number (OceanPrintedPageNumber; from OceanPageInfoMap::Page::printed_page_number)
    """

    ref_page_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="refPageUrl"),
        pydantic.Field(alias="refPageUrl", description="the URL of the reference page (About this book)"),
    ] = None
    """
    the URL of the reference page (About this book)
    """

    search_in_book_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchInBookUrl"),
        pydantic.Field(alias="searchInBookUrl", description='the URL for the "search in book"'),
    ] = None
    """
    the URL for the "search in book"
    """

    segment_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="segmentTime"), pydantic.Field(alias="segmentTime")
    ] = None
    source_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(
            alias="sourceType",
            description="The source type of the document. See BoundVolumeSource::SourceType in ocean/data/volume_types.protodevel for possible values.",
        ),
    ] = None
    """
    The source type of the document. See BoundVolumeSource::SourceType in ocean/data/volume_types.protodevel for possible values.
    """

    structured_page_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="structuredPageNumber"),
        pydantic.Field(
            alias="structuredPageNumber",
            description="In CAv2 only: structured page number (printed number as we understand it) (result of ocean::StructuredPageNumberProto::AppendToString)",
        ),
    ] = None
    """
    In CAv2 only: structured page number (printed number as we understand it) (result of ocean::StructuredPageNumberProto::AppendToString)
    """

    sub_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subTitle"),
        pydantic.Field(alias="subTitle", description="Sub title string for front end"),
    ] = None
    """
    Sub title string for front end
    """

    subject_bitmap: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subjectBitmap"),
        pydantic.Field(
            alias="subjectBitmap",
            description="Bitmap indicating top-level subjects associated with this document. See ocean/metadata/subjects/util.h for more detail.",
        ),
    ] = None
    """
    Bitmap indicating top-level subjects associated with this document. See ocean/metadata/subjects/util.h for more detail.
    """

    thumbnail_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailUrl"),
        pydantic.Field(alias="thumbnailUrl", description="the URL of the cover page."),
    ] = None
    """
    the URL of the cover page.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title string for front end.
    """

    url_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="urlKey"),
        pydantic.Field(
            alias="urlKey",
            description="Bibkey to be used as part of the URL (to make them persistent in some sense). This is obtained by doing a GetURLKey() on the bibdata which returns the main bibkey associated with the volume based on priority. This is parseable into an OceanVolumeBibKey (ocean/metadata/bibkeys.h) Note: This should ideally be a required field longer term but for now keeping it optional for compatibility. In case of this being absent, we don't include the key in the URL (just use volumeId as before). Note: For content type books, this key is supplemented by other bibkeys for this volumes(the field is aux_bibkeys)",
        ),
    ] = None
    """
    Bibkey to be used as part of the URL (to make them persistent in some sense). This is obtained by doing a GetURLKey() on the bibdata which returns the main bibkey associated with the volume based on priority. This is parseable into an OceanVolumeBibKey (ocean/metadata/bibkeys.h) Note: This should ideally be a required field longer term but for now keeping it optional for compatibility. In case of this being absent, we don't include the key in the URL (just use volumeId as before). Note: For content type books, this key is supplemented by other bibkeys for this volumes(the field is aux_bibkeys)
    """

    using_actual_cover: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usingActualCover"),
        pydantic.Field(
            alias="usingActualCover",
            description="using_actual_cover will be set if we are using the actual cover of the book (instead of the table of content, etc.). This is particularly useful to identify books where we inserted a generated cover via Coverups.",
        ),
    ] = None
    """
    using_actual_cover will be set if we are using the actual cover of the book (instead of the table of content, etc.). This is particularly useful to identify books where we inserted a generated cover via Coverups.
    """

    viewability: typing.Optional[OceanVolumeViewability] = pydantic.Field(default=None)
    """
    Volume viewability, which defines how/if the volume should be displayed in various locales.
    """

    volume_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="volumeType"), pydantic.Field(alias="volumeType")
    ] = None
    volume_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="volumeVersion"),
        pydantic.Field(
            alias="volumeVersion",
            description="The version of the volume (serialized form). ONLY populated for Volume level docs",
        ),
    ] = None
    """
    The version of the volume (serialized form). ONLY populated for Volume level docs
    """

    workcluster: typing.Optional[OceanDocTagWorkCluster] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
