

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MeasurementConditions(UniversalBaseModel):
    """
    What the operator declares about the set-up. Recorded verbatim, never inferred.
    """

    calibration: typing.Optional[str] = None
    capture_chain: str
    drive: str
    gain_db: typing.Optional[float] = None
    measured_at: dt.datetime
    notes: typing.Optional[str] = None
    operator: typing.Optional[str] = None
    pa: str
    sample_rate_hz: float
    temperature_c: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
