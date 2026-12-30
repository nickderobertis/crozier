

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_execution_status import JobExecutionStatus
from .job_occurrence_status import JobOccurrenceStatus
from .job_trigger_type import JobTriggerType


class JobSchedulerOccurrenceModel(UniversalBaseModel):
    occurrence_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="occurrenceId"), pydantic.Field(alias="occurrenceId")
    ] = None
    occurrence_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="occurrenceKey"), pydantic.Field(alias="occurrenceKey")
    ] = None
    job_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobName"), pydantic.Field(alias="jobName")
    ] = None
    trigger_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="triggerName"), pydantic.Field(alias="triggerName")
    ] = None
    trigger_type: typing_extensions.Annotated[
        typing.Optional[JobTriggerType], FieldMetadata(alias="triggerType"), pydantic.Field(alias="triggerType")
    ] = None
    status: typing.Optional[JobOccurrenceStatus] = None
    due_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="dueUtc"), pydantic.Field(alias="dueUtc")
    ] = None
    scheduled_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="scheduledUtc"), pydantic.Field(alias="scheduledUtc")
    ] = None
    created_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdDate"), pydantic.Field(alias="createdDate")
    ] = None
    updated_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedDate"), pydantic.Field(alias="updatedDate")
    ] = None
    correlation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="correlationId"), pydantic.Field(alias="correlationId")
    ] = None
    causation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="causationId"), pydantic.Field(alias="causationId")
    ] = None
    idempotency_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="idempotencyKey"), pydantic.Field(alias="idempotencyKey")
    ] = None
    resume_status: typing_extensions.Annotated[
        typing.Optional[JobOccurrenceStatus], FieldMetadata(alias="resumeStatus"), pydantic.Field(alias="resumeStatus")
    ] = None
    blocked_reason: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="blockedReason"), pydantic.Field(alias="blockedReason")
    ] = None
    dependency_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dependencyCount"), pydantic.Field(alias="dependencyCount")
    ] = None
    pending_dependency_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pendingDependencyCount"),
        pydantic.Field(alias="pendingDependencyCount"),
    ] = None
    failed_dependency_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="failedDependencyCount"),
        pydantic.Field(alias="failedDependencyCount"),
    ] = None
    data_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataType"), pydantic.Field(alias="dataType")
    ] = None
    data_preview: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataPreview"), pydantic.Field(alias="dataPreview")
    ] = None
    property_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="propertyKeys"), pydantic.Field(alias="propertyKeys")
    ] = None
    property_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="propertyCount"), pydantic.Field(alias="propertyCount")
    ] = None
    properties: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    attempt_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="attemptCount"), pydantic.Field(alias="attemptCount")
    ] = None
    latest_execution_status: typing_extensions.Annotated[
        typing.Optional[JobExecutionStatus],
        FieldMetadata(alias="latestExecutionStatus"),
        pydantic.Field(alias="latestExecutionStatus"),
    ] = None
    latest_execution_started_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="latestExecutionStartedUtc"),
        pydantic.Field(alias="latestExecutionStartedUtc"),
    ] = None
    latest_execution_completed_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="latestExecutionCompletedUtc"),
        pydantic.Field(alias="latestExecutionCompletedUtc"),
    ] = None
    latest_execution_duration_seconds: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latestExecutionDurationSeconds"),
        pydantic.Field(alias="latestExecutionDurationSeconds"),
    ] = None
    execution_messages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="executionMessages"),
        pydantic.Field(alias="executionMessages"),
    ] = None
    lease_owner_scheduler_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="leaseOwnerSchedulerInstanceId"),
        pydantic.Field(alias="leaseOwnerSchedulerInstanceId"),
    ] = None
    batch_internal_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batchInternalId"), pydantic.Field(alias="batchInternalId")
    ] = None
    external_batch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="externalBatchId"), pydantic.Field(alias="externalBatchId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
