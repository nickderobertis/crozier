

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_annotation_stats_per_type_token_type import RepositoryWebrefAnnotationStatsPerTypeTokenType


class RepositoryWebrefAnnotationStatsPerType(UniversalBaseModel):
    """
    Annotation statistics for each token type. Next available tag: 8.
    """

    avg_open_world: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="avgOpenWorld"),
        pydantic.Field(
            alias="avgOpenWorld",
            description="The average score for the open world for: - all ranges of this segment_type; - all capitalized ranges of this segment_type; - all uncapitalized ranges of this segment_type.",
        ),
    ] = None
    """
    The average score for the open world for: - all ranges of this segment_type; - all capitalized ranges of this segment_type; - all uncapitalized ranges of this segment_type.
    """

    avg_open_world_cap: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgOpenWorldCap"), pydantic.Field(alias="avgOpenWorldCap")
    ] = None
    avg_open_world_uncap: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgOpenWorldUncap"), pydantic.Field(alias="avgOpenWorldUncap")
    ] = None
    num_ranges_with_candidates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numRangesWithCandidates"),
        pydantic.Field(
            alias="numRangesWithCandidates",
            description="The number of ranges with candidates that made it past primary pruning for: - all ranges of this segment_type; - all capitalized ranges of this segment_type; - all uncapitalized ranges of this segment_type.",
        ),
    ] = None
    """
    The number of ranges with candidates that made it past primary pruning for: - all ranges of this segment_type; - all capitalized ranges of this segment_type; - all uncapitalized ranges of this segment_type.
    """

    num_ranges_with_candidates_cap: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numRangesWithCandidatesCap"),
        pydantic.Field(alias="numRangesWithCandidatesCap"),
    ] = None
    num_ranges_with_candidates_uncap: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numRangesWithCandidatesUncap"),
        pydantic.Field(alias="numRangesWithCandidatesUncap"),
    ] = None
    token_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAnnotationStatsPerTypeTokenType],
        FieldMetadata(alias="tokenType"),
        pydantic.Field(alias="tokenType", description="The segment type."),
    ] = None
    """
    The segment type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
