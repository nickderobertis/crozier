

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .discovery_policy_runtime_default_mode import DiscoveryPolicyRuntimeDefaultMode


class DiscoveryPolicyRuntimeDefault(UniversalBaseModel):
    mode: DiscoveryPolicyRuntimeDefaultMode
    interval_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="intervalMs"), pydantic.Field(alias="intervalMs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
