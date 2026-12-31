

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .boot_count import BootCount
from .config import Config as types_config_Config
from .config_request import ConfigRequest
from .id_read_only import IdReadOnly
from .name import Name
from .restart_request import RestartRequest
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url
from .version import Version


class Service(UniversalBaseModel):
    boot_count: typing.Optional[BootCount] = None
    config: typing.Optional[types_config_Config] = None
    config_request: typing.Optional[ConfigRequest] = None
    id: typing.Optional[IdReadOnly] = None
    name: typing.Optional[Name] = None
    restart_request: typing.Optional[RestartRequest] = None
    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    url: typing.Optional[Url] = None
    version: typing.Optional[Version] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
