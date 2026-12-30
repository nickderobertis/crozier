

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .knowledge_answers_range_constraint_range_endpoint import KnowledgeAnswersRangeConstraintRangeEndpoint


class KnowledgeAnswersRangeConstraint(UniversalBaseModel):
    max: typing.Optional[KnowledgeAnswersRangeConstraintRangeEndpoint] = None
    min: typing.Optional[KnowledgeAnswersRangeConstraintRangeEndpoint] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
