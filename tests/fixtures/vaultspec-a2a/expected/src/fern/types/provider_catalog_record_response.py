

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_health_response import ProviderHealthResponse
from .provider_lane_catalog_response import ProviderLaneCatalogResponse


class ProviderCatalogRecordResponse(UniversalBaseModel):
    provider_id: str
    display_name: str
    execution_mode: str
    health: ProviderHealthResponse
    catalog: ProviderLaneCatalogResponse

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
