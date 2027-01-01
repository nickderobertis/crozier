

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capability_version_policy_allowed_versions_item import CapabilityVersionPolicyAllowedVersionsItem
from .capability_version_policy_default_strategy import CapabilityVersionPolicyDefaultStrategy
from .capability_version_policy_deprecation_policy import CapabilityVersionPolicyDeprecationPolicy


class CapabilityVersionPolicy(UniversalBaseModel):
    capability_key: str
    default_strategy: CapabilityVersionPolicyDefaultStrategy
    allowed_versions: typing.Optional[typing.List[CapabilityVersionPolicyAllowedVersionsItem]] = None
    compatibility_matrix: typing.Optional[typing.Dict[str, typing.Any]] = None
    deprecation_policy: typing.Optional[CapabilityVersionPolicyDeprecationPolicy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
