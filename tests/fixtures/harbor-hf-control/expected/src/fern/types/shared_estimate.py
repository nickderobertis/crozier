

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .shared_estimate_basis import SharedEstimateBasis
from .shared_estimate_cost import SharedEstimateCost
from .shared_estimate_unavailable_reason import SharedEstimateUnavailableReason


class SharedEstimate(UniversalBaseModel):
    basis: SharedEstimateBasis
    cost_usd: typing.Optional[SharedEstimateCost] = None
    unavailable_reason: SharedEstimateUnavailableReason

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
