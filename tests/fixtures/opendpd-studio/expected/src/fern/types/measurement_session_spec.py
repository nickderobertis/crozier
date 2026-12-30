

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .calibration_record import CalibrationRecord
from .instrument_record import InstrumentRecord
from .measurement_session_spec_interval import MeasurementSessionSpecInterval
from .measurement_session_spec_source import MeasurementSessionSpecSource
from .measurement_session_spec_version import MeasurementSessionSpecVersion
from .rf_conditions import RfConditions
from .session_capture import SessionCapture


class MeasurementSessionSpec(UniversalBaseModel):
    calibrations: typing.Optional[typing.List[CalibrationRecord]] = None
    captures: typing.List[SessionCapture]
    conditions: typing.Optional[RfConditions] = None
    dut: str
    instruments: typing.Optional[typing.List[InstrumentRecord]] = None
    interval: typing.Optional[MeasurementSessionSpecInterval] = None
    notes: typing.Optional[str] = None
    operator: typing.Optional[str] = None
    power_tolerance_db: typing.Optional[float] = None
    profile_id: str
    reference_plane: typing.Optional[str] = None
    source: typing.Optional[MeasurementSessionSpecSource] = None
    title: str
    uncertainty_budget: typing.Optional[str] = None
    version: typing.Optional[MeasurementSessionSpecVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
