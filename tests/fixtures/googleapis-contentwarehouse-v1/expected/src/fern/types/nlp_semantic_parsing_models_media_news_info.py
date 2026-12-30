

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_timestamp import AssistantApiTimestamp
from .nlp_semantic_parsing_models_media_news_info_news_content_type import (
    NlpSemanticParsingModelsMediaNewsInfoNewsContentType,
)


class NlpSemanticParsingModelsMediaNewsInfo(UniversalBaseModel):
    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The docid of the news result from News360 backend.
    """

    news_content_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaNewsInfoNewsContentType],
        FieldMetadata(alias="newsContentType"),
        pydantic.Field(alias="newsContentType", description="Indicates how the type of the news result."),
    ] = None
    """
    Indicates how the type of the news result.
    """

    publication_time: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="publicationTime"),
        pydantic.Field(alias="publicationTime", description="Publication time of the news, in seconds (unix epoch)."),
    ] = None
    """
    Publication time of the news, in seconds (unix epoch).
    """

    publisher: typing.Optional[str] = pydantic.Field(default=None)
    """
    The publisher of the news.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
