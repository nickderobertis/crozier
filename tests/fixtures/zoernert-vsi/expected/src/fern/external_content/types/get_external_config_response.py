

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_external_config_response_limits import GetExternalConfigResponseLimits
from .get_external_config_response_services import GetExternalConfigResponseServices


class GetExternalConfigResponse(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    services: typing.Optional[GetExternalConfigResponseServices] = None
    limits: typing.Optional[GetExternalConfigResponseLimits] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
