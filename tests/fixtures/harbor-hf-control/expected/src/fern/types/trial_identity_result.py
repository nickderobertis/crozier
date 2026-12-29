

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_identity_result_agent_info import TrialIdentityResultAgentInfo
from .trial_identity_result_config import TrialIdentityResultConfig
from .trial_identity_result_exception_info import TrialIdentityResultExceptionInfo


class TrialIdentityResult(UniversalBaseModel):
    id: typing.Optional[str] = None
    exception_info: typing.Optional[TrialIdentityResultExceptionInfo] = None
    config: TrialIdentityResultConfig
    agent_info: TrialIdentityResultAgentInfo

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
