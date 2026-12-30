

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .catalog_model_response_deploy_status import CatalogModelResponseDeployStatus
from .catalog_model_response_ownership import CatalogModelResponseOwnership
from .catalog_model_response_platform_status import CatalogModelResponsePlatformStatus
from .model_capabilities import ModelCapabilities


class CatalogModelResponse(UniversalBaseModel):
    id: str
    display_name: str
    provider: typing.Optional[str] = None
    platform_status: CatalogModelResponsePlatformStatus
    modality: str
    context_tokens: int
    released: str
    deprecated: typing.Optional[str] = None
    alias_of: typing.Optional[str] = None
    input_per_million_usd: typing.Optional[float] = None
    output_per_million_usd: typing.Optional[float] = None
    cached_input_per_million_usd: typing.Optional[float] = None
    tpm_limit: typing.Optional[str] = None
    rpm_limit: typing.Optional[str] = None
    requests_per_hour: typing.Optional[str] = None
    deployed_on_platform: bool
    capabilities: typing.Optional[ModelCapabilities] = None
    ownership: typing.Optional[CatalogModelResponseOwnership] = None
    deploy_status: typing.Optional[CatalogModelResponseDeployStatus] = None
    architecture: typing.Optional[str] = None
    has_hf_token: typing.Optional[bool] = None
    status_reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
