

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_config_models_value import ProviderConfigModelsValue
from .provider_config_options import ProviderConfigOptions
from .provider_config_retry import ProviderConfigRetry


class ProviderConfig(UniversalBaseModel):
    api: typing.Optional[str] = None
    name: typing.Optional[str] = None
    env: typing.Optional[typing.List[str]] = None
    id: typing.Optional[str] = None
    npm: typing.Optional[str] = None
    whitelist: typing.Optional[typing.List[str]] = None
    blacklist: typing.Optional[typing.List[str]] = None
    options: typing.Optional[ProviderConfigOptions] = None
    retry: typing.Optional[ProviderConfigRetry] = pydantic.Field(default=None)
    """
    Provider-specific overrides for retry budgets
    """

    models: typing.Optional[typing.Dict[str, ProviderConfigModelsValue]] = None
    only_configured_models: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When true, show only the models listed in this provider's `models` map and hide the rest of the catalog (acts as an implicit whitelist). Defaults to false: `models` only augments/overrides the catalog without filtering it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
