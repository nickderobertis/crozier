

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class YoutubeCommentsSentimentSentimentEntitySentimentAnnotationMentionSentimentAnnotation(UniversalBaseModel):
    """
    A mention level sentiment annotation containing the sentiment values for a single entity mention. // Next tag: 6.
    """

    end_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endToken"),
        pydantic.Field(alias="endToken", description="Token end index in corresponding SAFT document (inclusive)."),
    ] = None
    """
    Token end index in corresponding SAFT document (inclusive).
    """

    magnitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total magnitude of the sentiment.
    """

    polarity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Polarity of the sentiment. See above for detail.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The per mention score between -1.0 and 1.0. Combines the signal from polarity and magnitude values.
    """

    start_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startToken"),
        pydantic.Field(alias="startToken", description="Token start index in corresponding SAFT document."),
    ] = None
    """
    Token start index in corresponding SAFT document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
