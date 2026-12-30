

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .research_science_search_catalog import ResearchScienceSearchCatalog
from .research_science_search_citation import ResearchScienceSearchCitation
from .research_science_search_data_download import ResearchScienceSearchDataDownload
from .research_science_search_date import ResearchScienceSearchDate
from .research_science_search_field_of_study_info import ResearchScienceSearchFieldOfStudyInfo
from .research_science_search_license import ResearchScienceSearchLicense
from .research_science_search_location import ResearchScienceSearchLocation
from .research_science_search_organization import ResearchScienceSearchOrganization
from .research_science_search_reconciled_metadata_denylist_status_item import (
    ResearchScienceSearchReconciledMetadataDenylistStatusItem,
)
from .research_science_search_reconciled_metadata_is_accessible_for_free import (
    ResearchScienceSearchReconciledMetadataIsAccessibleForFree,
)
from .research_science_search_reconciled_metadata_metadata_type import (
    ResearchScienceSearchReconciledMetadataMetadataType,
)
from .research_science_search_replica import ResearchScienceSearchReplica
from .research_science_search_scholarly_article import ResearchScienceSearchScholarlyArticle
from .research_science_search_source_url_docjoin_info import ResearchScienceSearchSourceUrlDocjoinInfo
from .research_science_search_version_cluster_info import ResearchScienceSearchVersionClusterInfo


class ResearchScienceSearchReconciledMetadata(UniversalBaseModel):
    """
    A proto for storing inferred and reconciled metadata for Science Search. Next available tag: 74
    """

    alternate_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="alternateName"),
        pydantic.Field(alias="alternateName", description="Alternate names and acronyms for the dataset."),
    ] = None
    """
    Alternate names and acronyms for the dataset.
    """

    author_list: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorList"),
        pydantic.Field(
            alias="authorList",
            description='A string representation of the authors of the dataset, collected from author and creator in raw metadata. The exact format (e.g., comma-separated, etc.) is up to the extender that populates this field. The assumption is that this string may appear in the UI "as is".',
        ),
    ] = None
    """
    A string representation of the authors of the dataset, collected from author and creator in raw metadata. The exact format (e.g., comma-separated, etc.) is up to the extender that populates this field. The assumption is that this string may appear in the UI "as is".
    """

    basic_fields_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="basicFieldsHash"),
        pydantic.Field(
            alias="basicFieldsHash",
            description="A hash of the fields copied by BasicMetadataExtender and the importers. See cs/research/science_search/backend/extender/basic_metadata_extender.h for the list of fields.",
        ),
    ] = None
    """
    A hash of the fields copied by BasicMetadataExtender and the importers. See cs/research/science_search/backend/extender/basic_metadata_extender.h for the list of fields.
    """

    catalog: typing.Optional[ResearchScienceSearchCatalog] = pydantic.Field(default=None)
    """
    Catalog that this dataset is a part of.
    """

    compact_identifier: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="compactIdentifier"),
        pydantic.Field(
            alias="compactIdentifier",
            description='Compact Identifiers (for example "RRID:SCR_002088") that can be resolved by Identifiers.org or N2T.net meta-resolvers.',
        ),
    ] = None
    """
    Compact Identifiers (for example "RRID:SCR_002088") that can be resolved by Identifiers.org or N2T.net meta-resolvers.
    """

    compact_identifier_from_citation: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="compactIdentifierFromCitation"),
        pydantic.Field(
            alias="compactIdentifierFromCitation",
            description="Compact Identifier(s) extracted from the citation field. Like in the case of DOI(s) those identify the articles related to the dataset rather than the dataset itself.",
        ),
    ] = None
    """
    Compact Identifier(s) extracted from the citation field. Like in the case of DOI(s) those identify the articles related to the dataset rather than the dataset itself.
    """

    coverage_end_date: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDate],
        FieldMetadata(alias="coverageEndDate"),
        pydantic.Field(alias="coverageEndDate"),
    ] = None
    coverage_start_date: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDate],
        FieldMetadata(alias="coverageStartDate"),
        pydantic.Field(
            alias="coverageStartDate",
            description="The start and end date that the dataset covers. If the dataset covers a single timepoint, then start and end dates are the same. Use the ISO 8601 format for dates (e.g., 2006-05-23).",
        ),
    ] = None
    """
    The start and end date that the dataset covers. If the dataset covers a single timepoint, then start and end dates are the same. Use the ISO 8601 format for dates (e.g., 2006-05-23).
    """

    data_download: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchDataDownload]],
        FieldMetadata(alias="dataDownload"),
        pydantic.Field(
            alias="dataDownload",
            description="The dataset in downloadable form. There can be multiple data download entries for different file types.",
        ),
    ] = None
    """
    The dataset in downloadable form. There can be multiple data download entries for different file types.
    """

    dataset_classification_fields_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="datasetClassificationFieldsHash"),
        pydantic.Field(
            alias="datasetClassificationFieldsHash",
            description="A hash of the raw metadata fields used by the QualityExtender.",
        ),
    ] = None
    """
    A hash of the raw metadata fields used by the QualityExtender.
    """

    dataset_classification_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="datasetClassificationScore"),
        pydantic.Field(
            alias="datasetClassificationScore",
            description="Probability that the entity is in fact a dataset (in contrast to spam or website labelled as dataset that does not describe a dataset).",
        ),
    ] = None
    """
    Probability that the entity is in fact a dataset (in contrast to spam or website labelled as dataset that does not describe a dataset).
    """

    date_created: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDate],
        FieldMetadata(alias="dateCreated"),
        pydantic.Field(alias="dateCreated", description="The date when the dataset was created."),
    ] = None
    """
    The date when the dataset was created.
    """

    date_modified: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDate],
        FieldMetadata(alias="dateModified"),
        pydantic.Field(alias="dateModified", description="The date when the dataset was modified."),
    ] = None
    """
    The date when the dataset was modified.
    """

    date_published: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDate],
        FieldMetadata(alias="datePublished"),
        pydantic.Field(alias="datePublished", description="The date when the dataset was published."),
    ] = None
    """
    The date when the dataset was published.
    """

    date_updated: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDate],
        FieldMetadata(alias="dateUpdated"),
        pydantic.Field(
            alias="dateUpdated", description="Most recent of the three dates (published, created, modified)"
        ),
    ] = None
    """
    Most recent of the three dates (published, created, modified)
    """

    denylist_status: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchReconciledMetadataDenylistStatusItem]],
        FieldMetadata(alias="denylistStatus"),
        pydantic.Field(alias="denylistStatus"),
    ] = None
    description: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Description of the dataset.
    """

    description_in_html: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="descriptionInHtml"),
        pydantic.Field(alias="descriptionInHtml", description="Description of the dataset converted to HTML."),
    ] = None
    """
    Description of the dataset converted to HTML.
    """

    doi: typing.Optional[str] = pydantic.Field(default=None)
    """
    The DOI for the dataset. We assume that there is only one.
    """

    doi_from_citation: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="doiFromCitation"),
        pydantic.Field(
            alias="doiFromCitation",
            description='DOI(s) extracted from the citation field. In contrast to the "doi" field these DOIs identify the articles related to the dataset rather than the dataset itself.',
        ),
    ] = None
    """
    DOI(s) extracted from the citation field. In contrast to the "doi" field these DOIs identify the articles related to the dataset rather than the dataset itself.
    """

    field_of_study: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchFieldOfStudyInfo]],
        FieldMetadata(alias="fieldOfStudy"),
        pydantic.Field(
            alias="fieldOfStudy",
            description="Field of study: a general, high-level classification of the dataset. This is only populated during indexing time and it is only populated if the classification_source is KNOWLEDGE_GRAPH or it's above inference threshold.",
        ),
    ] = None
    """
    Field of study: a general, high-level classification of the dataset. This is only populated during indexing time and it is only populated if the classification_source is KNOWLEDGE_GRAPH or it's above inference threshold.
    """

    fingerprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    The fingerprint of basic fields from DatasetMetadata, including: - name - description DEPRECATED
    """

    funder: typing.Optional[typing.List[ResearchScienceSearchOrganization]] = pydantic.Field(default=None)
    """
    Funder of the dataset.
    """

    has_croissant_format: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCroissantFormat"),
        pydantic.Field(
            alias="hasCroissantFormat",
            description="Indicates if the dataset has croissant format (https://github.com/mlcommons/croissant).",
        ),
    ] = None
    """
    Indicates if the dataset has croissant format (https://github.com/mlcommons/croissant).
    """

    has_table_summaries: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasTableSummaries"),
        pydantic.Field(
            alias="hasTableSummaries",
            description="Indicates if the dataset has table summaries. This field is only populated during indexing time.",
        ),
    ] = None
    """
    Indicates if the dataset has table summaries. This field is only populated during indexing time.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique id for the dataset. For the data from Spore, this is the spore id, such as, for example "http://accession.nodc.noaa.gov/8500223#__sid=js0" REQUIRED
    """

    identifier_from_source: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="identifierFromSource"),
        pydantic.Field(alias="identifierFromSource", description="An identifier as provided by the dataset itself."),
    ] = None
    """
    An identifier as provided by the dataset itself.
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="imageUrl"),
        pydantic.Field(
            alias="imageUrl", description="The image urls provided by the dataset (e.g., for thumbnail images)."
        ),
    ] = None
    """
    The image urls provided by the dataset (e.g., for thumbnail images).
    """

    index_in_cluster: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexInCluster"),
        pydantic.Field(alias="indexInCluster", description="Index of this dataset in its cluster of replicas."),
    ] = None
    """
    Index of this dataset in its cluster of replicas.
    """

    is_accessible_for_free: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchReconciledMetadataIsAccessibleForFree],
        FieldMetadata(alias="isAccessibleForFree"),
        pydantic.Field(
            alias="isAccessibleForFree",
            description="Indicates if the dataset is available for free or behind a paywal http://schema.org/isAccessibleForFree",
        ),
    ] = None
    """
    Indicates if the dataset is available for free or behind a paywal http://schema.org/isAccessibleForFree
    """

    is_based_on: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="isBasedOn"),
        pydantic.Field(
            alias="isBasedOn",
            description="A resource (most likely another dataset) from which this dataset is derived or from which it is a modification or adaption. http://schema.org/isBasedOn",
        ),
    ] = None
    """
    A resource (most likely another dataset) from which this dataset is derived or from which it is a modification or adaption. http://schema.org/isBasedOn
    """

    is_inferred: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInferred"),
        pydantic.Field(
            alias="isInferred",
            description="Indicates whether the metadata was inferred using an ML model rather than from the schema.org fields. Use optional so that explicitly setting to false will ensure the value is passed along to the KG instead of being indistinguisable from being unset and thus not set in the KG. This field was originally non-optional; changing to optional is backwards compatible, but protos created prior to being optional won't have has_is_inferred() (go/proto-proposals/proto3-presence#wire-format-semantic-changes).",
        ),
    ] = None
    """
    Indicates whether the metadata was inferred using an ML model rather than from the schema.org fields. Use optional so that explicitly setting to false will ensure the value is passed along to the KG instead of being indistinguisable from being unset and thus not set in the KG. This field was originally non-optional; changing to optional is backwards compatible, but protos created prior to being optional won't have has_is_inferred() (go/proto-proposals/proto3-presence#wire-format-semantic-changes).
    """

    keyword: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Keywords describing the dataset.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="The 2-letter language code for the source page for the dataset. Same as the language code in source_url_docjoin_info. Populated only when generating output for indexing.",
        ),
    ] = None
    """
    The 2-letter language code for the source page for the dataset. Same as the language code in source_url_docjoin_info. Populated only when generating output for indexing.
    """

    license: typing.Optional[typing.List[ResearchScienceSearchLicense]] = pydantic.Field(default=None)
    """
    License for the dataset.
    """

    license_deprecated: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="licenseDeprecated"),
        pydantic.Field(alias="licenseDeprecated", description="License for the dataset. DEPRECATED"),
    ] = None
    """
    License for the dataset. DEPRECATED
    """

    location_reconciled_for_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="locationReconciledForName"),
        pydantic.Field(
            alias="locationReconciledForName",
            description="Indicates if the location has been reconciled for the dataset name. This is used by LocationExtender to avoid re-annotating the dataset name.",
        ),
    ] = None
    """
    Indicates if the location has been reconciled for the dataset name. This is used by LocationExtender to avoid re-annotating the dataset name.
    """

    measurement_technique: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="measurementTechnique"),
        pydantic.Field(
            alias="measurementTechnique",
            description="A technique or technology used in a Dataset corresponding to the method used for measuring the corresponding variable(s) (described using variableMeasured). http://schema.org/measurementTechnique",
        ),
    ] = None
    """
    A technique or technology used in a Dataset corresponding to the method used for measuring the corresponding variable(s) (described using variableMeasured). http://schema.org/measurementTechnique
    """

    mentioned_urls: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="mentionedUrls"),
        pydantic.Field(alias="mentionedUrls", description="Mentioned URLs in the description."),
    ] = None
    """
    Mentioned URLs in the description.
    """

    metadata_type: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchReconciledMetadataMetadataType],
        FieldMetadata(alias="metadataType"),
        pydantic.Field(alias="metadataType"),
    ] = None
    name: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The names of the dataset.
    """

    number_of_datasets_at_source_url: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfDatasetsAtSourceUrl"),
        pydantic.Field(
            alias="numberOfDatasetsAtSourceUrl",
            description="The number of datasets at the same source url as this dataset.",
        ),
    ] = None
    """
    The number of datasets at the same source url as this dataset.
    """

    number_of_scholar_citations: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfScholarCitations"),
        pydantic.Field(
            alias="numberOfScholarCitations", description="The number of articles that reference this dataset."
        ),
    ] = None
    """
    The number of articles that reference this dataset.
    """

    publication: typing.Optional[typing.List[ResearchScienceSearchCitation]] = None
    related_article_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="relatedArticleUrl"),
        pydantic.Field(
            alias="relatedArticleUrl", description="The url for the article that (likely) describes this dataset."
        ),
    ] = None
    """
    The url for the article that (likely) describes this dataset.
    """

    replica: typing.Optional[typing.List[ResearchScienceSearchReplica]] = pydantic.Field(default=None)
    """
    The info of replicas of this dataset.
    """

    same_as: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="sameAs"),
        pydantic.Field(alias="sameAs", description="Ids for other instances (not different versions) of this dataset."),
    ] = None
    """
    Ids for other instances (not different versions) of this dataset.
    """

    scholar_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scholarQuery"),
        pydantic.Field(
            alias="scholarQuery",
            description="Query string to send to Scholar to obtain the best approximation of citations to the dataset.",
        ),
    ] = None
    """
    Query string to send to Scholar to obtain the best approximation of citations to the dataset.
    """

    scholarly_article: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchScholarlyArticle],
        FieldMetadata(alias="scholarlyArticle"),
        pydantic.Field(
            alias="scholarlyArticle",
            description="For tables and figures, contains all of the metadata for a scholarly article that was the source of this table or figure. This field is populated only if metadata_type is 'TABLE' or 'FIGURE'.",
        ),
    ] = None
    """
    For tables and figures, contains all of the metadata for a scholarly article that was the source of this table or figure. This field is populated only if metadata_type is 'TABLE' or 'FIGURE'.
    """

    source_organization: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchOrganization]],
        FieldMetadata(alias="sourceOrganization"),
        pydantic.Field(
            alias="sourceOrganization",
            description="Source of the dataset: unifies provider, creator, author, publisher etc.",
        ),
    ] = None
    """
    Source of the dataset: unifies provider, creator, author, publisher etc.
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(alias="sourceUrl", description="Source url from which we gathered the metadata"),
    ] = None
    """
    Source url from which we gathered the metadata
    """

    source_url_docjoin_info: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchSourceUrlDocjoinInfo],
        FieldMetadata(alias="sourceUrlDocjoinInfo"),
        pydantic.Field(
            alias="sourceUrlDocjoinInfo",
            description="All the information extracted from docjoin, for the source_url of this dataset, aka DatasetMetadata.source_url.",
        ),
    ] = None
    """
    All the information extracted from docjoin, for the source_url of this dataset, aka DatasetMetadata.source_url.
    """

    spatial_coverage: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchLocation]],
        FieldMetadata(alias="spatialCoverage"),
        pydantic.Field(
            alias="spatialCoverage",
            description="Locations that describe spatial coverage of the data. If the data covers multiple locations then each value corresponds to one such location, describing its coordinates, mid, etc.",
        ),
    ] = None
    """
    Locations that describe spatial coverage of the data. If the data covers multiple locations then each value corresponds to one such location, describing its coordinates, mid, etc.
    """

    top_salient_term_label: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="topSalientTermLabel"),
        pydantic.Field(
            alias="topSalientTermLabel", description="Top salient term labels that describe the dataset document body."
        ),
    ] = None
    """
    Top salient term labels that describe the dataset document body.
    """

    url: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    urls for the dataset, including doi.
    """

    variable: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Variables that the data in the dataset captures (e.g., pressure, salinity, temperature). For now, these are just strings.
    """

    version_cluster_info: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchVersionClusterInfo],
        FieldMetadata(alias="versionClusterInfo"),
        pydantic.Field(
            alias="versionClusterInfo",
            description="Information on the version cluster that the dataset is a part of. This field is populated during the indexing time; the field is populated only if the dataset is part of a version cluster.",
        ),
    ] = None
    """
    Information on the version cluster that the dataset is a part of. This field is populated during the indexing time; the field is populated only if the dataset is part of a version cluster.
    """

    version_embedding_fields_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionEmbeddingFieldsHash"),
        pydantic.Field(
            alias="versionEmbeddingFieldsHash",
            description="A hash of the raw metadata fields used by the VersionEmbeddingExtender.",
        ),
    ] = None
    """
    A hash of the raw metadata fields used by the VersionEmbeddingExtender.
    """

    version_embedding_vector: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="versionEmbeddingVector"),
        pydantic.Field(
            alias="versionEmbeddingVector",
            description="An embedding for the dataset to be used by the VersionAggregator.",
        ),
    ] = None
    """
    An embedding for the dataset to be used by the VersionAggregator.
    """

    versions_simhash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionsSimhash"),
        pydantic.Field(
            alias="versionsSimhash",
            description="A simhash value of the fields used for identifying versions of a dataset. This will be used by the VersionClusterInfoWriter.",
        ),
    ] = None
    """
    A simhash value of the fields used for identifying versions of a dataset. This will be used by the VersionClusterInfoWriter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ResearchScienceSearchReconciledMetadata)
