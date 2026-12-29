

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .location import Location
from .profile_link import ProfileLink


class Basics(UniversalBaseModel):
    email: str
    label: typing.Optional[str] = None
    location: typing.Optional[Location] = None
    name: str
    phone: typing.Optional[str] = None
    profiles: typing.Optional[typing.List[ProfileLink]] = None
    summary: typing.Optional[str] = None
    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
