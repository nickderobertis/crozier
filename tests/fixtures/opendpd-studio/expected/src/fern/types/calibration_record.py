

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CalibrationRecord(UniversalBaseModel):
    calibration_id: str
    deembedding: typing.Optional[str] = None
    evidence_sha256: typing.Optional[str] = None
    fixture: typing.Optional[str] = None
    method: str
    performed_at: dt.datetime
    reference_plane: str
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
