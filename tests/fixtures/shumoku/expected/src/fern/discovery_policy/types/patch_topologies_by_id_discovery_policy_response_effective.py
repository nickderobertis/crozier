

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .patch_topologies_by_id_discovery_policy_response_effective_mode import (
    PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode,
)
from .patch_topologies_by_id_discovery_policy_response_effective_source import (
    PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource,
)


class PatchTopologiesByIdDiscoveryPolicyResponseEffective(UniversalBaseModel):
    mode: PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode
    interval_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="intervalMs"), pydantic.Field(alias="intervalMs")
    ]
    community: typing.Optional[str] = None
    source: PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
