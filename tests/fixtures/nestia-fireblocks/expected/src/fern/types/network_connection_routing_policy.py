

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .network_connection_routing_policy_crypto import NetworkConnectionRoutingPolicyCrypto
from .network_connection_routing_policy_sen import NetworkConnectionRoutingPolicySen
from .network_connection_routing_policy_sen_test import NetworkConnectionRoutingPolicySenTest
from .network_connection_routing_policy_signet import NetworkConnectionRoutingPolicySignet
from .network_connection_routing_policy_signet_test import NetworkConnectionRoutingPolicySignetTest


class NetworkConnectionRoutingPolicy(UniversalBaseModel):
    crypto: typing.Optional[NetworkConnectionRoutingPolicyCrypto] = None
    sen: typing.Optional[NetworkConnectionRoutingPolicySen] = None
    signet: typing.Optional[NetworkConnectionRoutingPolicySignet] = None
    sen_test: typing.Optional[NetworkConnectionRoutingPolicySenTest] = None
    signet_test: typing.Optional[NetworkConnectionRoutingPolicySignetTest] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
