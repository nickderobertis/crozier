

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_providers_response_providers_item import ConfigProvidersResponseProvidersItem


class ConfigProvidersResponse(UniversalBaseModel):
    providers: typing.List[ConfigProvidersResponseProvidersItem]
    default: typing.Dict[str, str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
