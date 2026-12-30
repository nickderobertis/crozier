

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .session_capture_role import SessionCaptureRole


class SessionCapture(UniversalBaseModel):
    acquired_at: dt.datetime
    acquisition_id: str
    calibration_id: typing.Optional[str] = None
    capture_id: str
    excluded_reason: typing.Optional[str] = None
    raw_units: typing.Optional[str] = None
    role: SessionCaptureRole
    run_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
