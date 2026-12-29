

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_page_contradiction_counterpart import BrainPageContradictionCounterpart


class BrainPageContradiction(UniversalBaseModel):
    axis: typing.Optional[str] = None
    claim_id: str
    counterpart: BrainPageContradictionCounterpart
    id: str
    severity: str
    verdict: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
