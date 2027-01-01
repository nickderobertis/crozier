

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .activity_timestamps import ActivityTimestamps
from .capture_all_of2 import CaptureAllOf2
from .capture_status import CaptureStatus


class Capture(CaptureStatus, CaptureAllOf2, ActivityTimestamps):
    """
    A captured payment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
