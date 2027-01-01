

import typing

from .service_route_device import ServiceRouteDevice
from .service_route_folder import ServiceRouteFolder
from .service_route_snippet import ServiceRouteSnippet

ServiceRoute = typing.Union[ServiceRouteFolder, ServiceRouteSnippet, ServiceRouteDevice]
