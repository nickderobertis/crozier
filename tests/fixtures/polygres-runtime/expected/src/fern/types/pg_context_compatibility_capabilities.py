

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pg_context_compatibility_capabilities_target_version import PgContextCompatibilityCapabilitiesTargetVersion


class PgContextCompatibilityCapabilities(UniversalBaseModel):
    aligned: int
    deferred: int
    managed_equivalent: int
    missing_sdk: int
    partial: int
    sql_only: int
    stable_items: int
    target_version: PgContextCompatibilityCapabilitiesTargetVersion

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
