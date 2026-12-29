

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_job_status_status import ExportJobStatusStatus


class ExportJobStatus(UniversalBaseModel):
    status: typing.Optional[ExportJobStatusStatus] = pydantic.Field(default=None)
    """
    Current status of the export job
    """

    progress: typing.Optional[float] = pydantic.Field(default=None)
    """
    Completion percentage (0-100)
    """

    form_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    ID of the form being exported
    """

    user_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    ID of the user who initiated the export
    """

    job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Export job identifier
    """

    processed_submissions: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number of submissions processed so far
    """

    total_submissions: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total number of submissions to process
    """

    file_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Download URL for completed exports
    """

    expires_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    File expiration timestamp (workspace policy, 24 hours by default)
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error description for failed exports
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Job creation timestamp
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last update timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
