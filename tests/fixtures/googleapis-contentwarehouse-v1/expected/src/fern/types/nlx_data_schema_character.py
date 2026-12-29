

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multiscale_pointer_index import MultiscalePointerIndex


class NlxDataSchemaCharacter(UniversalBaseModel):
    """
    A single Unicode character.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this character.
    """

    paragraph: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The paragraph that contains this character.
    """

    sentence: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The sentence that contains this character.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The character itself. Must contain valid UTF-8. Must be exactly one Unicode character.
    """

    token: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The token that contains this character.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
