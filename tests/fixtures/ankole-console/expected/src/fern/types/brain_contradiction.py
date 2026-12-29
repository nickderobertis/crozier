

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_claim import BrainClaim


class BrainContradiction(UniversalBaseModel):
    a_claim: typing.Optional[BrainClaim] = None
    axis: typing.Optional[str] = None
    b_claim: typing.Optional[BrainClaim] = None
    confidence: float
    created_at: str
    id: str
    severity: str
    status: str
    verdict: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
