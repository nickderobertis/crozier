

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats


class VideoContentSearchSpanDolphinScoresSpanCandidate(UniversalBaseModel):
    asr_confidence_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="asrConfidenceStats"),
        pydantic.Field(
            alias="asrConfidenceStats",
            description="A summary of the token asr_confidence scores that make up the candidate.",
        ),
    ] = None
    """
    A summary of the token asr_confidence scores that make up the candidate.
    """

    score_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="scoreStats"),
        pydantic.Field(alias="scoreStats", description="A summary of the token scores that make up the candidate."),
    ] = None
    """
    A summary of the token scores that make up the candidate.
    """

    source_passage: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourcePassage"),
        pydantic.Field(
            alias="sourcePassage",
            description="The passage text from which this span candidate belongs to. In case of description spans, this field stores the sentence containing the span candidate where the sentence is a subset of the passage used for generating the span candidate.",
        ),
    ] = None
    """
    The passage text from which this span candidate belongs to. In case of description spans, this field stores the sentence containing the span candidate where the sentence is a subset of the passage used for generating the span candidate.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The span candidate text.
    """

    time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeMs"),
        pydantic.Field(alias="timeMs", description="The start time for the span candidate."),
    ] = None
    """
    The start time for the span candidate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
