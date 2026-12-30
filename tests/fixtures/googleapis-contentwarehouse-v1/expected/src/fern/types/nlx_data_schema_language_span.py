

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .multiscale_pointer_index import MultiscalePointerIndex
from .multiscale_pointer_span import MultiscalePointerSpan


class NlxDataSchemaLanguageSpan(UniversalBaseModel):
    """
    A span of text that is written using a specified language (or languages). language_spans do not need to cover all of the characters in a text -- in particular, some pieces of text may not use any language. Depending on the model used to generate them, multilingual text can be encoded using overlapping or non- overlapping language_spans; and using one or multiple language_codes per language_span.
    """

    bytes: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The bytes in this span.
    """

    characters: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The characters in this span.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this span.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode", description="A set of BCP-47 codes indicating the language(s) of this span of text."
        ),
    ] = None
    """
    A set of BCP-47 codes indicating the language(s) of this span of text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
