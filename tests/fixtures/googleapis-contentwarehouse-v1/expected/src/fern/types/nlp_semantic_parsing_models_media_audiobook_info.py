

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaAudiobookInfo(UniversalBaseModel):
    """
    Metadata for an audiobook.
    """

    audiobook_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audiobookMid"),
        pydantic.Field(alias="audiobookMid", description="The MID of the audiobook entity (/book/book_edition)."),
    ] = None
    """
    The MID of the audiobook entity (/book/book_edition).
    """

    authors: typing.Optional[typing.List[str]] = None
    book_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bookMid"),
        pydantic.Field(
            alias="bookMid",
            description="The MID of the book entity (/book/book) which this audiobook is associated with.",
        ),
    ] = None
    """
    The MID of the book entity (/book/book) which this audiobook is associated with.
    """

    narrators: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
