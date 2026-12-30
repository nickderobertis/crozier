

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_metrics_activity_item import UserMetricsActivityItem
from .user_metrics_distribution_item import UserMetricsDistributionItem


class UserMetrics(UniversalBaseModel):
    window: str
    days: int
    period: dt.date
    tasks_submitted: int
    tasks_completed: int
    tasks_failed: int
    success_rate: typing.Optional[float] = None
    cpu_tasks: int
    gpu_tasks: int
    gpu_minutes: float
    total_runtime_seconds: float
    median_runtime_seconds: typing.Optional[float] = None
    distribution: typing.List[UserMetricsDistributionItem]
    activity: typing.List[UserMetricsActivityItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
