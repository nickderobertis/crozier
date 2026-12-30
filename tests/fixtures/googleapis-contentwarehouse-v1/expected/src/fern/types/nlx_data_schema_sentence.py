

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multiscale_pointer_index import MultiscalePointerIndex
from .multiscale_pointer_span import MultiscalePointerSpan


class NlxDataSchemaSentence(UniversalBaseModel):
    """
    A single sentence or utterance.
    """

    bytes: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The bytes in this sentence.
    """

    characters: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The characters in this sentence.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this sentence.
    """

    paragraph: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The paragraph that contains this sentence.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of this sentence. Must contain valid UTF-8.
    """

    tokens: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The tokens in this sentence.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
