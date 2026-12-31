

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .discovery_policy_configs_value_item import DiscoveryPolicyConfigsValueItem
from .discovery_policy_nodes_value import DiscoveryPolicyNodesValue
from .discovery_policy_runtime_default import DiscoveryPolicyRuntimeDefault
from .discovery_policy_subgraphs_value_item import DiscoveryPolicySubgraphsValueItem


class DiscoveryPolicy(UniversalBaseModel):
    topology_default: typing_extensions.Annotated[
        typing.Optional[typing.Any], FieldMetadata(alias="topologyDefault"), pydantic.Field(alias="topologyDefault")
    ] = None
    runtime_default: typing_extensions.Annotated[
        DiscoveryPolicyRuntimeDefault, FieldMetadata(alias="runtimeDefault"), pydantic.Field(alias="runtimeDefault")
    ]
    nodes: typing.Dict[str, DiscoveryPolicyNodesValue]
    configs: typing.Dict[str, typing.List[DiscoveryPolicyConfigsValueItem]]
    subgraphs: typing.Dict[str, typing.List[DiscoveryPolicySubgraphsValueItem]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
