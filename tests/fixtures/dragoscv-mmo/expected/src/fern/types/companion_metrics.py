

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .companion_metrics_scan_jobs import CompanionMetricsScanJobs
from .companion_metrics_watchers import CompanionMetricsWatchers


class CompanionMetrics(UniversalBaseModel):
    captured_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="capturedAt"), pydantic.Field(alias="capturedAt")
    ]
    version: str
    uptime_seconds: typing_extensions.Annotated[
        int, FieldMetadata(alias="uptimeSeconds"), pydantic.Field(alias="uptimeSeconds")
    ]
    memory_total_bytes: typing_extensions.Annotated[
        int, FieldMetadata(alias="memoryTotalBytes"), pydantic.Field(alias="memoryTotalBytes")
    ]
    memory_free_bytes: typing_extensions.Annotated[
        int, FieldMetadata(alias="memoryFreeBytes"), pydantic.Field(alias="memoryFreeBytes")
    ]
    process_rss_bytes: typing_extensions.Annotated[
        int, FieldMetadata(alias="processRssBytes"), pydantic.Field(alias="processRssBytes")
    ]
    cpu_count: typing_extensions.Annotated[int, FieldMetadata(alias="cpuCount"), pydantic.Field(alias="cpuCount")]
    platform: str
    drives_connected: typing_extensions.Annotated[
        int, FieldMetadata(alias="drivesConnected"), pydantic.Field(alias="drivesConnected")
    ]
    scan_jobs: typing_extensions.Annotated[
        CompanionMetricsScanJobs, FieldMetadata(alias="scanJobs"), pydantic.Field(alias="scanJobs")
    ]
    watchers: CompanionMetricsWatchers

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
