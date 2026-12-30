

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_span_dolphin_scores_span_candidate import VideoContentSearchSpanDolphinScoresSpanCandidate
from .video_content_search_span_dolphin_scores_span_token import VideoContentSearchSpanDolphinScoresSpanToken


class VideoContentSearchSpanDolphinScores(UniversalBaseModel):
    span_candidate: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchSpanDolphinScoresSpanCandidate]],
        FieldMetadata(alias="spanCandidate"),
        pydantic.Field(
            alias="spanCandidate",
            description="The span candidates extracted from the list of span tokens. Each token is added to a span if its score is above a certain threshold.",
        ),
    ] = None
    """
    The span candidates extracted from the list of span tokens. Each token is added to a span if its score is above a certain threshold.
    """

    span_token: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchSpanDolphinScoresSpanToken]],
        FieldMetadata(alias="spanToken"),
        pydantic.Field(alias="spanToken", description="The token-score pairs for the passage."),
    ] = None
    """
    The token-score pairs for the passage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
