

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats
from .video_content_search_span_dolphin_scores import VideoContentSearchSpanDolphinScores


class VideoContentSearchDescriptionSpanInfo(UniversalBaseModel):
    """
    Metadata about the span when the anchor source is description span.
    """

    context_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contextTokenCount"),
        pydantic.Field(
            alias="contextTokenCount",
            description="The number of tokens in the context (sentence) where the description span is extracted from.",
        ),
    ] = None
    """
    The number of tokens in the context (sentence) where the description span is extracted from.
    """

    dolphin_scores: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchSpanDolphinScores],
        FieldMetadata(alias="dolphinScores"),
        pydantic.Field(
            alias="dolphinScores",
            description="The inference result from the Dolphin span model if the anchor's source is description span.",
        ),
    ] = None
    """
    The inference result from the Dolphin span model if the anchor's source is description span.
    """

    span_dolphin_score_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="spanDolphinScoreStats"),
        pydantic.Field(
            alias="spanDolphinScoreStats",
            description="A summary of the Dolphin span token scores for the selected candidate. Currently, dolphin_scores in DescriptionSpanInfo would only contain a single span candidate so this field is essentially the copy of the score_stats for that span candidate.",
        ),
    ] = None
    """
    A summary of the Dolphin span token scores for the selected candidate. Currently, dolphin_scores in DescriptionSpanInfo would only contain a single span candidate so this field is essentially the copy of the score_stats for that span candidate.
    """

    span_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="spanTokenCount"),
        pydantic.Field(
            alias="spanTokenCount",
            description="The number of tokens in the description span. The description span is formed from non-contiguous segment spans of a sentence (context), where each segment span's score satifsies the min span thresholds.",
        ),
    ] = None
    """
    The number of tokens in the description span. The description span is formed from non-contiguous segment spans of a sentence (context), where each segment span's score satifsies the min span thresholds.
    """

    span_token_count_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spanTokenCountRatio"),
        pydantic.Field(alias="spanTokenCountRatio", description="The ratio of span_token_count / context_token_count."),
    ] = None
    """
    The ratio of span_token_count / context_token_count.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
