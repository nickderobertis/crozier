

import typing

from .stream_route_state import StreamRouteState
from .web_route_state import WebRouteState

RouteState = typing.Union[StreamRouteState, WebRouteState]
