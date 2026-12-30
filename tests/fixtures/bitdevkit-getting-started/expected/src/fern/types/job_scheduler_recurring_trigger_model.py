

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_occurrence_status import JobOccurrenceStatus
from .job_trigger_type import JobTriggerType


class JobSchedulerRecurringTriggerModel(UniversalBaseModel):
    job_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobName"), pydantic.Field(alias="jobName")
    ] = None
    trigger_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="triggerName"), pydantic.Field(alias="triggerName")
    ] = None
    trigger_type: typing_extensions.Annotated[
        typing.Optional[JobTriggerType], FieldMetadata(alias="triggerType"), pydantic.Field(alias="triggerType")
    ] = None
    registered_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="registeredEnabled"), pydantic.Field(alias="registeredEnabled")
    ] = None
    effective_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="effectiveEnabled"), pydantic.Field(alias="effectiveEnabled")
    ] = None
    paused: typing.Optional[bool] = None
    priority: typing.Optional[int] = None
    timeout: typing.Optional[str] = None
    retry_max_attempts: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="retryMaxAttempts"), pydantic.Field(alias="retryMaxAttempts")
    ] = None
    retry_uses_exponential_backoff: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="retryUsesExponentialBackoff"),
        pydantic.Field(alias="retryUsesExponentialBackoff"),
    ] = None
    schedule: typing.Optional[str] = None
    due_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="dueUtc"), pydantic.Field(alias="dueUtc")
    ] = None
    delay: typing.Optional[str] = None
    next_due_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="nextDueUtc"), pydantic.Field(alias="nextDueUtc")
    ] = None
    last_materialized_scheduled_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastMaterializedScheduledUtc"),
        pydantic.Field(alias="lastMaterializedScheduledUtc"),
    ] = None
    has_materialized_occurrence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasMaterializedOccurrence"),
        pydantic.Field(alias="hasMaterializedOccurrence"),
    ] = None
    time_zone_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timeZoneId"), pydantic.Field(alias="timeZoneId")
    ] = None
    data_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataType"), pydantic.Field(alias="dataType")
    ] = None
    target_instances: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="targetInstances"),
        pydantic.Field(alias="targetInstances"),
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
    last_occurrence_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastOccurrenceUtc"),
        pydantic.Field(alias="lastOccurrenceUtc"),
    ] = None
    last_occurrence_status: typing_extensions.Annotated[
        typing.Optional[JobOccurrenceStatus],
        FieldMetadata(alias="lastOccurrenceStatus"),
        pydantic.Field(alias="lastOccurrenceStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
