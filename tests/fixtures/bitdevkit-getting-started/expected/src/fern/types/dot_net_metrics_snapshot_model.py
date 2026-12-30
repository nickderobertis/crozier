

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DotNetMetricsSnapshotModel(UniversalBaseModel):
    cpu_usage_percent: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="cpuUsagePercent"), pydantic.Field(alias="cpuUsagePercent")
    ] = None
    working_set_mb: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="workingSetMb"), pydantic.Field(alias="workingSetMb")
    ] = None
    private_memory_mb: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="privateMemoryMb"), pydantic.Field(alias="privateMemoryMb")
    ] = None
    managed_memory_mb: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="managedMemoryMb"), pydantic.Field(alias="managedMemoryMb")
    ] = None
    heap_size_mb: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="heapSizeMb"), pydantic.Field(alias="heapSizeMb")
    ] = None
    fragmented_memory_mb: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="fragmentedMemoryMb"), pydantic.Field(alias="fragmentedMemoryMb")
    ] = None
    total_allocated_mb: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="totalAllocatedMb"), pydantic.Field(alias="totalAllocatedMb")
    ] = None
    gen0collections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gen0Collections"), pydantic.Field(alias="gen0Collections")
    ] = None
    gen1collections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gen1Collections"), pydantic.Field(alias="gen1Collections")
    ] = None
    gen2collections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gen2Collections"), pydantic.Field(alias="gen2Collections")
    ] = None
    thread_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="threadCount"), pydantic.Field(alias="threadCount")
    ] = None
    worker_threads_used: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="workerThreadsUsed"), pydantic.Field(alias="workerThreadsUsed")
    ] = None
    worker_threads_available: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="workerThreadsAvailable"),
        pydantic.Field(alias="workerThreadsAvailable"),
    ] = None
    io_threads_used: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ioThreadsUsed"), pydantic.Field(alias="ioThreadsUsed")
    ] = None
    io_threads_available: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ioThreadsAvailable"), pydantic.Field(alias="ioThreadsAvailable")
    ] = None
    pending_work_items: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pendingWorkItems"), pydantic.Field(alias="pendingWorkItems")
    ] = None
    captured_at_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="capturedAtUtc"), pydantic.Field(alias="capturedAtUtc")
    ] = None
    process_started_at_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="processStartedAtUtc"),
        pydantic.Field(alias="processStartedAtUtc"),
    ] = None
    uptime_seconds: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="uptimeSeconds"), pydantic.Field(alias="uptimeSeconds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
