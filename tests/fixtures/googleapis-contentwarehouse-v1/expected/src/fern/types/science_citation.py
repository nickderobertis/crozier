

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .legal_citation import LegalCitation
from .science_citation_abstract_display import ScienceCitationAbstractDisplay
from .science_citation_abstract_source import ScienceCitationAbstractSource
from .science_citation_access_url import ScienceCitationAccessUrl
from .science_citation_alternate_abstract import ScienceCitationAlternateAbstract
from .science_citation_alternate_title import ScienceCitationAlternateTitle
from .science_citation_anchor import ScienceCitationAnchor
from .science_citation_author import ScienceCitationAuthor
from .science_citation_category import ScienceCitationCategory
from .science_citation_cleared_reason import ScienceCitationClearedReason
from .science_citation_download_url import ScienceCitationDownloadUrl
from .science_citation_funding import ScienceCitationFunding
from .science_citation_reference_discussion import ScienceCitationReferenceDiscussion
from .science_citation_subject import ScienceCitationSubject
from .science_citation_translated_author import ScienceCitationTranslatedAuthor
from .science_citation_union_catalog import ScienceCitationUnionCatalog


class ScienceCitation(UniversalBaseModel):
    abstract_citation_source: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="AbstractCitationSource"),
        pydantic.Field(
            alias="AbstractCitationSource",
            description="The source of abstract text that is chosen by science docid assigner.",
        ),
    ] = None
    """
    The source of abstract text that is chosen by science docid assigner.
    """

    abstract_display: typing_extensions.Annotated[
        typing.Optional[ScienceCitationAbstractDisplay],
        FieldMetadata(alias="AbstractDisplay"),
        pydantic.Field(alias="AbstractDisplay"),
    ] = None
    abstract_html: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AbstractHtml"),
        pydantic.Field(
            alias="AbstractHtml", description="Version of abstract field for display. Contains unsanitized XML/HTML."
        ),
    ] = None
    """
    Version of abstract field for display. Contains unsanitized XML/HTML.
    """

    abstract_html_left_over: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AbstractHtmlLeftOver"),
        pydantic.Field(
            alias="AbstractHtmlLeftOver",
            description="Leftovers from AbstractHtml. These are usually unrecognized xml/html entities or xml/html tags",
        ),
    ] = None
    """
    Leftovers from AbstractHtml. These are usually unrecognized xml/html entities or xml/html tags
    """

    abstract_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AbstractLanguage"), pydantic.Field(alias="AbstractLanguage")
    ] = None
    abstract_source: typing_extensions.Annotated[
        typing.Optional[ScienceCitationAbstractSource],
        FieldMetadata(alias="AbstractSource"),
        pydantic.Field(alias="AbstractSource"),
    ] = None
    abstract_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AbstractText"), pydantic.Field(alias="AbstractText")
    ] = None
    abstract_type_from_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AbstractTypeFromSource"),
        pydantic.Field(
            alias="AbstractTypeFromSource",
            description="The original (unnormalized) type of an abstract. AbstractDisplay holds a normalized type deduced from things like tagnames, tag-attributes, keywords in documents or the placement of the abstract in the document. This field is meant for the type of the abstract identified explicitly by the source document. E.g., the value of the 'abstract-type' attribute from a tag in XML ('primary abstract', 'summary', 'highlights' etc.).",
        ),
    ] = None
    """
    The original (unnormalized) type of an abstract. AbstractDisplay holds a normalized type deduced from things like tagnames, tag-attributes, keywords in documents or the placement of the abstract in the document. This field is meant for the type of the abstract identified explicitly by the source document. E.g., the value of the 'abstract-type' attribute from a tag in XML ('primary abstract', 'summary', 'highlights' etc.).
    """

    alternate_version_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AlternateVersionID"),
        pydantic.Field(
            alias="AlternateVersionID",
            description="Fingerprint of the URL after applying crawl and aggregate rewrites. Different citations with the same AlternateVersionID must have the same VersionID, but not necessarily vice versa. Omitted when identical to the VersionID.",
        ),
    ] = None
    """
    Fingerprint of the URL after applying crawl and aggregate rewrites. Different citations with the same AlternateVersionID must have the same VersionID, but not necessarily vice versa. Omitted when identical to the VersionID.
    """

    anchors: typing_extensions.Annotated[
        typing.Optional[typing.List[ScienceCitationAnchor]],
        FieldMetadata(alias="Anchors"),
        pydantic.Field(
            alias="Anchors",
            description="All the anchor text (before, after, formal, etc) for this citation in the referring page.",
        ),
    ] = None
    """
    All the anchor text (before, after, formal, etc) for this citation in the referring page.
    """

    arxiv_section: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ArxivSection"),
        pydantic.Field(alias="ArxivSection", description="e.g. hep-ph"),
    ] = None
    """
    e.g. hep-ph
    """

    author_list_has_et_al: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="AuthorListHasEtAl"),
        pydantic.Field(
            alias="AuthorListHasEtAl", description='whether this citation had an "et al" in the author list'
        ),
    ] = None
    """
    whether this citation had an "et al" in the author list
    """

    author_metatag_left_over: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AuthorMetatagLeftOver"),
        pydantic.Field(alias="AuthorMetatagLeftOver"),
    ] = None
    base_global_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BaseGlobalID"),
        pydantic.Field(
            alias="BaseGlobalID",
            description="Global document identifier - only available when building increments over a known base index. This id is from the base index.",
        ),
    ] = None
    """
    Global document identifier - only available when building increments over a known base index. This id is from the base index.
    """

    base_local_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BaseLocalID"),
        pydantic.Field(
            alias="BaseLocalID",
            description="Set when building an incremental index. Whereas BaseGlobalID is the ID of the corresponding base cluster, the local ID is the ID of an individual citation within that base cluster that corresponds to this reparse.",
        ),
    ] = None
    """
    Set when building an incremental index. Whereas BaseGlobalID is the ID of the corresponding base cluster, the local ID is the ID of an individual citation within that base cluster that corresponds to this reparse.
    """

    borrowed_authors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="BorrowedAuthors"),
        pydantic.Field(alias="BorrowedAuthors", description="one bit per author"),
    ] = None
    """
    one bit per author
    """

    borrowed_fields: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="BorrowedFields"),
        pydantic.Field(alias="BorrowedFields", description="OR of FieldType"),
    ] = None
    """
    OR of FieldType
    """

    chapter: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Chapter"), pydantic.Field(alias="Chapter")
    ] = None
    citation_source: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="CitationSource"),
        pydantic.Field(alias="CitationSource", description="citation src: dblp/crossref/paper etc"),
    ] = None
    """
    citation src: dblp/crossref/paper etc
    """

    citation_source_crawl_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CitationSourceCrawlTimestamp"),
        pydantic.Field(
            alias="CitationSourceCrawlTimestamp",
            description="Seconds since the epoch, should be consistent with CitationSourceUrl.",
        ),
    ] = None
    """
    Seconds since the epoch, should be consistent with CitationSourceUrl.
    """

    citation_source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CitationSourceUrl"),
        pydantic.Field(alias="CitationSourceUrl", description="url where record came from"),
    ] = None
    """
    url where record came from
    """

    citation_src: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CitationSrc"),
        pydantic.Field(alias="CitationSrc", description="DEPRECATED: use CitationSource"),
    ] = None
    """
    DEPRECATED: use CitationSource
    """

    cleared_reason: typing_extensions.Annotated[
        typing.Optional[ScienceCitationClearedReason],
        FieldMetadata(alias="ClearedReason"),
        pydantic.Field(alias="ClearedReason"),
    ] = None
    cluster_discovery_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ClusterDiscoveryDate"),
        pydantic.Field(
            alias="ClusterDiscoveryDate",
            description="Used for logging, recommendations, and sort-by-date. Contains the earliest discovery date of the cluster, adjusted for earlier publication dates. Stored in Universal time scale (100 ns ticks since 0001 AD) because Unix timestamp would lead to negative dates for pre-1970 docs.",
        ),
    ] = None
    """
    Used for logging, recommendations, and sort-by-date. Contains the earliest discovery date of the cluster, adjusted for earlier publication dates. Stored in Universal time scale (100 ns ticks since 0001 AD) because Unix timestamp would lead to negative dates for pre-1970 docs.
    """

    conference_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ConferenceId"),
        pydantic.Field(alias="ConferenceId", description="Identifier for conference series - issn-lite"),
    ] = None
    """
    Identifier for conference series - issn-lite
    """

    conference_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ConferenceNumber"),
        pydantic.Field(alias="ConferenceNumber", description='27 in the "27th conference on magical realism"'),
    ] = None
    """
    27 in the "27th conference on magical realism"
    """

    crawled_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CrawledDocid"),
        pydantic.Field(
            alias="CrawledDocid",
            description="If a citation is merged from a crawled version and a metadata version, keep the normal docid fp of the crawled version for clustering FP of normal docid of crawl version",
        ),
    ] = None
    """
    If a citation is merged from a crawled version and a metadata version, keep the normal docid fp of the crawled version for clustering FP of normal docid of crawl version
    """

    deprecated_metadata_source_file: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDMetadataSourceFile"),
        pydantic.Field(alias="DEPRECATEDMetadataSourceFile"),
    ] = None
    deprecated_publisher_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDPublisherDisplayName"),
        pydantic.Field(
            alias="DEPRECATEDPublisherDisplayName", description="these fields moved to DownloadURL where they belong"
        ),
    ] = None
    """
    these fields moved to DownloadURL where they belong
    """

    doi: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DOI"),
        pydantic.Field(alias="DOI", description="Digital Object Identifier"),
    ] = None
    """
    Digital Object Identifier
    """

    dblp_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="DblpId"), pydantic.Field(alias="DblpId")
    ] = None
    document_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DocumentID"),
        pydantic.Field(
            alias="DocumentID",
            description="Local document identifier - url fingerprint if we know the url, or fingerprint of all fields if we don't. Different urls have different local docids.",
        ),
    ] = None
    """
    Local document identifier - url fingerprint if we know the url, or fingerprint of all fields if we don't. Different urls have different local docids.
    """

    dspace_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DspaceID"),
        pydantic.Field(alias="DspaceID", description="Dspace uses handle.net handles"),
    ] = None
    """
    Dspace uses handle.net handles
    """

    edition: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Edition"), pydantic.Field(alias="Edition")
    ] = None
    editor: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="Editor"), pydantic.Field(alias="Editor")
    ] = None
    file_creation_day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="FileCreationDay"), pydantic.Field(alias="FileCreationDay")
    ] = None
    file_creation_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="FileCreationMonth"),
        pydantic.Field(alias="FileCreationMonth", description="zero-indexed field"),
    ] = None
    """
    zero-indexed field
    """

    file_creation_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="FileCreationYear"),
        pydantic.Field(alias="FileCreationYear", description="date of creation of the pdf/doc"),
    ] = None
    """
    date of creation of the pdf/doc
    """

    isbn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ISBN"), pydantic.Field(alias="ISBN")
    ] = None
    isbn_variant: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="ISBNVariant"), pydantic.Field(alias="ISBNVariant")
    ] = None
    issn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ISSN"), pydantic.Field(alias="ISSN")
    ] = None
    issn_variant: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="ISSNVariant"), pydantic.Field(alias="ISSNVariant")
    ] = None
    incremental_expected: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IncrementalExpected"),
        pydantic.Field(
            alias="IncrementalExpected", description="Is this article expected to have been indexed in the incremental?"
        ),
    ] = None
    """
    Is this article expected to have been indexed in the incremental?
    """

    joi: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="JOI"), pydantic.Field(alias="JOI")] = (
        None
    )
    keywords: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="Keywords"), pydantic.Field(alias="Keywords")
    ] = None
    lccn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="LCCN"),
        pydantic.Field(alias="LCCN", description="library of congress call number"),
    ] = None
    """
    library of congress call number
    """

    language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Language"), pydantic.Field(alias="Language")
    ] = None
    legal_citation: typing_extensions.Annotated[
        typing.Optional[LegalCitation],
        FieldMetadata(alias="LegalCitation"),
        pydantic.Field(
            alias="LegalCitation",
            description="The ScienceCitation is how metadata passes through the scholar system. For legal, we use the normal ScienceCitation for the metadata/citation of legal journals. For court/government documents (like opinions or statues), we wrap it in the following embedded message",
        ),
    ] = None
    """
    The ScienceCitation is how metadata passes through the scholar system. For legal, we use the normal ScienceCitation for the metadata/citation of legal journals. For court/government documents (like opinions or statues), we wrap it in the following embedded message
    """

    level_of_discussion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="LevelOfDiscussion"),
        pydantic.Field(
            alias="LevelOfDiscussion",
            description="If this is a target reference, the level of discussion of this reference.",
        ),
    ] = None
    """
    If this is a target reference, the level of discussion of this reference.
    """

    note: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Note"),
        pydantic.Field(alias="Note", description="random string data - unparsed"),
    ] = None
    """
    random string data - unparsed
    """

    num_backward_links: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumBackwardLinks"),
        pydantic.Field(alias="NumBackwardLinks", description="for display in gws"),
    ] = None
    """
    for display in gws
    """

    num_backward_links_from_legal: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumBackwardLinksFromLegal"),
        pydantic.Field(alias="NumBackwardLinksFromLegal", description="hack for legal rollout"),
    ] = None
    """
    hack for legal rollout
    """

    num_backward_links_in_wo_s: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumBackwardLinksInWoS"),
        pydantic.Field(alias="NumBackwardLinksInWoS", description="numcited in WoS"),
    ] = None
    """
    numcited in WoS
    """

    num_forward_links: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumForwardLinks"),
        pydantic.Field(alias="NumForwardLinks", description="for display in gws"),
    ] = None
    """
    for display in gws
    """

    num_good_embedded_refs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumGoodEmbeddedRefs"),
        pydantic.Field(alias="NumGoodEmbeddedRefs", description="good embedded refs"),
    ] = None
    """
    good embedded refs
    """

    num_hosted_pages: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumHostedPages"),
        pydantic.Field(
            alias="NumHostedPages",
            description="If set, then we host this many pages of this citation's content. Note that this field may be set to 0, in which case we should be hosting this content but have failed. DEPRECATED, moved to DownloadURL",
        ),
    ] = None
    """
    If set, then we host this many pages of this citation's content. Note that this field may be set to 0, in which case we should be hosting this content but have failed. DEPRECATED, moved to DownloadURL
    """

    num_key_quotes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumKeyQuotes"),
        pydantic.Field(alias="NumKeyQuotes", description="for display in gws"),
    ] = None
    """
    for display in gws
    """

    num_related: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumRelated"),
        pydantic.Field(alias="NumRelated", description="for display in gws"),
    ] = None
    """
    for display in gws
    """

    num_related2: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumRelated2"),
        pydantic.Field(alias="NumRelated2", description="for experiments"),
    ] = None
    """
    for experiments
    """

    num_related3: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumRelated3"),
        pydantic.Field(alias="NumRelated3", description="for experiments"),
    ] = None
    """
    for experiments
    """

    num_section_refs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumSectionRefs"),
        pydantic.Field(alias="NumSectionRefs", description="refs in marked section"),
    ] = None
    """
    refs in marked section
    """

    num_versions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumVersions"),
        pydantic.Field(alias="NumVersions", description="for display in gws"),
    ] = None
    """
    for display in gws
    """

    number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Number"), pydantic.Field(alias="Number", description="can be 1-3")
    ] = None
    """
    can be 1-3
    """

    online_day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="OnlineDay"), pydantic.Field(alias="OnlineDay")
    ] = None
    online_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="OnlineMonth"),
        pydantic.Field(alias="OnlineMonth", description="OnlineMonth is a zero-indexed field (0 is January)."),
    ] = None
    """
    OnlineMonth is a zero-indexed field (0 is January).
    """

    online_year: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="OnlineYear"), pydantic.Field(alias="OnlineYear")
    ] = None
    other_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OtherID"),
        pydantic.Field(alias="OtherID", description="eg ERIC doc number or TR number"),
    ] = None
    """
    eg ERIC doc number or TR number
    """

    pmcid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PMCID"), pydantic.Field(alias="PMCID")
    ] = None
    pmid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PMID"), pydantic.Field(alias="PMID", description="Pubmed ID")
    ] = None
    """
    Pubmed ID
    """

    pages: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Pages"),
        pydantic.Field(
            alias="Pages",
            description="Using string to handle all kinds of page specifications. Internal structure is not really needed.",
        ),
    ] = None
    """
    Using string to handle all kinds of page specifications. Internal structure is not really needed.
    """

    parse_source: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ParseSource"), pydantic.Field(alias="ParseSource")
    ] = None
    patent_application_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PatentApplicationNumber"),
        pydantic.Field(
            alias="PatentApplicationNumber",
            description="Note that an issued patent has a PatentNumber and can also have a PatentApplicationNumber, whereas a patent application has a PatentApplicationNumber and can also have a PatentPublicationNumber.",
        ),
    ] = None
    """
    Note that an issued patent has a PatentNumber and can also have a PatentApplicationNumber, whereas a patent application has a PatentApplicationNumber and can also have a PatentPublicationNumber.
    """

    patent_classification: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="PatentClassification"),
        pydantic.Field(alias="PatentClassification", description='patent classification e.g., "B24B 3100"'),
    ] = None
    """
    patent classification e.g., "B24B 3100"
    """

    patent_country: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="PatentCountry"),
        pydantic.Field(
            alias="PatentCountry",
            description="2-letter country code where patent was issued, see ocean/metadata/patent_record.proto::Patent_Record::country_code for EPO one patent pertains to a list of countries.",
        ),
    ] = None
    """
    2-letter country code where patent was issued, see ocean/metadata/patent_record.proto::Patent_Record::country_code for EPO one patent pertains to a list of countries.
    """

    patent_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PatentNumber"),
        pydantic.Field(alias="PatentNumber", description="number according to USPTO/EPO/JPO scheme."),
    ] = None
    """
    number according to USPTO/EPO/JPO scheme.
    """

    patent_office: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PatentOffice"),
        pydantic.Field(alias="PatentOffice", description="one of the above"),
    ] = None
    """
    one of the above
    """

    patent_publication_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PatentPublicationNumber"),
        pydantic.Field(alias="PatentPublicationNumber"),
    ] = None
    publication_day: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PublicationDay"),
        pydantic.Field(
            alias="PublicationDay", description="for patents, publicationD/M/Y is the date of issue, not application"
        ),
    ] = None
    """
    for patents, publicationD/M/Y is the date of issue, not application
    """

    publication_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PublicationMonth"),
        pydantic.Field(
            alias="PublicationMonth",
            description="month from bibtex PublicationMonth is a zero-indexed field (0 is January).",
        ),
    ] = None
    """
    month from bibtex PublicationMonth is a zero-indexed field (0 is January).
    """

    publication_venue: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PublicationVenue"),
        pydantic.Field(
            alias="PublicationVenue",
            description="where published - subsumes booktitle, howpublished and journal from bibtex",
        ),
    ] = None
    """
    where published - subsumes booktitle, howpublished and journal from bibtex
    """

    publication_venue_variant: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="PublicationVenueVariant"),
        pydantic.Field(alias="PublicationVenueVariant"),
    ] = None
    publication_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PublicationYear"),
        pydantic.Field(alias="PublicationYear", description="year from bibtext full year"),
    ] = None
    """
    year from bibtext full year
    """

    publisher_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PublisherAddress"),
        pydantic.Field(alias="PublisherAddress", description="address from bibtex"),
    ] = None
    """
    address from bibtex
    """

    publisher_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PublisherId"), pydantic.Field(alias="PublisherId")
    ] = None
    publisher_org: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PublisherOrg"),
        pydantic.Field(alias="PublisherOrg", description="subsumes organization, school and institution from bibtex"),
    ] = None
    """
    subsumes organization, school and institution from bibtex
    """

    pubvenue_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PubvenueID"),
        pydantic.Field(alias="PubvenueID", description="local journal number"),
    ] = None
    """
    local journal number
    """

    review_type_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ReviewTypeReason"),
        pydantic.Field(alias="ReviewTypeReason", description="bitmap of ReviewArticleTypeReasons"),
    ] = None
    """
    bitmap of ReviewArticleTypeReasons
    """

    sici: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="SICI"), pydantic.Field(alias="SICI")
    ] = None
    series: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Series"), pydantic.Field(alias="Series")
    ] = None
    title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Title"), pydantic.Field(alias="Title")
    ] = None
    title_html: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TitleHtml"),
        pydantic.Field(alias="TitleHtml", description="Version of title for display. Contains unsanitized HTML/XML."),
    ] = None
    """
    Version of title for display. Contains unsanitized HTML/XML.
    """

    title_html_left_over: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TitleHtmlLeftOver"),
        pydantic.Field(
            alias="TitleHtmlLeftOver",
            description="Leftovers from TitleHtml. These are usually unrecognized xml/html entities or xml/html tags",
        ),
    ] = None
    """
    Leftovers from TitleHtml. These are usually unrecognized xml/html entities or xml/html tags
    """

    translated_author_list_has_et_al: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="TranslatedAuthorListHasEtAl"),
        pydantic.Field(
            alias="TranslatedAuthorListHasEtAl", description="etal marker for the translated author list - just in case"
        ),
    ] = None
    """
    etal marker for the translated author list - just in case
    """

    type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Type"), pydantic.Field(alias="Type", description="ArticleType")
    ] = None
    """
    ArticleType
    """

    unmatched_email_addr: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="UnmatchedEmailAddr"),
        pydantic.Field(
            alias="UnmatchedEmailAddr",
            description="Email addresses found in the document that we weren't able to match",
        ),
    ] = None
    """
    Email addresses found in the document that we weren't able to match
    """

    unmatched_institution: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="UnmatchedInstitution"),
        pydantic.Field(
            alias="UnmatchedInstitution",
            description="Author affiliations found in the document that we weren't able to match up to specific authors.",
        ),
    ] = None
    """
    Author affiliations found in the document that we weren't able to match up to specific authors.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="VersionID"),
        pydantic.Field(
            alias="VersionID",
            description="Document version identifier - fingerprint of an id computed from the url, or of bibliographic data from a publisher. Different urls for the same article from the same source have the same version id (e.g., abstract, pdf version, and html version).",
        ),
    ] = None
    """
    Document version identifier - fingerprint of an id computed from the url, or of bibliographic data from a publisher. Different urls for the same article from the same source have the same version id (e.g., abstract, pdf version, and html version).
    """

    volume: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Volume"), pydantic.Field(alias="Volume")
    ] = None
    wosid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="WOSID"),
        pydantic.Field(alias="WOSID", description="Web of Science ID"),
    ] = None
    """
    Web of Science ID
    """

    world_viewable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="WorldViewable"),
        pydantic.Field(alias="WorldViewable", description="Is this version of the article world viewable?"),
    ] = None
    """
    Is this version of the article world viewable?
    """

    accessurl: typing.Optional[typing.List[ScienceCitationAccessUrl]] = None
    alternateabstract: typing.Optional[typing.List[ScienceCitationAlternateAbstract]] = None
    alternatetitle: typing.Optional[typing.List[ScienceCitationAlternateTitle]] = None
    author: typing.Optional[typing.List[ScienceCitationAuthor]] = None
    category: typing.Optional[typing.List[ScienceCitationCategory]] = None
    downloadurl: typing.Optional[typing.List[ScienceCitationDownloadUrl]] = None
    funding: typing.Optional[typing.List[ScienceCitationFunding]] = None
    referencediscussion: typing.Optional[typing.List[ScienceCitationReferenceDiscussion]] = None
    subject: typing.Optional[typing.List[ScienceCitationSubject]] = None
    translatedauthor: typing.Optional[typing.List[ScienceCitationTranslatedAuthor]] = None
    unioncatalog: typing.Optional[typing.List[ScienceCitationUnionCatalog]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
