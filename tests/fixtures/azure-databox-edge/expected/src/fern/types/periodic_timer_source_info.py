

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PeriodicTimerSourceInfo(UniversalBaseModel):
    """
    Periodic timer event source.
    """

    schedule: str = pydantic.Field()
    """
    Periodic frequency at which timer event needs to be raised. Supports daily, hourly, minutes, and seconds.
    """

    start_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="startTime"),
        pydantic.Field(
            alias="startTime",
            description="The time of the day that results in a valid trigger. Schedule is computed with reference to the time specified up to seconds. If timezone is not specified the time will considered to be in device timezone. The value will always be returned as UTC time.",
        ),
    ]
    """
    The time of the day that results in a valid trigger. Schedule is computed with reference to the time specified up to seconds. If timezone is not specified the time will considered to be in device timezone. The value will always be returned as UTC time.
    """

    topic: typing.Optional[str] = pydantic.Field(default=None)
    """
    Topic where periodic events are published to IoT device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
