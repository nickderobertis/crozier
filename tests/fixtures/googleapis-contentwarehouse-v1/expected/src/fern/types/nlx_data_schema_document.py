

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .multiscale_pointer_index import MultiscalePointerIndex
from .multiscale_pointer_span import MultiscalePointerSpan


class NlxDataSchemaDocument(UniversalBaseModel):
    """
    A single document.
    """

    author: typing.Optional[typing.List[MultiscalePointerIndex]] = pydantic.Field(default=None)
    """
    The author(s) of this document.
    """

    bytes: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The bytes in this document.
    """

    characters: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The characters in this document.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The identifier of this document.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode", description="A set of BCP-47 codes indicating the language(s) of this document."
        ),
    ] = None
    """
    A set of BCP-47 codes indicating the language(s) of this document.
    """

    language_spans: typing_extensions.Annotated[
        typing.Optional[MultiscalePointerSpan],
        FieldMetadata(alias="languageSpans"),
        pydantic.Field(alias="languageSpans", description="The language spans in this document."),
    ] = None
    """
    The language spans in this document.
    """

    mentions: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The mentions in this document.
    """

    paragraphs: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The paragraphs in this document.
    """

    sentences: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The sentences in this document.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of this document. Must contain valid UTF-8.
    """

    tokens: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The tokens in this document.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of this document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
