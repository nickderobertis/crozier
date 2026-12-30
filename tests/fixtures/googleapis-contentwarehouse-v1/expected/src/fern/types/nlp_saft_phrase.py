

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_phrase_facet import NlpSaftPhraseFacet


class NlpSaftPhrase(UniversalBaseModel):
    """
    A document phrase marks a range of tokens in a document as a phrase. The indices are token positions in the document.
    """

    end: typing.Optional[int] = None
    facet: typing.Optional[NlpSaftPhraseFacet] = None
    head: typing.Optional[int] = pydantic.Field(default=None)
    """
    The head token in the phrase is the id of the top-most token within the phrase. It either has an arc from outside the phrase going to it, or it is a root token of the sentence. A value of -1 indicates that the head has not yet been computed for the phrase (not the same semantics as the head of a token!). Note that even when it is uniquely defined, there is no guarantee that the head is set for entities and measurements within a document: you may need to explicitly compute it.
    """

    start: typing.Optional[int] = pydantic.Field(default=None)
    """
    First and last token in the phrase. The phrase goes from start to end (inclusive).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
