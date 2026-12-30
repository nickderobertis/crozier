

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .knowledge_answers_intent_query_token import KnowledgeAnswersIntentQueryToken


class KnowledgeAnswersIntentQueryTokens(UniversalBaseModel):
    """
    Tokens includes a list of tokens, with an aggregated score of the priors of the tokens, if any.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score for this group of tokens is currently product of priors.
    """

    token: typing.Optional[typing.List[KnowledgeAnswersIntentQueryToken]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(KnowledgeAnswersIntentQueryTokens)
