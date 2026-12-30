

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drive_time_span_restrict_type import DriveTimeSpanRestrictType


class DriveTimeSpanRestrict(UniversalBaseModel):
    """
    The time span search restrict (e.g. "after:2017-09-11 before:2017-09-12").
    """

    type: typing.Optional[DriveTimeSpanRestrictType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
