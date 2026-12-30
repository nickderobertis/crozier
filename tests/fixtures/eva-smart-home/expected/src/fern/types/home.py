

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device import Device
from .generic_object import GenericObject
from .group import Group
from .mood import Mood
from .room import Room


class Home(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    rooms: typing.Optional[typing.List[Room]] = None
    devices: typing.Optional[typing.List[Device]] = None
    moods: typing.Optional[typing.List[Mood]] = None
    groups: typing.Optional[typing.List[Group]] = None
    gateway: typing.Optional[GenericObject] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
