

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .discovery_policy_subgraphs_value_item_access_protocol import DiscoveryPolicySubgraphsValueItemAccessProtocol
from .discovery_policy_subgraphs_value_item_policy_mode import DiscoveryPolicySubgraphsValueItemPolicyMode


class DiscoveryPolicySubgraphsValueItem_Access(UniversalBaseModel):
    kind: typing.Literal["access"] = "access"
    protocol: DiscoveryPolicySubgraphsValueItemAccessProtocol
    community: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DiscoveryPolicySubgraphsValueItem_Policy(UniversalBaseModel):
    kind: typing.Literal["policy"] = "policy"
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


DiscoveryPolicySubgraphsValueItem = typing_extensions.Annotated[
    typing.Union[DiscoveryPolicySubgraphsValueItem_Access, DiscoveryPolicySubgraphsValueItem_Policy],
    pydantic.Field(discriminator="kind"),
]
