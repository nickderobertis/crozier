

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RagChunkPageSpan(UniversalBaseModel):
    """
    Represents where the chunk starts and ends in the document.

    This data type is not supported in Gemini API.
    """

    first_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstPage"),
        pydantic.Field(alias="firstPage", description="Page where chunk starts in the document. Inclusive. 1-indexed."),
    ] = None
    """
    Page where chunk starts in the document. Inclusive. 1-indexed.
    """

    last_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastPage"),
        pydantic.Field(alias="lastPage", description="Page where chunk ends in the document. Inclusive. 1-indexed."),
    ] = None
    """
    Page where chunk ends in the document. Inclusive. 1-indexed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
