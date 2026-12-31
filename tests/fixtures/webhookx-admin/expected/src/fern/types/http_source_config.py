

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .http_source_config_methods_item import HttpSourceConfigMethodsItem
from .http_source_config_response import HttpSourceConfigResponse


class HttpSourceConfig(UniversalBaseModel):
    path: typing.Optional[str] = None
    methods: typing.Optional[typing.List[HttpSourceConfigMethodsItem]] = None
    response: typing.Optional[HttpSourceConfigResponse] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
