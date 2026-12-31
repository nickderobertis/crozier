

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_providers_response_providers_item_models_value import ConfigProvidersResponseProvidersItemModelsValue
from .config_providers_response_providers_item_source import ConfigProvidersResponseProvidersItemSource


class ConfigProvidersResponseProvidersItem(UniversalBaseModel):
    id: str
    name: str
    source: ConfigProvidersResponseProvidersItemSource
    env: typing.List[str]
    key: typing.Optional[str] = None
    options: typing.Dict[str, typing.Any]
    models: typing.Dict[str, ConfigProvidersResponseProvidersItemModelsValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
