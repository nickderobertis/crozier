

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_control_policy_details_model import ServiceControlPolicyDetailsModel
from .service_control_policy_target_model import ServiceControlPolicyTargetModel


class ServiceControlPolicyModel(UniversalBaseModel):
    targets: typing.List[ServiceControlPolicyTargetModel]
    policy: ServiceControlPolicyDetailsModel

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
