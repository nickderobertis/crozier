

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_type import DeviceType


class CaptureSessionRead(UniversalBaseModel):
    id: str
    created_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    recorded_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    device_type: DeviceType
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
