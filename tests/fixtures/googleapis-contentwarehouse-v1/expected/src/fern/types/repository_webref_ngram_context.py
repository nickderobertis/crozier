

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_ngram_mention import RepositoryWebrefNgramMention


class RepositoryWebrefNgramContext(UniversalBaseModel):
    """
    An N-gram context encountered on the document.
    """

    mention: typing.Optional[typing.List[RepositoryWebrefNgramMention]] = pydantic.Field(default=None)
    """
    The entities that were annotated on the context
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The context (original) text.
    """

    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    The weight of the context on the document; depends on how many times we saw the string in the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
