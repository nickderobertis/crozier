

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .backend import Backend
from .ingress import Ingress
from .route_state_common import RouteStateCommon
from .stream_route_state_route_type import StreamRouteStateRouteType


class StreamRouteState(RouteStateCommon):
    route_type: typing_extensions.Annotated[
        StreamRouteStateRouteType, FieldMetadata(alias="routeType"), pydantic.Field(alias="routeType")
    ]
    ingress: Ingress
    backend: Backend

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
