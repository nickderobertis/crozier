

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_batch_completion_policy import JobBatchCompletionPolicy
from .job_batch_status import JobBatchStatus


class JobSchedulerBatchModel(UniversalBaseModel):
    batch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batchId"), pydantic.Field(alias="batchId")
    ] = None
    external_batch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="externalBatchId"), pydantic.Field(alias="externalBatchId")
    ] = None
    description: typing.Optional[str] = None
    status: typing.Optional[JobBatchStatus] = None
    completion_policy: typing_extensions.Annotated[
        typing.Optional[JobBatchCompletionPolicy],
        FieldMetadata(alias="completionPolicy"),
        pydantic.Field(alias="completionPolicy"),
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
    accepted_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="acceptedCount"), pydantic.Field(alias="acceptedCount")
    ] = None
    succeeded_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="succeededCount"), pydantic.Field(alias="succeededCount")
    ] = None
    failed_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="failedCount"), pydantic.Field(alias="failedCount")
    ] = None
    cancelled_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="cancelledCount"), pydantic.Field(alias="cancelledCount")
    ] = None
    archived_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="archivedCount"), pydantic.Field(alias="archivedCount")
    ] = None
    child_occurrence_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="childOccurrenceCount"), pydantic.Field(alias="childOccurrenceCount")
    ] = None
    created_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdDate"), pydantic.Field(alias="createdDate")
    ] = None
    updated_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedDate"), pydantic.Field(alias="updatedDate")
    ] = None
    completed_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="completedDate"), pydantic.Field(alias="completedDate")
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
