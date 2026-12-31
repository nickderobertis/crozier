

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_provider_settings import CloudProviderSettings
from .cloud_status import CloudStatus
from .cloud_version import CloudVersion
from .provider import Provider


class Cloud(UniversalBaseModel):
    id: str
    name: str
    tenant_id: typing_extensions.Annotated[str, FieldMetadata(alias="tenantId"), pydantic.Field(alias="tenantId")]
    status: CloudStatus
    provider: Provider
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    preflight_started_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="preflightStartedAt"),
        pydantic.Field(alias="preflightStartedAt"),
    ] = None
    preflight_failed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="preflightFailedAt"),
        pydantic.Field(alias="preflightFailedAt"),
    ] = None
    preflight_completed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="preflightCompletedAt"),
        pydantic.Field(alias="preflightCompletedAt"),
    ] = None
    bootstrapped_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="bootstrappedAt"), pydantic.Field(alias="bootstrappedAt")
    ] = None
    deployed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="deployedAt"), pydantic.Field(alias="deployedAt")
    ] = None
    destroyed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="destroyedAt"), pydantic.Field(alias="destroyedAt")
    ] = None
    provider_settings: typing_extensions.Annotated[
        CloudProviderSettings, FieldMetadata(alias="providerSettings"), pydantic.Field(alias="providerSettings")
    ]
    version: CloudVersion

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
