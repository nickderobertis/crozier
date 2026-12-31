

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .network_id_routing_policy_crypto import NetworkIdRoutingPolicyCrypto
from .network_id_routing_policy_sen import NetworkIdRoutingPolicySen
from .network_id_routing_policy_sen_test import NetworkIdRoutingPolicySenTest
from .network_id_routing_policy_signet import NetworkIdRoutingPolicySignet
from .network_id_routing_policy_signet_test import NetworkIdRoutingPolicySignetTest


class NetworkIdRoutingPolicy(UniversalBaseModel):
    crypto: typing.Optional[NetworkIdRoutingPolicyCrypto] = None
    sen: typing.Optional[NetworkIdRoutingPolicySen] = None
    signet: typing.Optional[NetworkIdRoutingPolicySignet] = None
    sen_test: typing.Optional[NetworkIdRoutingPolicySenTest] = None
    signet_test: typing.Optional[NetworkIdRoutingPolicySignetTest] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
