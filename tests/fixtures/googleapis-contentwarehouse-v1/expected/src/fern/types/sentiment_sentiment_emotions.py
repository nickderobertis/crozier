

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SentimentSentimentEmotions(UniversalBaseModel):
    """
    Basic emotions. NEXT ID: 7
    """

    anger: typing.Optional[int] = None
    disgust: typing.Optional[int] = None
    fear: typing.Optional[int] = None
    happiness: typing.Optional[int] = None
    sadness: typing.Optional[int] = None
    surprise: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
