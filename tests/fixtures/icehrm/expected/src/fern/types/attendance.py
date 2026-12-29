

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Attendance(UniversalBaseModel):
    id: typing.Optional[int] = None
    employee: typing.Optional[int] = None
    in_time: typing.Optional[dt.datetime] = None
    out_time: typing.Optional[dt.datetime] = None
    note: typing.Optional[str] = None
    work_from_home: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if working from home, false if working from office
    """

    map_lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    Punch-in GPS latitude
    """

    map_lng: typing.Optional[float] = pydantic.Field(default=None)
    """
    Punch-in GPS longitude
    """

    map_out_lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    Punch-out GPS latitude
    """

    map_out_lng: typing.Optional[float] = pydantic.Field(default=None)
    """
    Punch-out GPS longitude
    """

    in_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    IP address at punch-in
    """

    out_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    IP address at punch-out
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
