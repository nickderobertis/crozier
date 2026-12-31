

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .discovery_policy_nodes_value_source_community import DiscoveryPolicyNodesValueSourceCommunity
from .discovery_policy_nodes_value_source_interval_ms import DiscoveryPolicyNodesValueSourceIntervalMs
from .discovery_policy_nodes_value_source_mode import DiscoveryPolicyNodesValueSourceMode


class DiscoveryPolicyNodesValueSource(UniversalBaseModel):
    mode: DiscoveryPolicyNodesValueSourceMode
    interval_ms: typing_extensions.Annotated[
        DiscoveryPolicyNodesValueSourceIntervalMs, FieldMetadata(alias="intervalMs"), pydantic.Field(alias="intervalMs")
    ]
    community: DiscoveryPolicyNodesValueSourceCommunity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
