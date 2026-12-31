

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .discovery_policy_configs_value_item_access_protocol import DiscoveryPolicyConfigsValueItemAccessProtocol


class DiscoveryPolicyConfigsValueItemAccess(UniversalBaseModel):
    protocol: DiscoveryPolicyConfigsValueItemAccessProtocol
    community: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
