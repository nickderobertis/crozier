

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .science_ocean_view import ScienceOceanView


class ScienceCitationDownloadUrl(UniversalBaseModel):
    """
    Download URL mentioned in citation; we keep up to K of them LINT.IfChange
    """

    broken_landing_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="BrokenLandingPage"),
        pydantic.Field(alias="BrokenLandingPage", description="set if we know the landing page is broken"),
    ] = None
    """
    set if we know the landing page is broken
    """

    canonical_urlfp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="CanonicalUrlfp"), pydantic.Field(alias="CanonicalUrlfp")
    ] = None
    content_checksum: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ContentChecksum"),
        pydantic.Field(alias="ContentChecksum", description="checksum of the page"),
    ] = None
    """
    checksum of the page
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ContentType"),
        pydantic.Field(alias="ContentType", description="makes gws display nicer :)"),
    ] = None
    """
    makes gws display nicer :)
    """

    crawl_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CrawlTimestamp"),
        pydantic.Field(alias="CrawlTimestamp", description="seconds since the epoch"),
    ] = None
    """
    seconds since the epoch
    """

    dmca_notice: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DMCANotice"),
        pydantic.Field(alias="DMCANotice", description="metatag: URL; result was taken down"),
    ] = None
    """
    metatag: URL; result was taken down
    """

    display_org: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DisplayOrg"),
        pydantic.Field(alias="DisplayOrg", description="publisher display name"),
    ] = None
    """
    publisher display name
    """

    display_priority: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DisplayPriority"),
        pydantic.Field(alias="DisplayPriority", description="display preference score"),
    ] = None
    """
    display preference score
    """

    download_day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DownloadDay"), pydantic.Field(alias="DownloadDay")
    ] = None
    download_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DownloadMonth"),
        pydantic.Field(alias="DownloadMonth", description="DownloadMonth is a zero-indexed field (0 is January)."),
    ] = None
    """
    DownloadMonth is a zero-indexed field (0 is January).
    """

    download_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DownloadYear"),
        pydantic.Field(alias="DownloadYear", description="no abbrv"),
    ] = None
    """
    no abbrv
    """

    excerpt_content: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ExcerptContent"),
        pydantic.Field(alias="ExcerptContent", description="first few lines of abstract'ish excerpt"),
    ] = None
    """
    first few lines of abstract'ish excerpt
    """

    excerpt_debug_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ExcerptDebugLabel"),
        pydantic.Field(alias="ExcerptDebugLabel", description="label for excerpt (abstract, summary, ..)"),
    ] = None
    """
    label for excerpt (abstract, summary, ..)
    """

    first_discovered: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="FirstDiscovered"),
        pydantic.Field(alias="FirstDiscovered", description="seconds since the epoch"),
    ] = None
    """
    seconds since the epoch
    """

    hosted_num_pages: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="HostedNumPages"),
        pydantic.Field(alias="HostedNumPages", description="explicit zero means hosting failed"),
    ] = None
    """
    explicit zero means hosting failed
    """

    hosted_start_page: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="HostedStartPage"), pydantic.Field(alias="HostedStartPage")
    ] = None
    html_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HtmlTitle"),
        pydantic.Field(alias="HtmlTitle", description="html title of the page"),
    ] = None
    """
    html title of the page
    """

    in_prev_index: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="InPrevIndex"),
        pydantic.Field(alias="InPrevIndex", description="is url included in a previous index"),
    ] = None
    """
    is url included in a previous index
    """

    index_priority: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="IndexPriority"),
        pydantic.Field(alias="IndexPriority", description="indexing preference score"),
    ] = None
    """
    indexing preference score
    """

    legal_must_include: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LegalMustInclude"),
        pydantic.Field(alias="LegalMustInclude", description="e.g., in law_articles.pat"),
    ] = None
    """
    e.g., in law_articles.pat
    """

    likely_ahead_print: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LikelyAheadPrint"),
        pydantic.Field(
            alias="LikelyAheadPrint", description="Whether this is likely the URL for an ahead print, at indexing time."
        ),
    ] = None
    """
    Whether this is likely the URL for an ahead print, at indexing time.
    """

    likely_different_metrics_venue: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LikelyDifferentMetricsVenue"),
        pydantic.Field(
            alias="LikelyDifferentMetricsVenue",
            description="In the context of a given venue in Scholar Metrics, whether this URL likely does not link to the current venue.",
        ),
    ] = None
    """
    In the context of a given venue in Scholar Metrics, whether this URL likely does not link to the current venue.
    """

    likely_legal_journal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LikelyLegalJournal"),
        pydantic.Field(alias="LikelyLegalJournal", description="e.g., in legal_journals.pat"),
    ] = None
    """
    e.g., in legal_journals.pat
    """

    likely_no_cache: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LikelyNoCache"),
        pydantic.Field(alias="LikelyNoCache", description="badurls_nocache at indexing time"),
    ] = None
    """
    badurls_nocache at indexing time
    """

    likely_no_index: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LikelyNoIndex"),
        pydantic.Field(alias="LikelyNoIndex", description="badurls_noreturngws at indexing time"),
    ] = None
    """
    badurls_noreturngws at indexing time
    """

    likely_world_viewable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="LikelyWorldViewable"),
        pydantic.Field(
            alias="LikelyWorldViewable",
            description="Likely to be free-to-read for everyone, after accounting for library links etc.",
        ),
    ] = None
    """
    Likely to be free-to-read for everyone, after accounting for library links etc.
    """

    long_chunk_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="LongChunkCount"),
        pydantic.Field(alias="LongChunkCount", description="number of long paragraphs"),
    ] = None
    """
    number of long paragraphs
    """

    maybe_no_index_reparse: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="MaybeNoIndexReparse"),
        pydantic.Field(
            alias="MaybeNoIndexReparse",
            description="Incremental only: mark as NoIndexed if this is a reparse and the base version is NoIndexed.",
        ),
    ] = None
    """
    Incremental only: mark as NoIndexed if this is a reparse and the base version is NoIndexed.
    """

    metadata_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MetadataUrl"),
        pydantic.Field(alias="MetadataUrl", description="url of publisher metadata file"),
    ] = None
    """
    url of publisher metadata file
    """

    must_include: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="MustInclude"),
        pydantic.Field(alias="MustInclude", description="e.g., in science_articles.pat"),
    ] = None
    """
    e.g., in science_articles.pat
    """

    no_archive: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="NoArchive"),
        pydantic.Field(alias="NoArchive", description="metatag: don't show cached version"),
    ] = None
    """
    metatag: don't show cached version
    """

    no_index: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="NoIndex"),
        pydantic.Field(alias="NoIndex", description="metatag: don't display this url"),
    ] = None
    """
    metatag: don't display this url
    """

    no_snippet: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="NoSnippet"),
        pydantic.Field(alias="NoSnippet", description="metatag: don't show snippet"),
    ] = None
    """
    metatag: don't show snippet
    """

    ocean_view: typing_extensions.Annotated[
        typing.Optional[ScienceOceanView],
        FieldMetadata(alias="OceanView"),
        pydantic.Field(alias="OceanView", description="describes whether url is viewable in ocean"),
    ] = None
    """
    describes whether url is viewable in ocean
    """

    out_link_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="OutLinkCount"),
        pydantic.Field(alias="OutLinkCount", description="number of external URLs (in PDF)."),
    ] = None
    """
    number of external URLs (in PDF).
    """

    page_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PageCount"),
        pydantic.Field(
            alias="PageCount",
            description="Number of pages in the pdf2html conversion output. Only set for PDFs. For a partitioned PDF, this is the page count of the entire volume.",
        ),
    ] = None
    """
    Number of pages in the pdf2html conversion output. Only set for PDFs. For a partitioned PDF, this is the page count of the entire volume.
    """

    references_in_prev_index: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ReferencesInPrevIndex"),
        pydantic.Field(alias="ReferencesInPrevIndex", description="were references parsed in a previous index"),
    ] = None
    """
    were references parsed in a previous index
    """

    type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="ArticleType for this particular url"),
    ] = None
    """
    ArticleType for this particular url
    """

    url_after_redirects: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="UrlAfterRedirects"), pydantic.Field(alias="UrlAfterRedirects")
    ] = None
    url_str: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="UrlStr"), pydantic.Field(alias="UrlStr")
    ] = None
    word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="WordCount"),
        pydantic.Field(alias="WordCount", description="number of words in content/body"),
    ] = None
    """
    number of words in content/body
    """

    world_viewable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="WorldViewable"),
        pydantic.Field(alias="WorldViewable", description="metatag: is viewable by world"),
    ] = None
    """
    metatag: is viewable by world
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
