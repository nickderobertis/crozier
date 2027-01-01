

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_list_response_all_item_models_value_cost import ProviderListResponseAllItemModelsValueCost
from .provider_list_response_all_item_models_value_limit import ProviderListResponseAllItemModelsValueLimit
from .provider_list_response_all_item_models_value_status import ProviderListResponseAllItemModelsValueStatus


class ProviderListResponseAllItemModelsValue(UniversalBaseModel):
    id: str
    name: str
    description: typing.Optional[str] = None
    family: typing.Optional[str] = None
    status: ProviderListResponseAllItemModelsValueStatus
    release_date: str
    cost: ProviderListResponseAllItemModelsValueCost
    limit: ProviderListResponseAllItemModelsValueLimit

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
