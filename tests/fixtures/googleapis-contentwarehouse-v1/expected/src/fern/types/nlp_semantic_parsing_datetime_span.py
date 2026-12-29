

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingDatetimeSpan(UniversalBaseModel):
    """
    The byte offset and text of a span.
    """

    num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numBytes"), pydantic.Field(alias="numBytes")
    ] = None
    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(alias="startByte", description="0-based start byte offset of the span."),
    ] = None
    """
    0-based start byte offset of the span.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of the span: a substring of ParserInput's canonical_input.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
