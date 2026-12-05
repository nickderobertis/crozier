

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .backend import Backend
from .ingress import Ingress
from .route_state_common import RouteStateCommon
from .web_route_state_route_type import WebRouteStateRouteType


class WebRouteState(RouteStateCommon):
    route_type: typing_extensions.Annotated[
        typing.Optional[WebRouteStateRouteType], FieldMetadata(alias="routeType"), pydantic.Field(alias="routeType")
    ] = None
    ingress: Ingress
    backend: Backend

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
