

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multiscale_pointer_index import MultiscalePointerIndex
from .multiscale_pointer_span import MultiscalePointerSpan


class NlxDataSchemaParagraph(UniversalBaseModel):
    """
    A single paragraph.
    """

    bytes: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The bytes in this paragraph.
    """

    characters: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The characters in this paragraph.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this paragraph.
    """

    sentences: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The sentences in this paragraph.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of this paragraph. Must contain valid UTF-8.
    """

    tokens: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The tokens in this paragraph.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
