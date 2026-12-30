

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_phrase import NlpSaftPhrase


class NlpSaftConstituencyNode(UniversalBaseModel):
    """
    Constituency parse tree node with tokens as the leaf nodes.
    """

    child: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    An arbitrary number of children, ordered from left to right; empty for preterminals. Represented via indices into Document.constituency_node.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The label of the current node.
    """

    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    A phrase that contains information about the span and the (optional) head token. For terminal nodes the head of the phrase holds the word.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
