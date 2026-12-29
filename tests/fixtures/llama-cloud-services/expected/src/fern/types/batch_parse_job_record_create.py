

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_parse_job_config import BatchParseJobConfig
from .batch_parse_job_record_create_job_name import BatchParseJobRecordCreateJobName


class BatchParseJobRecordCreate(UniversalBaseModel):
    """
    Batch-specific parse job record for batch processing.

    This model contains the metadata and configuration for a batch parse job,
    but excludes file-specific information. It's used as input to the batch
    parent workflow and combined with DirectoryFile data to create full
    ParseJobRecordCreate instances for each file.

    Attributes:
        job_name: Must be PARSE_RAW_FILE
        partitions: Partitions for job output location
        parameters: Generic parse configuration (BatchParseJobConfig)
        session_id: Upstream request ID for tracking
        correlation_id: Correlation ID for cross-service tracking
        parent_job_execution_id: Parent job execution ID if nested
        user_id: User who created the job
        project_id: Project this job belongs to
        webhook_url: Optional webhook URL for job completion notifications
    """

    job_name: typing.Optional[BatchParseJobRecordCreateJobName] = None
    partitions: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The partitions for this execution. Used for determining where to save job output.
    """

    parameters: typing.Optional[BatchParseJobConfig] = pydantic.Field(default=None)
    """
    The generic parse configuration for all files in the batch.
    """

    session_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The upstream request ID that created this job. Used for tracking the job across services.
    """

    correlation_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The correlation ID for this job. Used for tracking the job across services.
    """

    parent_job_execution_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the parent job execution.
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the user that created this job
    """

    project_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the project this job belongs to.
    """

    webhook_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL that needs to be called at the end of the parsing job.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
