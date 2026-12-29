

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_file_status import BatchFileStatus


class BatchItemDetail(UniversalBaseModel):
    """
    Detailed information about an item in a batch job.
    """

    status: BatchFileStatus = pydantic.Field()
    """
    Processing status of this item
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

    item_id: str = pydantic.Field()
    """
    ID of the item
    """

    item_name: str = pydantic.Field()
    """
    Name of the item
    """

    job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Job ID for the underlying processing job (links to parse/extract job results)
    """

    skip_reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reason item was skipped (e.g., 'already_processed', 'size_limit_exceeded')
    """

    started_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When processing started for this item
    """

    completed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When processing completed for this item
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
