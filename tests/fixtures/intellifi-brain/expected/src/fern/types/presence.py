

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .item import Item
from .location import Location
from .proximity import Proximity
from .technology import Technology
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class Presence(UniversalBaseModel):
    id: typing.Optional[IdReadOnly] = None
    item: typing.Optional[Item] = None
    item_id: typing.Optional[IdReadOnly] = None
    item_url: typing.Optional[Url] = None
    location: typing.Optional[Location] = None
    location_id: typing.Optional[IdReadOnly] = None
    location_url: typing.Optional[Url] = None
    proximity: typing.Optional[Proximity] = None
    technology: typing.Optional[Technology] = None
    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
