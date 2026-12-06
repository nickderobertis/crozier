

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_errors import BatchErrors
from .batch_object import BatchObject
from .batch_request_counts import BatchRequestCounts
from .batch_status import BatchStatus
from .metadata import Metadata


class Batch(UniversalBaseModel):
    id: str
    object: BatchObject = pydantic.Field()
    """
    The object type, which is always `batch`.
    """

    endpoint: str = pydantic.Field()
    """
    The OpenAI API endpoint used by the batch.
    """

    errors: typing.Optional[BatchErrors] = None
    input_file_id: str = pydantic.Field()
    """
    The ID of the input file for the batch.
    """

    completion_window: str = pydantic.Field()
    """
    The time frame within which the batch should be processed.
    """

    status: BatchStatus = pydantic.Field()
    """
    The current status of the batch.
    """

    output_file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the file containing the outputs of successfully executed requests.
    """

    error_file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the file containing the outputs of requests with errors.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the batch was created.
    """

    in_progress_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch started processing.
    """

    expires_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch will expire.
    """

    finalizing_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch started finalizing.
    """

    completed_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch was completed.
    """

    failed_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch failed.
    """

    expired_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch expired.
    """

    cancelling_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch started cancelling.
    """

    cancelled_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the batch was cancelled.
    """

    request_counts: typing.Optional[BatchRequestCounts] = pydantic.Field(default=None)
    """
    The request counts for different statuses within the batch.
    """

    metadata: typing.Optional[Metadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
