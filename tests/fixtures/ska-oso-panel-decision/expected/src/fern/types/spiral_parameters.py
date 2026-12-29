

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity


class SpiralParameters(UniversalBaseModel):
    """
    SpiralParameters defines the properties of holography observations
    to support MID holography observing

    These parameters are accepted by the MeerKAT holography script but are not
    included in the trajectory JSON.

    * scan_extent: Diameter of beam pattern to measure, in degrees (default 10.0).
    * track_time: Extra time in seconds for scanning antennas to track when
      passing over the target (default 10.0)
    * cycle_track_time: Extra time or scanning antennas to track when passing
      over target (default 30.0)
    * slow_time: Time in seconds to slow down at start and end of each spiral arm
      (default 6.0)
    * sample_time: Time in seconds to spend on each sample point generated
      (default 0.25)
    * scan_speed: Scan speed in degrees per second (default 0.1)
    * slew_speed: Speed at which to slew in degrees per second, or if negative number
      then this multiplied by scan_speed (default -1.0)
    * twist_factor Spiral twist factor (0.0 for straight radial, 1.0 standard spiral)
      (default standard spiral = 1.0)
    * high_el_slowdown_factor: Factor by which to slow down nominal scanning speed at
      90 degree elevation, linearly scaled from factor of 1 at 60 degrees elevation
      (default 2.0)
    """

    scan_extent: typing.Optional[Quantity] = None
    track_time: typing.Optional[Quantity] = None
    cycle_track_time: typing.Optional[Quantity] = None
    slow_time: typing.Optional[Quantity] = None
    sample_time: typing.Optional[Quantity] = None
    scan_speed: typing.Optional[Quantity] = None
    slew_speed: typing.Optional[Quantity] = None
    twist_factor: typing.Optional[float] = None
    high_el_slowdown_factor: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
