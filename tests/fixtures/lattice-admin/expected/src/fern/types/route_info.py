

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .route_match import RouteMatch


class RouteInfo(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Route name
    """

    match: typing.Optional[RouteMatch] = None
    cluster: typing.Optional[str] = pydantic.Field(default=None)
    """
    Target cluster
    """

    timeout: typing.Optional[str] = pydantic.Field(default=None)
    """
    Request timeout
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
