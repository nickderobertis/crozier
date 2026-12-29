

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .route_spec_x_direktiv_config_plugins import RouteSpecXDirektivConfigPlugins


class RouteSpecXDirektivConfig(UniversalBaseModel):
    allow_anonymous: typing.Optional[bool] = pydantic.Field(default=None)
    """
    if access is allowed if there are not authentication plugins or authentication failed
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    path to be used in the gateway URL
    """

    plugins: typing.Optional[RouteSpecXDirektivConfigPlugins] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
