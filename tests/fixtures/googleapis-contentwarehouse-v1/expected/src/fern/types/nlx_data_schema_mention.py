

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multiscale_pointer_index import MultiscalePointerIndex
from .multiscale_pointer_span import MultiscalePointerSpan


class NlxDataSchemaMention(UniversalBaseModel):
    """
    A mention of an entity. A single entity might be mentioned multiple times.
    """

    bytes: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The bytes in this mention.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this mention.
    """

    entity: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The entity that this mention refers to.
    """

    kind: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mention kind, typically 'referential', 'attributive', or 'modifier'.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The mention text itself. Must contain valid UTF-8.
    """

    tokens: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The token(s) in this mention. This may not be present, or have zero length if representing an implicit mention, as in the prodrop case.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mention type, typically 'named' (for name mentions) or 'nominal'. More types include 'pronominal', 'conjoined' for conjoined mention construction, and 'non-referential' for non-referential pronoun mentions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
