

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_route_route_destination_item import ServiceRouteRouteDestinationItem
from .service_route_route_service_item import ServiceRouteRouteServiceItem


class ServiceRouteRoute(UniversalBaseModel):
    service: typing.Optional[typing.List[ServiceRouteRouteServiceItem]] = None
    destination: typing.Optional[typing.List[ServiceRouteRouteDestinationItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
