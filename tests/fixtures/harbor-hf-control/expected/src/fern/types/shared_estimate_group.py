

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .shared_estimate_basis import SharedEstimateBasis
from .shared_estimate_cost import SharedEstimateCost


class SharedEstimateGroup(UniversalBaseModel):
    basis: SharedEstimateBasis
    cost_usd: typing.Optional[SharedEstimateCost] = None
    estimated_runs: int
    total_runs: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
