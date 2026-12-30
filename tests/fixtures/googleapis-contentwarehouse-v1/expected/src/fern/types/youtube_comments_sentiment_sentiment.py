

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_comments_sentiment_sentiment_entity_sentiment_annotation import (
    YoutubeCommentsSentimentSentimentEntitySentimentAnnotation,
)


class YoutubeCommentsSentimentSentiment(UniversalBaseModel):
    """
    Sentiment information extracted from the annotated content by Goldmine. This mirrors nlp_sentiment.SentimentAnnotation. Next tag: 5.
    """

    entity_sentiment: typing_extensions.Annotated[
        typing.Optional[typing.List[YoutubeCommentsSentimentSentimentEntitySentimentAnnotation]],
        FieldMetadata(alias="entitySentiment"),
        pydantic.Field(alias="entitySentiment"),
    ] = None
    magnitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total magnitude of the sentiment. A positive number representing the total intensity of sentiment regardless of positive vs negative polarity.
    """

    polarity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Polarity of the sentiment. Value is between -1.0 and 1.0 inclusive, with larger numbers representing more positive sentiment and negative numbers representing negative sentiment.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The average score over sentences. This combines the polarity and magnitude signals into one value. Bounded between -1.0 and 1.0.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
