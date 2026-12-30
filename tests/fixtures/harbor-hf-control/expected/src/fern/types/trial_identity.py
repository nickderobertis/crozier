

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_identity_result import TrialIdentityResult
from .trial_identity_status import TrialIdentityStatus


class TrialIdentity(UniversalBaseModel):
    run_id: str
    trial_name: str
    reward: typing.Optional[float] = None
    cost_usd: typing.Optional[float] = None
    status: TrialIdentityStatus
    result: TrialIdentityResult

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
