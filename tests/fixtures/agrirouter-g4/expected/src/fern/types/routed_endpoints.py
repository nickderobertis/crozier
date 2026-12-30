

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_route_map import EndpointRouteMap


class RoutedEndpoints(UniversalBaseModel):
    """
    Route-derived information for this endpoint.

    This property only exists for endpoints owned by the authorized
    application. It is omitted for all other endpoints in the tenant.
    """

    can_send_to: typing.Optional[EndpointRouteMap] = None
    can_receive_from: typing.Optional[EndpointRouteMap] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
