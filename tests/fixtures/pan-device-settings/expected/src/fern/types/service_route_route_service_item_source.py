

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_route_route_service_item_source_source import ServiceRouteRouteServiceItemSourceSource


class ServiceRouteRouteServiceItemSource(UniversalBaseModel):
    source: ServiceRouteRouteServiceItemSourceSource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
