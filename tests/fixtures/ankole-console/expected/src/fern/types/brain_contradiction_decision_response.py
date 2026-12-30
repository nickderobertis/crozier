

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_contradiction_decision_response_contradiction import BrainContradictionDecisionResponseContradiction


class BrainContradictionDecisionResponse(UniversalBaseModel):
    contradiction: BrainContradictionDecisionResponseContradiction

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
