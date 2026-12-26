

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sort_by_ranking_score import SortByRankingScore
from .threshold_with_fallback import ThresholdWithFallback


class QueryOptionConfigElement(UniversalBaseModel):
    """
    Deserialization for nested objects of DefaultQueryOptions.QueryOptions array in appsettings
    """

    context_match: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contextMatch"), pydantic.Field(alias="contextMatch")
    ] = None
    is_multiplicative_search_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMultiplicativeSearchEnabled"),
        pydantic.Field(alias="isMultiplicativeSearchEnabled"),
    ] = None
    sort_by_ranking_score: typing_extensions.Annotated[
        typing.Optional[SortByRankingScore],
        FieldMetadata(alias="sortByRankingScore"),
        pydantic.Field(alias="sortByRankingScore"),
    ] = None
    asset_analysis_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Optional[ThresholdWithFallback]]],
        FieldMetadata(alias="assetAnalysisScores"),
        pydantic.Field(alias="assetAnalysisScores"),
    ] = None
    asset_stats: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Optional[ThresholdWithFallback]]],
        FieldMetadata(alias="assetStats"),
        pydantic.Field(alias="assetStats"),
    ] = None
    exclude_moderated_assets: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="excludeModeratedAssets"),
        pydantic.Field(alias="excludeModeratedAssets"),
    ] = None
    include_only_valid_creators: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeOnlyValidCreators"),
        pydantic.Field(alias="includeOnlyValidCreators"),
    ] = None
    filter_for_visible_assets: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="filterForVisibleAssets"),
        pydantic.Field(alias="filterForVisibleAssets"),
    ] = None
    include_human_evaluation_verified_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeHumanEvaluationVerifiedOnly"),
        pydantic.Field(alias="includeHumanEvaluationVerifiedOnly"),
    ] = None
    filter_out_human_evaluation_verified_malicious: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="filterOutHumanEvaluationVerifiedMalicious"),
        pydantic.Field(alias="filterOutHumanEvaluationVerifiedMalicious"),
    ] = None
    filter_out_low_quality_thumbnails: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="filterOutLowQualityThumbnails"),
        pydantic.Field(alias="filterOutLowQualityThumbnails"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
