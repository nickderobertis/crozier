

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefNgramMention(UniversalBaseModel):
    """
    A mention that has been matched in the context (or a substring of it).
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The entity the mention was referring to.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The average score the mention was given across all occurrences of the n-gram.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
