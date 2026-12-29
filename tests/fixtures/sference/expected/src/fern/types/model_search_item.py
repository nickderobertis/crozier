

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_search_item_catalog_status import ModelSearchItemCatalogStatus
from .model_search_item_source import ModelSearchItemSource


class ModelSearchItem(UniversalBaseModel):
    id: str
    display_name: str
    provider: typing.Optional[str] = None
    modality: typing.Optional[str] = None
    context_tokens: typing.Optional[int] = None
    released: typing.Optional[str] = None
    input_per_million_usd: typing.Optional[float] = None
    output_per_million_usd: typing.Optional[float] = None
    cached_input_per_million_usd: typing.Optional[float] = None
    tpm_limit: typing.Optional[str] = None
    rpm_limit: typing.Optional[str] = None
    requests_per_hour: typing.Optional[str] = None
    catalog_status: typing.Optional[ModelSearchItemCatalogStatus] = None
    deployed_on_platform: bool
    source: ModelSearchItemSource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
