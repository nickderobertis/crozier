

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_joiner_type import NlpSemanticParsingLocalJoinerType


class NlpSemanticParsingLocalJoiner(UniversalBaseModel):
    num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numBytes"), pydantic.Field(alias="numBytes")
    ] = None
    num_bytes_for_conversion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numBytesForConversion"),
        pydantic.Field(alias="numBytesForConversion"),
    ] = None
    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(alias="startByte", description="The raw input span corresponding to this joiner."),
    ] = None
    """
    The raw input span corresponding to this joiner.
    """

    start_byte_for_conversion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByteForConversion"),
        pydantic.Field(
            alias="startByteForConversion",
            description="Byte data added for conversion between this proto and IntentQuery in LooseParser. Must not be used for downstream triggering.",
        ),
    ] = None
    """
    Byte data added for conversion between this proto and IntentQuery in LooseParser. Must not be used for downstream triggering.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The original joiner string from the tokenized query. Particularly important if the type is OTHER.
    """

    type: typing.Optional[NlpSemanticParsingLocalJoinerType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
