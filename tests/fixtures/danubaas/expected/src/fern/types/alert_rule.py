

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AlertRule(UniversalBaseModel):
    """
    Canonical sensor_type water-level and unit m only. All thresholds must be finite; warning is below critical. Hysteresis is smaller than the corresponding threshold gap. Durations are seconds. Writes reject duplicate keys, unknown fields, trailing JSON and bodies above 16 KiB.
    """

    id: str
    sensor_id: str
    enabled: bool
    level_warning: float = pydantic.Field()
    """
    Warning water level in metres
    """

    level_critical: float = pydantic.Field()
    """
    Critical water level in metres
    """

    rise_warning: float = pydantic.Field()
    """
    Warning metres of rise per rise_period_seconds
    """

    rise_critical: float = pydantic.Field()
    """
    Critical metres of rise per rise_period_seconds
    """

    rise_period_seconds: int
    rise_window_seconds: int
    rise_min_seconds: int = pydantic.Field()
    """
    Must be below rise_window_seconds
    """

    level_hysteresis: float
    rise_hysteresis: float
    hold_seconds: int = pydantic.Field()
    """
    Must not exceed stale_seconds
    """

    stale_seconds: int = pydantic.Field()
    """
    Must be at least rise_min_seconds
    """

    version: int = pydantic.Field()
    """
    Zero for create; current version for replacement
    """

    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
