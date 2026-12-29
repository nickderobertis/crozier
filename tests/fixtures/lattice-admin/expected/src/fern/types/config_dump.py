

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cluster_config import ClusterConfig
from .listener_info import ListenerInfo
from .route_info import RouteInfo


class ConfigDump(UniversalBaseModel):
    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Configuration version
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Dump timestamp
    """

    clusters: typing.Optional[typing.List[ClusterConfig]] = None
    routes: typing.Optional[typing.List[RouteInfo]] = None
    listeners: typing.Optional[typing.List[ListenerInfo]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
