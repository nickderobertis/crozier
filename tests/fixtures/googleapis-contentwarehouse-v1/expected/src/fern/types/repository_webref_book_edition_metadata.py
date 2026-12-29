

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefBookEditionMetadata(UniversalBaseModel):
    """
    Book editions metadata for a book entity. This metadata is a pair of "/book/book_edition" mid and its ISBN number.
    """

    book_edition_isbn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bookEditionIsbn"),
        pydantic.Field(alias="bookEditionIsbn", description="Use varint encoding to save space."),
    ] = None
    """
    Use varint encoding to save space.
    """

    book_edition_mid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookEditionMid"), pydantic.Field(alias="bookEditionMid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
