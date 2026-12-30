

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_catalog_record_response import ProviderCatalogRecordResponse
from .provider_catalog_response_api_version import ProviderCatalogResponseApiVersion


class ProviderCatalogResponse(UniversalBaseModel):
    api_version: typing.Optional[ProviderCatalogResponseApiVersion] = None
    providers: typing.Optional[typing.List[ProviderCatalogRecordResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
