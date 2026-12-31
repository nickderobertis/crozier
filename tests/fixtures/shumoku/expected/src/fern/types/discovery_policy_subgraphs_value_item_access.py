

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .discovery_policy_subgraphs_value_item_access_protocol import DiscoveryPolicySubgraphsValueItemAccessProtocol


class DiscoveryPolicySubgraphsValueItemAccess(UniversalBaseModel):
    protocol: DiscoveryPolicySubgraphsValueItemAccessProtocol
    community: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
