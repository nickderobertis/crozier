

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_annotator_checkpoint_fprint import RepositoryWebrefAnnotatorCheckpointFprint
from .repository_webref_category_annotation import RepositoryWebrefCategoryAnnotation
from .repository_webref_range_annotations import RepositoryWebrefRangeAnnotations
from .repository_webref_semantic_date_range import RepositoryWebrefSemanticDateRange
from .repository_webref_triple_annotations import RepositoryWebrefTripleAnnotations
from .repository_webref_webref_annotation_stats import RepositoryWebrefWebrefAnnotationStats
from .repository_webref_webref_document_info import RepositoryWebrefWebrefDocumentInfo
from .repository_webref_webref_entity import RepositoryWebrefWebrefEntity
from .repository_webref_webref_status import RepositoryWebrefWebrefStatus


class RepositoryWebrefWebrefEntities(UniversalBaseModel):
    """
    Represents a collection of entities returned by the WebRef service. Next available tag: 14.
    """

    annotation_stats: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefAnnotationStats],
        FieldMetadata(alias="annotationStats"),
        pydantic.Field(
            alias="annotationStats",
            description="Detailed annotation statistics that can, e.g., be used to tune the WebRef scoring logic based on existing (Model-0) annotations.",
        ),
    ] = None
    """
    Detailed annotation statistics that can, e.g., be used to tune the WebRef scoring logic based on existing (Model-0) annotations.
    """

    annotator_checkpoint_fingerprints: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefAnnotatorCheckpointFprint]],
        FieldMetadata(alias="annotatorCheckpointFingerprints"),
        pydantic.Field(
            alias="annotatorCheckpointFingerprints",
            description="Fingerprints checkpointing annotator stages, can be used to track the source of diffs.",
        ),
    ] = None
    """
    Fingerprints checkpointing annotator stages, can be used to track the source of diffs.
    """

    category: typing.Optional[typing.List[RepositoryWebrefCategoryAnnotation]] = pydantic.Field(default=None)
    """
    Categories of the document or query. This replaces the category_score found under EntityAnnotations.
    """

    date_range: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefSemanticDateRange]],
        FieldMetadata(alias="dateRange"),
        pydantic.Field(
            alias="dateRange",
            description="Dates ranges that are most relevant to the document. E.g. on a document about Dune the 2021 movie, this might hold the release date of that movie.",
        ),
    ] = None
    """
    Dates ranges that are most relevant to the document. E.g. on a document about Dune the 2021 movie, this might hold the release date of that movie.
    """

    document_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefDocumentInfo],
        FieldMetadata(alias="documentInfo"),
        pydantic.Field(
            alias="documentInfo",
            description="Information that applies globally to the document. The exclude_field option is for Goldmine AnnotationsFinder to exclude document_info from retrieving annotation entities",
        ),
    ] = None
    """
    Information that applies globally to the document. The exclude_field option is for Goldmine AnnotationsFinder to exclude document_info from retrieving annotation entities
    """

    entity: typing.Optional[typing.List[RepositoryWebrefWebrefEntity]] = pydantic.Field(default=None)
    """
    The annotated entities, with associated confidence scores and metadata. This is the primary output of WebRef/QRef. In case of Webref output, entities are sorted by decreasing topicality score.
    """

    range_annotations: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefRangeAnnotations]],
        FieldMetadata(alias="rangeAnnotations"),
        pydantic.Field(
            alias="rangeAnnotations",
            description="These messages contain non-entity annotations of ranges in the document. This might be used to hold part-of-speech annotations, stopword annotations, and other range based information. The exclude_field option is for Goldmine AnnotationsFinder to exclude ranged_annotations from retrieving annotation entities",
        ),
    ] = None
    """
    These messages contain non-entity annotations of ranges in the document. This might be used to hold part-of-speech annotations, stopword annotations, and other range based information. The exclude_field option is for Goldmine AnnotationsFinder to exclude ranged_annotations from retrieving annotation entities
    """

    status: typing.Optional[RepositoryWebrefWebrefStatus] = pydantic.Field(default=None)
    """
    The status message returned by the annotator. Might not be populated on success.
    """

    stuff: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    A generic container to hold extra result data.
    """

    triple_annotations: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefTripleAnnotations],
        FieldMetadata(alias="tripleAnnotations"),
        pydantic.Field(
            alias="tripleAnnotations",
            description="Triples inferred from the document When the annotator recognizes phrases, lists or tables associated with a property or relationship for an entity it generates triples that encode that information. This generated data is only substantiated by the document vs KG data which has been verified from multiple sources and/or human curators.",
        ),
    ] = None
    """
    Triples inferred from the document When the annotator recognizes phrases, lists or tables associated with a property or relationship for an entity it generates triples that encode that information. This generated data is only substantiated by the document vs KG data which has been verified from multiple sources and/or human curators.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefWebrefEntities)
