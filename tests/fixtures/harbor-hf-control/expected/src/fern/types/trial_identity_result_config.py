

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_identity_result_config_agent import TrialIdentityResultConfigAgent


class TrialIdentityResultConfig(UniversalBaseModel):
    agent: TrialIdentityResultConfigAgent

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
