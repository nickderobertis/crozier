

import typing

EndpointRouteMap = typing.Dict[str, typing.List[str]]
"""
Map keyed by agrirouter endpoint ID. Each value lists the message types
for which routing is currently possible between the two endpoints.
"""
