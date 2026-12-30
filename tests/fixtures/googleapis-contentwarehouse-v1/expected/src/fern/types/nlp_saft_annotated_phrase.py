

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_phrase import NlpSaftPhrase
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftAnnotatedPhrase(UniversalBaseModel):
    """
    Representation of a phrase in the document with a particular annotation. Provides the ability to annotate arbitrary spans in the document. This is intended for representing spans that SAFT does NOT consider to be mentions of entities within a SAFT document.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Annotation for this phrase.
    """

    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    Contains start and end pointers to the token array for this span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
