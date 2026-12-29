

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class YoutubeCommentsRankingYouTubeCommentTextQualityAnnotation(UniversalBaseModel):
    """
    Text quality scores for a single comment.
    """

    flag_prediction_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="flagPredictionScore"),
        pydantic.Field(alias="flagPredictionScore", description="Score produced by the user flag prediction model."),
    ] = None
    """
    Score produced by the user flag prediction model.
    """

    flag_prediction_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="flagPredictionVersion"),
        pydantic.Field(alias="flagPredictionVersion", description="Version identifier of the flag prediction model."),
    ] = None
    """
    Version identifier of the flag prediction model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
