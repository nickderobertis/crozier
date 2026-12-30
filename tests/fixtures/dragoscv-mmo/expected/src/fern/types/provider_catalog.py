

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider_catalog_providers_item import ProviderCatalogProvidersItem


class ProviderCatalog(UniversalBaseModel):
    region: str
    fetched_at: typing_extensions.Annotated[int, FieldMetadata(alias="fetchedAt"), pydantic.Field(alias="fetchedAt")]
    providers: typing.List[ProviderCatalogProvidersItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
