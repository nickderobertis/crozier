

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .performance_stats import PerformanceStats


class MetricsSummary(UniversalBaseModel):
    """
    Schema for comprehensive metrics summary.
    """

    start_time: dt.datetime = pydantic.Field()
    """
    Summary start time
    """

    end_time: dt.datetime = pydantic.Field()
    """
    Summary end time
    """

    processing_stats: typing.Optional[typing.List[PerformanceStats]] = pydantic.Field(default=None)
    """
    Performance statistics by operation type
    """

    avg_cpu_percent: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average CPU usage
    """

    avg_memory_mb: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average memory usage
    """

    avg_disk_gb: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average disk usage
    """

    avg_network_mbps: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average network usage
    """

    avg_queue_depth: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average queue depth
    """

    avg_worker_count: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average worker count
    """

    avg_wait_time_ms: typing.Optional[float] = pydantic.Field(default=None)
    """
    Average wait time
    """

    total_jobs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total jobs processed
    """

    successful_jobs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Successful jobs
    """

    failed_jobs: typing.Optional[int] = pydantic.Field(default=None)
    """
    Failed jobs
    """

    job_success_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate overall job success rate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
