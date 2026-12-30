

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .location import Location


class UserPublic(UniversalBaseModel):
    """
    Safe-to-expose fields for API responses.

    Sibling of User, not a parent. Both inherit from UserBase following
    the official SQLModel multiple-models pattern.
    """

    first_name: str
    locale: str
    unit_is_km: bool
    temperature_is_celsius: bool
    id: int
    google_sub: typing.Optional[str] = None
    microsoft_sub: typing.Optional[str] = None
    profile_image_url: typing.Optional[str] = None
    living_location: typing.Optional[Location] = None
    album_ids: typing.Optional[typing.List[str]] = None
    is_demo: typing.Optional[bool] = None
    has_data: typing.Optional[bool] = None
    is_processed: typing.Optional[bool] = None
    google_photos_connected_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
