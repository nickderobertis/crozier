

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BookCitationPerDocData(UniversalBaseModel):
    """
    Per-doc data for the web page about the cited book Approximate size is on average ~10bytes
    """

    book_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bookId"),
        pydantic.Field(alias="bookId", description="the book id for the main citation"),
    ] = None
    """
    the book id for the main citation
    """

    discretized_citation_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discretizedCitationScore"),
        pydantic.Field(
            alias="discretizedCitationScore",
            description="the discretized citation score for the main book. we map the raw score 1.0-20.0 to 0 - 127",
        ),
    ] = None
    """
    the discretized citation score for the main book. we map the raw score 1.0-20.0 to 0 - 127
    """

    previewable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is there a preview or excerpt of the book on this document?
    """

    second_book_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secondBookId"),
        pydantic.Field(
            alias="secondBookId",
            description="book id for the second citation if we can't separate the two top citations (they are too close).",
        ),
    ] = None
    """
    book id for the second citation if we can't separate the two top citations (they are too close).
    """

    second_discretized_citation_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="secondDiscretizedCitationScore"),
        pydantic.Field(
            alias="secondDiscretizedCitationScore", description="the discretized score for the second citation"
        ),
    ] = None
    """
    the discretized score for the second citation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
