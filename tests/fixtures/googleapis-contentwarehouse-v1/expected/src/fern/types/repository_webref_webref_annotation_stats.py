

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_annotation_stats_per_type import RepositoryWebrefAnnotationStatsPerType
from .repository_webref_ngram_context import RepositoryWebrefNgramContext


class RepositoryWebrefWebrefAnnotationStats(UniversalBaseModel):
    """
    Detailed statistics about the annotations in the document. Contains, for example, the number of ranges with name matches, the number of entities matched, and the number of entities with mentions. This information can be used to tune some WebRef-internal scoring functions based on existing annotations (e.g., document-length normalization in global link support). Next available tag: 10.
    """

    doc_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="docWeight"),
        pydantic.Field(
            alias="docWeight",
            description="The relative weight of the document, used when aggregating information from multiple documents.",
        ),
    ] = None
    """
    The relative weight of the document, used when aggregating information from multiple documents.
    """

    ngram_context: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefNgramContext]],
        FieldMetadata(alias="ngramContext"),
        pydantic.Field(
            alias="ngramContext",
            description="Extracted n-grams context scores (in cdoc language, weighted by doc_weight) output if webref_populate_annotation_ngrams is enabled.",
        ),
    ] = None
    """
    Extracted n-grams context scores (in cdoc language, weighted by doc_weight) output if webref_populate_annotation_ngrams is enabled.
    """

    num_candidates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numCandidates"),
        pydantic.Field(alias="numCandidates", description="The total number of candidates."),
    ] = None
    """
    The total number of candidates.
    """

    num_concepts_with_candidates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numConceptsWithCandidates"),
        pydantic.Field(
            alias="numConceptsWithCandidates", description="The total number of concepts with at least 1 candidate."
        ),
    ] = None
    """
    The total number of concepts with at least 1 candidate.
    """

    num_concepts_with_mentions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numConceptsWithMentions"),
        pydantic.Field(
            alias="numConceptsWithMentions", description="The total number of concepts with at least 1 mention."
        ),
    ] = None
    """
    The total number of concepts with at least 1 mention.
    """

    num_ranges_with_candidates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numRangesWithCandidates"),
        pydantic.Field(
            alias="numRangesWithCandidates",
            description="The total number of RangeData objects with at least one candidate.",
        ),
    ] = None
    """
    The total number of RangeData objects with at least one candidate.
    """

    stats_per_type: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefAnnotationStatsPerType]],
        FieldMetadata(alias="statsPerType"),
        pydantic.Field(alias="statsPerType", description="Statistics for each token type."),
    ] = None
    """
    Statistics for each token type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
