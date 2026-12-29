

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_type import DeviceType


class CaptureSessionBatchUpdate(UniversalBaseModel):
    id: str
    recorded_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    datetime with the constraint that the value must have timezone info
    """

    device_type: typing.Optional[DeviceType] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
