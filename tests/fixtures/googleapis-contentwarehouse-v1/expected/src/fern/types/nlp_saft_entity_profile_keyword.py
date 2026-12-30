

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_entity_profile_keyword_type import NlpSaftEntityProfileKeywordType


class NlpSaftEntityProfileKeyword(UniversalBaseModel):
    """
    Keywords and key phrases for entity.
    """

    count: typing.Optional[int] = None
    language: typing.Optional[int] = None
    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score associated with the keyword. For fine-grained types this is a probability.
    """

    term: typing.Optional[str] = None
    type: typing.Optional[NlpSaftEntityProfileKeywordType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
