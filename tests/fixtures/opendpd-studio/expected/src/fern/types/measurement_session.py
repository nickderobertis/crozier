

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_review import CaptureReview
from .measurement_session_spec import MeasurementSessionSpec
from .repeat_statistic import RepeatStatistic


class MeasurementSession(UniversalBaseModel):
    captures: typing.List[CaptureReview]
    created_at: typing.Optional[dt.datetime] = None
    power_matching: str
    repeats: typing.List[RepeatStatistic]
    result_hashes: typing.Dict[str, typing.Any]
    session_id: str
    spec: MeasurementSessionSpec
    warnings: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
