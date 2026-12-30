

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsShoppingAssistantProductClassification(UniversalBaseModel):
    """
    Whether the product being described fits into specific categories (e.g., "video games").
    """

    book_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bookConfidence"),
        pydantic.Field(
            alias="bookConfidence",
            description="TODO(ppoudyal) Expand confidence to cases where the product phrase might be a book/movie/video_game but isn't just a title The score (between 0 - 1) measuring the confidence that product",
        ),
    ] = None
    """
    TODO(ppoudyal) Expand confidence to cases where the product phrase might be a book/movie/video_game but isn't just a title The score (between 0 - 1) measuring the confidence that product
    """

    is_video_game: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVideoGame"),
        pydantic.Field(
            alias="isVideoGame",
            description="TODO(ppoudyal) Deprecate is_video_game once the score covers all cases covered by $VideoGameProductPhrase The product phrase contains a video game title.",
        ),
    ] = None
    """
    TODO(ppoudyal) Deprecate is_video_game once the score covers all cases covered by $VideoGameProductPhrase The product phrase contains a video game title.
    """

    movie_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="movieConfidence"),
        pydantic.Field(
            alias="movieConfidence",
            description="phrase mentions a book title The score (between 0 - 1) measuring the confidence that product",
        ),
    ] = None
    """
    phrase mentions a book title The score (between 0 - 1) measuring the confidence that product
    """

    video_game_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoGameConfidence"),
        pydantic.Field(
            alias="videoGameConfidence",
            description="phrase mentions a movie title The score (between 0 - 1) measuring the confidence that product",
        ),
    ] = None
    """
    phrase mentions a movie title The score (between 0 - 1) measuring the confidence that product
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
