

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sp_sensor_reading_result import SpSensorReadingResult


class SpSensorReading(UniversalBaseModel):
    """
    Result of reading an SP sensor.
    """

    result: SpSensorReadingResult = pydantic.Field()
    """
    Value (or error) from the sensor.
    """

    timestamp: int = pydantic.Field()
    """
    SP-centric timestamp of when `result` was recorded from this sensor.
    
    Currently this value represents "milliseconds since the last SP boot" and is primarily useful as a delta between sensors on this SP (assuming no reboot in between). The meaning could change with future SP releases.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
