

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_comments_sentiment_sentiment_entity_sentiment_annotation_mention_sentiment_annotation import (
    YoutubeCommentsSentimentSentimentEntitySentimentAnnotationMentionSentimentAnnotation,
)


class YoutubeCommentsSentimentSentimentEntitySentimentAnnotation(UniversalBaseModel):
    """
    An entity level sentiment annotation containing the sentiment values aggregated over all mentions of an entity. Next tag: 7.
    """

    entity_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityName"),
        pydantic.Field(
            alias="entityName",
            description='The representative entity name. This can be blank for cases when there is no explicit name like "I" or "it". The mentions\' tokens can be used to get more details about each entity.',
        ),
    ] = None
    """
    The representative entity name. This can be blank for cases when there is no explicit name like "I" or "it". The mentions' tokens can be used to get more details about each entity.
    """

    magnitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total magnitude of the sentiment.
    """

    mention_sentiment: typing_extensions.Annotated[
        typing.Optional[
            typing.List[YoutubeCommentsSentimentSentimentEntitySentimentAnnotationMentionSentimentAnnotation]
        ],
        FieldMetadata(alias="mentionSentiment"),
        pydantic.Field(alias="mentionSentiment"),
    ] = None
    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    MID for this entity, if available.
    """

    polarity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Polarity of the sentiment. See above for detail.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The per entity score between -1.0 and 1.0. Combines the signal from polarity and magnitude values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
