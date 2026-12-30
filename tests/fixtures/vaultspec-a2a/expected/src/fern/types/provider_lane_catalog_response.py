

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_catalog_entry_response import ProviderCatalogEntryResponse
from .provider_catalog_state_response import ProviderCatalogStateResponse
from .provider_native_control_response import ProviderNativeControlResponse


class ProviderLaneCatalogResponse(UniversalBaseModel):
    schema_version: typing.Optional[int] = None
    state: ProviderCatalogStateResponse
    recommended_entry_id: typing.Optional[str] = None
    models: typing.Optional[typing.List[ProviderCatalogEntryResponse]] = None
    native_controls: typing.Optional[typing.List[ProviderNativeControlResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
