

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .code_hex import CodeHex
from .geo_coords_read_only import GeoCoordsReadOnly
from .id_read_only import IdReadOnly
from .item_protocol import ItemProtocol
from .item_type import ItemType
from .item_update import ItemUpdate
from .list_of_set_ids import ListOfSetIds
from .location import Location
from .move_count import MoveCount
from .technology import Technology
from .time_created import TimeCreated
from .time_moved import TimeMoved
from .time_updated import TimeUpdated
from .url import Url


class Item(ItemUpdate):
    code_hex: typing.Optional[CodeHex] = None
    geo_coords: typing.Optional[GeoCoordsReadOnly] = None
    id: typing.Optional[IdReadOnly] = None
    is_present: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this item actively detected in one of the zones at this moment? True when it is, false if it's not.
    """

    move_count: typing.Optional[MoveCount] = None
    protocol: typing.Optional[ItemProtocol] = None
    sets: typing.Optional[ListOfSetIds] = None
    technology: typing.Optional[Technology] = None
    time_created: typing.Optional[TimeCreated] = None
    time_last_present: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last time the item was present.
    """

    time_moved: typing.Optional[TimeMoved] = None
    time_updated: typing.Optional[TimeUpdated] = None
    type: typing.Optional[ItemType] = None
    url: typing.Optional[Url] = None
    location: typing.Optional[Location] = pydantic.Field(default=None)
    """
    Reference to the location resource where the item is located. Or, if the item is out of reach, the last known location. Only returned when populate is set to 'location'
    """

    location_id: typing.Optional[IdReadOnly] = None
    location_url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
