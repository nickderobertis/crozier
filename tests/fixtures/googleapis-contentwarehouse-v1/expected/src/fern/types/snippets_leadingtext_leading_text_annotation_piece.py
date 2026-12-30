

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SnippetsLeadingtextLeadingTextAnnotationPiece(UniversalBaseModel):
    begin: typing.Optional[int] = pydantic.Field(default=None)
    """
    A piece of leading text is text within [begin, end). For example, a document is "ABCDEF". If we want to set leading text as 'CD', the value of begin is byte offset of 'C', the value of end is byte offset of 'E'. end == -1 means to the end of document.
    """

    begin_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="beginText"),
        pydantic.Field(
            alias="beginText",
            description="UTF8 text, for alignment when using reusableinfo. Those text are not available in docjoins.",
        ),
    ] = None
    """
    UTF8 text, for alignment when using reusableinfo. Those text are not available in docjoins.
    """

    end: typing.Optional[int] = None
    end_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endText"), pydantic.Field(alias="endText")
    ] = None
    matched_pattern: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedPattern"),
        pydantic.Field(alias="matchedPattern", description="Matched dom path string for debugging."),
    ] = None
    """
    Matched dom path string for debugging.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
