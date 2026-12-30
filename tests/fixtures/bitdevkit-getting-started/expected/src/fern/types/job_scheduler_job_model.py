

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_execution_status import JobExecutionStatus


class JobSchedulerJobModel(UniversalBaseModel):
    job_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobName"), pydantic.Field(alias="jobName")
    ] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    description: typing.Optional[str] = None
    group: typing.Optional[str] = None
    module: typing.Optional[str] = None
    job_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobType"), pydantic.Field(alias="jobType")
    ] = None
    registered_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="registeredEnabled"), pydantic.Field(alias="registeredEnabled")
    ] = None
    effective_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="effectiveEnabled"), pydantic.Field(alias="effectiveEnabled")
    ] = None
    paused: typing.Optional[bool] = None
    is_orphaned_runtime_state: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOrphanedRuntimeState"),
        pydantic.Field(alias="isOrphanedRuntimeState"),
    ] = None
    has_orphaned_runtime_state: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasOrphanedRuntimeState"),
        pydantic.Field(alias="hasOrphanedRuntimeState"),
    ] = None
    priority: typing.Optional[int] = None
    timeout: typing.Optional[str] = None
    concurrency_limit: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="concurrencyLimit"), pydantic.Field(alias="concurrencyLimit")
    ] = None
    trigger_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="triggerCount"), pydantic.Field(alias="triggerCount")
    ] = None
    recurring_trigger_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="recurringTriggerCount"),
        pydantic.Field(alias="recurringTriggerCount"),
    ] = None
    pending_occurrence_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pendingOccurrenceCount"),
        pydantic.Field(alias="pendingOccurrenceCount"),
    ] = None
    running_occurrence_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="runningOccurrenceCount"),
        pydantic.Field(alias="runningOccurrenceCount"),
    ] = None
    failed_occurrence_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="failedOccurrenceCount"),
        pydantic.Field(alias="failedOccurrenceCount"),
    ] = None
    last_occurrence_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastOccurrenceUtc"),
        pydantic.Field(alias="lastOccurrenceUtc"),
    ] = None
    last_execution_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastExecutionUtc"), pydantic.Field(alias="lastExecutionUtc")
    ] = None
    last_execution_status: typing_extensions.Annotated[
        typing.Optional[JobExecutionStatus],
        FieldMetadata(alias="lastExecutionStatus"),
        pydantic.Field(alias="lastExecutionStatus"),
    ] = None
    has_failed_latest_execution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasFailedLatestExecution"),
        pydantic.Field(alias="hasFailedLatestExecution"),
    ] = None
    data_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataType"), pydantic.Field(alias="dataType")
    ] = None
    target_instances: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="targetInstances"),
        pydantic.Field(alias="targetInstances"),
    ] = None
    property_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="propertyKeys"), pydantic.Field(alias="propertyKeys")
    ] = None
    property_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="propertyCount"), pydantic.Field(alias="propertyCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
