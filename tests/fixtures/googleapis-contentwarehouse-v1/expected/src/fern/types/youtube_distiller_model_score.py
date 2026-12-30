

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_distiller_model_score_classifier import YoutubeDistillerModelScoreClassifier
from .youtube_distiller_model_score_model import YoutubeDistillerModelScoreModel


class YoutubeDistillerModelScore(UniversalBaseModel):
    """
    Next available ID: 4
    """

    classifier: typing.Optional[YoutubeDistillerModelScoreClassifier] = pydantic.Field(default=None)
    """
    The classifier trained with tensor flow.
    """

    model: typing.Optional[YoutubeDistillerModelScoreModel] = pydantic.Field(default=None)
    """
    The model trained with dist belief [going to be deprecated].
    """

    score: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
