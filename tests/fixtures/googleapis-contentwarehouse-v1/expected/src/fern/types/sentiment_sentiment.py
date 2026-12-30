

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sentiment_sentiment_behaviors import SentimentSentimentBehaviors
from .sentiment_sentiment_emotions import SentimentSentimentEmotions
from .sentiment_sentiment_polarity import SentimentSentimentPolarity


class SentimentSentiment(UniversalBaseModel):
    """
    This proto contains the sentiment and emotions that the user is exhibiting at the time of the query. NEXT ID: 4
    """

    polarity: typing.Optional[SentimentSentimentPolarity] = pydantic.Field(default=None)
    """
    Polarity represents the sentiment towards the subject.
    """

    user_behaviors: typing_extensions.Annotated[
        typing.Optional[SentimentSentimentBehaviors],
        FieldMetadata(alias="userBehaviors"),
        pydantic.Field(alias="userBehaviors"),
    ] = None
    user_emotions: typing_extensions.Annotated[
        typing.Optional[SentimentSentimentEmotions],
        FieldMetadata(alias="userEmotions"),
        pydantic.Field(alias="userEmotions", description="The emotions that the user is feeling."),
    ] = None
    """
    The emotions that the user is feeling.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
