

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_route_route_service_item_source_v6source_v6 import ServiceRouteRouteServiceItemSourceV6SourceV6


class ServiceRouteRouteServiceItemSourceV6(UniversalBaseModel):
    source_v6: ServiceRouteRouteServiceItemSourceV6SourceV6

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
