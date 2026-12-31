

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_taxonomy_entry import ErrorTaxonomyEntry
from .io_schema_descriptor import IoSchemaDescriptor
from .lifecycle_state import LifecycleState
from .transport_preference import TransportPreference


class CapabilityContractView(UniversalBaseModel):
    capability_key: str
    version: str
    tenant_id: typing.Optional[str] = None
    display_name: str
    description: typing.Optional[str] = None
    lifecycle_state: LifecycleState
    security_scope: str
    tool_grant_required: typing.Optional[bool] = None
    transport_preferences: typing.List[TransportPreference]
    io_schemas: typing.List[IoSchemaDescriptor]
    error_taxonomy: typing.Optional[typing.List[ErrorTaxonomyEntry]] = None
    observability_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
