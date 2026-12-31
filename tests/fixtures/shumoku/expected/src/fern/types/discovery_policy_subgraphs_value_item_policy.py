

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .discovery_policy_subgraphs_value_item_policy_mode import DiscoveryPolicySubgraphsValueItemPolicyMode


class DiscoveryPolicySubgraphsValueItemPolicy(UniversalBaseModel):
    mode: typing.Optional[DiscoveryPolicySubgraphsValueItemPolicyMode] = None
    interval_ms: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="intervalMs"), pydantic.Field(alias="intervalMs")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
