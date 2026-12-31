

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .patch_topologies_by_id_discovery_policy_response_effective_source_community import (
    PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity,
)
from .patch_topologies_by_id_discovery_policy_response_effective_source_interval_ms import (
    PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs,
)
from .patch_topologies_by_id_discovery_policy_response_effective_source_mode import (
    PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode,
)


class PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource(UniversalBaseModel):
    mode: PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode
    interval_ms: typing_extensions.Annotated[
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs,
        FieldMetadata(alias="intervalMs"),
        pydantic.Field(alias="intervalMs"),
    ]
    community: PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
