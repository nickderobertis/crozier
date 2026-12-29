

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_review_status import CaptureReviewStatus
from .metric_value import MetricValue
from .session_capture import SessionCapture


class CaptureReview(UniversalBaseModel):
    capture: SessionCapture
    declared_output_power_dbm: typing.Optional[float] = None
    metrics: typing.Optional[typing.List[MetricValue]] = None
    played_sha256: typing.Optional[str] = None
    processing: typing.Optional[typing.Dict[str, typing.Any]] = None
    raw_sha256: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    seed: typing.Optional[int] = None
    status: CaptureReviewStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
