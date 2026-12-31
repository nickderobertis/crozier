

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_providers_response_providers_item_models_value_cost_cache import (
    ConfigProvidersResponseProvidersItemModelsValueCostCache,
)


class ConfigProvidersResponseProvidersItemModelsValueCost(UniversalBaseModel):
    input: float
    output: float
    cache: ConfigProvidersResponseProvidersItemModelsValueCostCache

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
