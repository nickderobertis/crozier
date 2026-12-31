

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_taxonomy_entry import ErrorTaxonomyEntry
from .io_schema_descriptor import IoSchemaDescriptor
from .transport_profile import TransportProfile


class CreateCapabilityContractRequest(UniversalBaseModel):
    capability_key: str
    version: str
    tenant_id: typing.Optional[str] = None
    provider_id: str
    display_name: str
    description: typing.Optional[str] = None
    security_scope: str
    tool_grant_required: typing.Optional[bool] = None
    io_schemas: typing.List[IoSchemaDescriptor]
    transport_profiles: typing.List[TransportProfile]
    error_taxonomy: typing.Optional[typing.List[ErrorTaxonomyEntry]] = None
    observability_config: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
