

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_job_status import BatchJobStatus
from .batch_job_type import BatchJobType


class BatchJobResponse(UniversalBaseModel):
    """
    Response schema for a batch processing job.
    """

    status: BatchJobStatus = pydantic.Field()
    """
    Current status of the job
    """

    effective_at: typing.Optional[dt.datetime] = None
    job_record_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The job record ID associated with this status, if any.
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message for the latest job attempt, if any.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the batch job
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    project_id: str = pydantic.Field()
    """
    Project this job belongs to
    """

    directory_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Directory being processed
    """

    job_type: BatchJobType = pydantic.Field()
    """
    Type of processing operation
    """

    total_items: int = pydantic.Field()
    """
    Total number of items in the job
    """

    processed_items: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of items processed so far
    """

    failed_items: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of items that failed processing
    """

    skipped_items: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of items skipped (already processed or size limit)
    """

    workflow_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Temporal workflow ID for this batch job
    """

    started_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when job processing started
    """

    completed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when job completed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
