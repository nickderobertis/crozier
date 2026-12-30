

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .route_spec_x_direktiv_config_plugins_auth_item import RouteSpecXDirektivConfigPluginsAuthItem
from .route_spec_x_direktiv_config_plugins_inbound_item import RouteSpecXDirektivConfigPluginsInboundItem
from .route_spec_x_direktiv_config_plugins_outbound_item import RouteSpecXDirektivConfigPluginsOutboundItem
from .route_spec_x_direktiv_config_plugins_target import RouteSpecXDirektivConfigPluginsTarget


class RouteSpecXDirektivConfigPlugins(UniversalBaseModel):
    outbound: typing.Optional[typing.List[RouteSpecXDirektivConfigPluginsOutboundItem]] = None
    inbound: typing.Optional[typing.List[RouteSpecXDirektivConfigPluginsInboundItem]] = None
    auth: typing.Optional[typing.List[RouteSpecXDirektivConfigPluginsAuthItem]] = pydantic.Field(default=None)
    """
    all auth plugins are getting executed. first successful authentication sets the consumer.
    """

    target: typing.Optional[RouteSpecXDirektivConfigPluginsTarget] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
