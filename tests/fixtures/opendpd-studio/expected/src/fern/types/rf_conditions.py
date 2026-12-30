

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rf_conditions_source import RfConditionsSource
from .rf_conditions_version import RfConditionsVersion


class RfConditions(UniversalBaseModel):
    average_output_power_dbm: typing.Optional[float] = None
    backoff_reference: typing.Optional[str] = None
    bias: typing.Optional[str] = None
    calibration_id: typing.Optional[str] = None
    carrier_frequency_hz: typing.Optional[float] = None
    dc_rails_w: typing.Optional[typing.Dict[str, float]] = None
    deembedding: typing.Optional[str] = None
    dut: typing.Optional[str] = None
    fixture: typing.Optional[str] = None
    included_rails: typing.Optional[typing.List[str]] = None
    input_power_dbm: typing.Optional[float] = None
    load: typing.Optional[str] = None
    mode: typing.Optional[str] = None
    note: str
    pa_dc_power_w: typing.Optional[float] = None
    power_reference_plane: typing.Optional[str] = None
    recorded_at: typing.Optional[dt.datetime] = None
    reflection_phase_deg: typing.Optional[float] = None
    source: typing.Optional[RfConditionsSource] = None
    supply_v: typing.Optional[float] = None
    temperature_c: typing.Optional[float] = None
    version: typing.Optional[RfConditionsVersion] = None
    vswr: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
