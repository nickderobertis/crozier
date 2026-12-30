

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchSpanDolphinScoresSpanToken(UniversalBaseModel):
    asr_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="asrConfidence"),
        pydantic.Field(alias="asrConfidence", description="The ASR confidence for the token, if available."),
    ] = None
    """
    The ASR confidence for the token, if available.
    """

    is_sentence_start: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSentenceStart"),
        pydantic.Field(
            alias="isSentenceStart", description="Whether or not this token is the first token in a sentence."
        ),
    ] = None
    """
    Whether or not this token is the first token in a sentence.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score correlated with the probability that the token is part of a span candidate.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The token text.
    """

    time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeMs"),
        pydantic.Field(alias="timeMs", description="The start time of the passage with this token."),
    ] = None
    """
    The start time of the passage with this token.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
