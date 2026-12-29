

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .instrument_record_role import InstrumentRecordRole


class InstrumentRecord(UniversalBaseModel):
    bandwidth_hz: typing.Optional[float] = None
    compression_input_dbm: typing.Optional[float] = None
    gain_db: typing.Optional[float] = None
    instrument_id: str
    model: str
    noise_floor_dbm: typing.Optional[float] = None
    notes: typing.Optional[str] = None
    role: InstrumentRecordRole
    serial: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
